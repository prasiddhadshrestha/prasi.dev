#!/usr/bin/env python3
"""Deterministic editorial, layout, and agent-ergonomics audit for prasi.dev.

Implements the verification rules in docs/EDITORIAL_SYSTEM.md (v2.0):
  - Zero em-dashes across src/, docs/, and public/llms.txt
  - Anti-slop voice checks (defensive meta-talk, banned adjectives, antithesis)
  - Zero raw internal module paths (src/..., scripts/...) in public prose
  - Public privacy firewall (no internal workspace paths or OS/agent tokens)
  - Field Note frontmatter & narrative beat contract (src/content/notes/*.mdx)
  - Layer order lock on /projects (Question before Takeaway)
  - Number-density and paragraph-ceiling warnings
  - Layout clutter check (no stacked redundant .readout-bar inside .diagram-box)
  - Agent-eye parity (public/llms.txt covers every published Field Note)

Exit codes:
  0 -> No ERRORs (or no ERRORs/WARNs in --strict mode)
  1 -> One or more ERRORs found (or WARNs in --strict mode)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

REPO_ROOT = Path(__file__).resolve().parent.parent

EM_DASH_PATTERNS = ("\u2014", "&mdash;", "&#8212;")

DEFENSIVE_META_RE = re.compile(
    r"\b(?:"
    r"rather than faking|"
    r"instead of faking|"
    r"instead of hardcoding|"
    r"rather than hardcoding|"
    r"we did not cheat|"
    r"without faking"
    r")\b",
    re.IGNORECASE,
)

SLOP_ADJECTIVES_RE = re.compile(
    r"\b(?:"
    r"cutting-edge|"
    r"groundbreaking|"
    r"game-changer|"
    r"seamless|"
    r"seamlessly|"
    r"state-of-the-art|"
    r"tapestry|"
    r"delve|"
    r"delving|"
    r"unlock the power|"
    r"elevate your"
    r")\b",
    re.IGNORECASE,
)

ANTITHESIS_RE = re.compile(
    r"\b(?:isn't|is not)\s+just\b[^.?!]{1,80}\b(?:it's|it is)\b",
    re.IGNORECASE,
)

RAW_INTERNAL_PATH_RE = re.compile(
    r"\b(?:src|scripts)/[a-zA-Z0-9_./-]+\.(?:py|ts|tsx|js|jsx|astro|mdx|sh)\b"
)

PRIVACY_LEAK_PATTERNS = (
    re.compile(r"C:\\Users\\", re.IGNORECASE),
    re.compile(r"\bPRAS_SYNC\.md\b"),
    re.compile(r"\bAGENTIC_TODO_VAULT\b"),
    re.compile(r"\bCLICK_VAULT\b"),
    re.compile(r"\bOWNGIT\b"),
    re.compile(r"\bGITJOBBIE\b"),
    re.compile(r"\bNERANGA_EXAM_COACH\b"),
)

REQUIRED_NOTE_FRONTMATTER = (
    "title",
    "date",
    "tag",
    "summary",
    "repo",
    "repoUrl",
    "readTime",
    "question",
    "baseline",
    "whatBroke",
    "whatChanges",
)

NUMERIC_TOKEN_RE = re.compile(r"(?<![a-zA-Z_])\d+(?:[.,]\d+)?%?")

ABOVE_FOLD_JARGON_RE = re.compile(
    r"\b(?:MDE|B_req|MATTR-50|DIAGRAM_CONFLICT|p_cc|n11)\b|eps\*"
)

QUOTED_SPAN_RE = re.compile(r'\*?"[^"\n]{1,120}"\*?')


@dataclass
class Finding:
    severity: str  # "ERROR" | "WARN"
    rule: str
    path: str
    line: int
    message: str


def _strip_astro_frontmatter_and_scripts(text: str) -> str:
    """Replace Astro frontmatter, <script>, and <style> blocks with blank lines to preserve line numbers."""
    lines = text.splitlines()
    out: list[str] = []
    in_frontmatter = False
    in_script_or_style = False

    for idx, line in enumerate(lines):
        stripped = line.strip()
        if idx == 0 and stripped == "---":
            in_frontmatter = True
            out.append("")
            continue
        if in_frontmatter:
            if stripped == "---":
                in_frontmatter = False
            out.append("")
            continue

        if re.search(r"<(?:script|style)\b", line, re.IGNORECASE):
            if not re.search(r"</(?:script|style)>", line, re.IGNORECASE):
                in_script_or_style = True
            out.append("")
            continue
        if in_script_or_style:
            if re.search(r"</(?:script|style)>", line, re.IGNORECASE):
                in_script_or_style = False
            out.append("")
            continue

        out.append(line)
    return "\n".join(out)


def _strip_mdx_frontmatter(text: str) -> tuple[dict[str, str], str, int]:
    """Return (frontmatter_dict, body_text, body_start_line_1indexed)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text, 1

    fm: dict[str, str] = {}
    end_idx = 0
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
        m = re.match(r"^([a-zA-Z0-9_]+)\s*:\s*(.*)$", lines[idx])
        if m:
            key = m.group(1)
            val = m.group(2).strip().strip('"').strip("'")
            fm[key] = val

    if end_idx == 0:
        return {}, text, 1

    body = "\n".join(lines[end_idx + 1 :])
    return fm, body, end_idx + 2


def _strip_html_tags(text: str) -> str:
    return re.sub(r"<[^>]+>", " ", text)


def _strip_quoted_examples(text: str) -> str:
    return QUOTED_SPAN_RE.sub(" ", text)


def _has_unexplained_jargon(text: str) -> str | None:
    clean = _strip_html_tags(text)
    for m in ABOVE_FOLD_JARGON_RE.finditer(clean):
        after = clean[m.end() : m.end() + 45]
        if not re.match(r"^\s*\([^)]{2,}\)", after):
            return m.group(0)
    return None


def _extract_div_blocks(html: str, class_name: str) -> list[tuple[int, str]]:
    """Extract (start_offset, inner_html) for each <div class="...class_name..."> respecting nested <div>s."""
    blocks: list[tuple[int, str]] = []
    open_pat = re.compile(
        rf'<div\b[^>]*class="[^"]*\b{re.escape(class_name)}\b[^"]*"[^>]*>',
        re.IGNORECASE,
    )
    tag_pat = re.compile(r"<(/?)div\b[^>]*>", re.IGNORECASE)

    for m in open_pat.finditer(html):
        depth = 1
        content_start = m.end()
        end_pos = len(html)
        for tm in tag_pat.finditer(html, content_start):
            if tm.group(1) == "/":
                depth -= 1
                if depth == 0:
                    end_pos = tm.start()
                    break
            else:
                depth += 1
        blocks.append((m.start(), html[content_start:end_pos]))
    return blocks


def _count_numbers(text: str) -> int:
    clean = _strip_html_tags(text)
    return len(NUMERIC_TOKEN_RE.findall(clean))


def check_em_dashes(files: Iterable[Path], root: Path) -> list[Finding]:
    findings: list[Finding] = []
    for path in files:
        text = path.read_text(encoding="utf-8", errors="replace")
        rel = str(path.relative_to(root)).replace("\\", "/")
        for lineno, line in enumerate(text.splitlines(), start=1):
            for pat in EM_DASH_PATTERNS:
                if pat in line:
                    findings.append(
                        Finding(
                            severity="ERROR",
                            rule="zero-em-dash",
                            path=rel,
                            line=lineno,
                            message=f"Em-dash token '{pat}' found; use comma, colon, parentheses, or shorter sentence.",
                        )
                    )
                    break
    return findings


def check_privacy_firewall(files: Iterable[Path], root: Path) -> list[Finding]:
    findings: list[Finding] = []
    for path in files:
        text = path.read_text(encoding="utf-8", errors="replace")
        rel = str(path.relative_to(root)).replace("\\", "/")
        for lineno, line in enumerate(text.splitlines(), start=1):
            for pat in PRIVACY_LEAK_PATTERNS:
                m = pat.search(line)
                if m:
                    findings.append(
                        Finding(
                            severity="ERROR",
                            rule="privacy-firewall",
                            path=rel,
                            line=lineno,
                            message=f"Internal workspace/OS token '{m.group(0)}' leaked in public file.",
                        )
                    )
    return findings


def check_prose_hygiene(root: Path) -> list[Finding]:
    findings: list[Finding] = []
    targets = (
        list((root / "src" / "pages").rglob("*.astro"))
        + list((root / "src" / "components").rglob("*.astro"))
        + list((root / "src" / "content" / "notes").rglob("*.mdx"))
    )

    for path in targets:
        if not path.is_file():
            continue
        raw = path.read_text(encoding="utf-8", errors="replace")
        rel = str(path.relative_to(root)).replace("\\", "/")

        if path.suffix == ".astro":
            prose_text = _strip_astro_frontmatter_and_scripts(raw)
            start_line = 1
        else:
            _, prose_text, start_line = _strip_mdx_frontmatter(raw)

        for offset, line in enumerate(prose_text.splitlines()):
            lineno = start_line + offset
            plain = _strip_html_tags(line)

            m_meta = DEFENSIVE_META_RE.search(plain)
            if m_meta:
                findings.append(
                    Finding(
                        severity="ERROR",
                        rule="defensive-meta-talk",
                        path=rel,
                        line=lineno,
                        message=f"Defensive meta-talk '{m_meta.group(0)}' found; state what was built and measured directly.",
                    )
                )

            for m_path in RAW_INTERNAL_PATH_RE.finditer(plain):
                findings.append(
                    Finding(
                        severity="ERROR",
                        rule="raw-internal-path",
                        path=rel,
                        line=lineno,
                        message=f"Raw internal file path '{m_path.group(0)}' in public prose; explain module role in plain English.",
                    )
                )

            unquoted = _strip_quoted_examples(plain)
            m_slop = SLOP_ADJECTIVES_RE.search(unquoted)
            if m_slop:
                findings.append(
                    Finding(
                        severity="WARN",
                        rule="ai-slop-adjective",
                        path=rel,
                        line=lineno,
                        message=f"Vague AI-slop phrase '{m_slop.group(0)}' found; replace with concrete mechanism or number.",
                    )
                )

            m_anti = ANTITHESIS_RE.search(unquoted)
            if m_anti:
                findings.append(
                    Finding(
                        severity="WARN",
                        rule="antithesis-template",
                        path=rel,
                        line=lineno,
                        message="Antithesis template ('isn't just ... it's ...') found; state the mechanism directly.",
                    )
                )

    return findings


def check_field_notes(root: Path) -> list[Finding]:
    findings: list[Finding] = []
    notes_dir = root / "src" / "content" / "notes"
    if not notes_dir.is_dir():
        return findings

    for path in sorted(notes_dir.glob("*.mdx")):
        rel = str(path.relative_to(root)).replace("\\", "/")
        raw = path.read_text(encoding="utf-8", errors="replace")
        fm, body, body_start = _strip_mdx_frontmatter(raw)

        for key in REQUIRED_NOTE_FRONTMATTER:
            if not fm.get(key):
                findings.append(
                    Finding(
                        severity="ERROR",
                        rule="note-frontmatter",
                        path=rel,
                        line=1,
                        message=f"Missing or empty required Field Note frontmatter key '{key}'.",
                    )
                )

        if fm.get("summary"):
            num_count = _count_numbers(fm["summary"])
            if num_count >= 5:
                findings.append(
                    Finding(
                        severity="WARN",
                        rule="number-budget",
                        path=rel,
                        line=1,
                        message=f"Frontmatter summary has {num_count} numeric tokens (target <= 3 above the fold).",
                    )
                )

        for fold_key in ("summary", "question", "baseline", "whatBroke", "whatChanges"):
            val = fm.get(fold_key, "")
            jargon = _has_unexplained_jargon(val) if val else None
            if jargon:
                findings.append(
                    Finding(
                        severity="WARN",
                        rule="unexplained-acronym",
                        path=rel,
                        line=1,
                        message=f"Above-the-fold '{fold_key}' uses '{jargon}' without an immediate plain-English parenthetical gloss.",
                    )
                )

        # Check narrative headings
        headings = re.findall(r"^##+\s+(.+)$", body, flags=re.MULTILINE)
        heading_blob = " | ".join(headings).lower()
        for beat in ("intuition", "complication", "mechanism", "so what"):
            if beat not in heading_blob:
                findings.append(
                    Finding(
                        severity="WARN",
                        rule="note-structure",
                        path=rel,
                        line=body_start,
                        message=f"Field Note body is missing a '{beat.title()}' section heading.",
                    )
                )

        # Paragraph ceiling check (exclude headings, lists, HTML blocks, code fences)
        in_code = False
        para_lines: list[str] = []
        para_start = body_start

        def flush_para() -> None:
            if not para_lines:
                return
            joined = " ".join(para_lines)
            words = len(joined.split())
            if words > 110:
                findings.append(
                    Finding(
                        severity="WARN",
                        rule="paragraph-ceiling",
                        path=rel,
                        line=para_start,
                        message=f"Prose paragraph has {words} words (ceiling ~100 words); split for human reading calm.",
                    )
                )

        for idx, line in enumerate(body.splitlines()):
            s = line.strip()
            if s.startswith("```"):
                in_code = not in_code
                flush_para()
                para_lines = []
                continue
            if in_code:
                continue
            if not s or s.startswith("#") or s.startswith("*") or s.startswith("-") or s.startswith("<") or re.match(r"^\d+\.", s):
                flush_para()
                para_lines = []
                continue
            if not para_lines:
                para_start = body_start + idx
            para_lines.append(s)
        flush_para()

    return findings


def check_projects_page(root: Path) -> list[Finding]:
    findings: list[Finding] = []
    proj_path = root / "src" / "pages" / "projects.astro"
    if not proj_path.is_file():
        return findings

    raw = proj_path.read_text(encoding="utf-8", errors="replace")
    rel = "src/pages/projects.astro"

    # Check each work-item panel
    panel_re = re.compile(
        r'<article\s+class="work-item"[^>]*id="([^"]+)"[^>]*>(.*?)</article>',
        re.DOTALL,
    )
    row_re = re.compile(
        r'<div\s+class="layer-row">\s*<span\s+class="layer-label">([^<]+)</span>\s*<span>(.*?)</span>\s*</div>',
        re.DOTALL,
    )

    for pm in panel_re.finditer(raw):
        pid = pm.group(1)
        block = pm.group(2)
        panel_line = raw[: pm.start()].count("\n") + 1
        labels: list[str] = []

        for rm in row_re.finditer(block):
            label = rm.group(1).strip()
            content = rm.group(2).strip()
            row_line = panel_line + block[: rm.start()].count("\n")
            labels.append(label)

            num_count = _count_numbers(content)
            if label == "Takeaway" and num_count >= 5:
                findings.append(
                    Finding(
                        severity="WARN",
                        rule="number-budget",
                        path=rel,
                        line=row_line,
                        message=f"Project '{pid}' Takeaway has {num_count} numeric tokens (keep Takeaway <= 3-4 numbers).",
                    )
                )
            elif label != "Takeaway" and num_count >= 8:
                findings.append(
                    Finding(
                        severity="WARN",
                        rule="number-density",
                        path=rel,
                        line=row_line,
                        message=f"Project '{pid}' {label} row packs {num_count} numeric tokens into one block; consider splitting into table/footnote.",
                    )
                )

            if label in {"Question", "Takeaway"}:
                jargon = _has_unexplained_jargon(content)
                if jargon:
                    findings.append(
                        Finding(
                            severity="WARN",
                            rule="unexplained-acronym",
                            path=rel,
                            line=row_line,
                            message=f"Project '{pid}' {label} uses '{jargon}' without an immediate plain-English parenthetical gloss.",
                        )
                    )

        if "Question" in labels and "Takeaway" in labels:
            if labels.index("Takeaway") < labels.index("Question"):
                findings.append(
                    Finding(
                        severity="ERROR",
                        rule="layer-order",
                        path=rel,
                        line=panel_line,
                        message=f"Project '{pid}' places 'Takeaway' before 'Question'; required order is Question -> Takeaway -> My Role -> Evidence -> Boundary.",
                    )
                )

    return findings


def check_layout_clutter(root: Path) -> list[Finding]:
    findings: list[Finding] = []
    targets = list((root / "src" / "components").rglob("*.astro")) + list(
        (root / "src" / "pages").rglob("*.astro")
    )

    for path in targets:
        if not path.is_file():
            continue
        raw = path.read_text(encoding="utf-8", errors="replace")
        rel = str(path.relative_to(root)).replace("\\", "/")

        # Detect stacked/redundant .readout-bar inside a single .diagram-box
        for start_pos, box_html in _extract_div_blocks(raw, "diagram-box"):
            readouts = re.findall(r'class="readout-bar"', box_html)
            if len(readouts) >= 2:
                lineno = raw[:start_pos].count("\n") + 1
                findings.append(
                    Finding(
                        severity="WARN",
                        rule="nested-readout-clutter",
                        path=rel,
                        line=lineno,
                        message=f"Found {len(readouts)} .readout-bar elements inside one .diagram-box; consolidate to avoid stacked bordered cages.",
                    )
                )

    # Check single H1 on pages (skip intentional HTML meta-refresh redirect stubs)
    for path in sorted((root / "src" / "pages").rglob("*.astro")):
        raw = path.read_text(encoding="utf-8", errors="replace")
        if re.search(r'http-equiv\s*=\s*["\']refresh["\']', raw, re.IGNORECASE):
            continue
        rel = str(path.relative_to(root)).replace("\\", "/")
        h1_count = len(re.findall(r"<h1\b", raw, re.IGNORECASE))
        if h1_count != 1:
            findings.append(
                Finding(
                    severity="WARN",
                    rule="single-h1",
                    path=rel,
                    line=1,
                    message=f"Expected exactly 1 <h1> per page for human/agent hierarchy, found {h1_count}.",
                )
            )

    return findings


def check_agent_ergonomics(root: Path) -> list[Finding]:
    findings: list[Finding] = []
    llms_path = root / "public" / "llms.txt"
    if not llms_path.is_file():
        findings.append(
            Finding(
                severity="ERROR",
                rule="llms-txt-missing",
                path="public/llms.txt",
                line=1,
                message="public/llms.txt is missing; agents require a clean index of routes and case studies.",
            )
        )
    else:
        llms_text = llms_path.read_text(encoding="utf-8", errors="replace")
        notes_dir = root / "src" / "content" / "notes"
        if notes_dir.is_dir():
            for note in sorted(notes_dir.glob("*.mdx")):
                route = f"/notes/{note.stem}"
                if route not in llms_text:
                    findings.append(
                        Finding(
                            severity="ERROR",
                            rule="llms-txt-parity",
                            path="public/llms.txt",
                            line=1,
                            message=f"Published Field Note '{route}' is missing from public/llms.txt.",
                        )
                    )

    base_layout = root / "src" / "layouts" / "BaseLayout.astro"
    if base_layout.is_file():
        layout_text = base_layout.read_text(encoding="utf-8", errors="replace")
        if "application/ld+json" not in layout_text:
            findings.append(
                Finding(
                    severity="ERROR",
                    rule="json-ld-missing",
                    path="src/layouts/BaseLayout.astro",
                    line=1,
                    message="BaseLayout.astro is missing application/ld+json structured data.",
                )
            )
        if "<main>" not in layout_text:
            findings.append(
                Finding(
                    severity="ERROR",
                    rule="semantic-main-missing",
                    path="src/layouts/BaseLayout.astro",
                    line=1,
                    message="BaseLayout.astro is missing semantic <main> landmark.",
                )
            )

    return findings


def run_audit(root: Path = REPO_ROOT) -> list[Finding]:
    all_text_files: list[Path] = []
    for folder in (root / "src", root / "docs"):
        if folder.is_dir():
            for p in sorted(folder.rglob("*")):
                if p.is_file() and p.suffix in {".astro", ".mdx", ".md", ".ts", ".css"}:
                    all_text_files.append(p)
    llms = root / "public" / "llms.txt"
    if llms.is_file():
        all_text_files.append(llms)

    public_files = [
        p
        for p in all_text_files
        if not p.is_relative_to(root / "docs")
    ]

    findings: list[Finding] = []
    findings.extend(check_em_dashes(all_text_files, root))
    findings.extend(check_privacy_firewall(public_files, root))
    findings.extend(check_prose_hygiene(root))
    findings.extend(check_field_notes(root))
    findings.extend(check_projects_page(root))
    findings.extend(check_layout_clutter(root))
    findings.extend(check_agent_ergonomics(root))
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run deterministic editorial/layout audit on prasi.dev.")
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="Repository root path.")
    parser.add_argument("--strict", action="store_true", help="Treat WARN findings as non-zero exit failures.")
    parser.add_argument("--json", action="store_true", help="Output findings as JSON.")
    args = parser.parse_args(argv)

    findings = run_audit(args.root)
    errors = [f for f in findings if f.severity == "ERROR"]
    warns = [f for f in findings if f.severity == "WARN"]

    if args.json:
        print(
            json.dumps(
                {
                    "errors": len(errors),
                    "warnings": len(warns),
                    "findings": [asdict(f) for f in findings],
                },
                indent=2,
            )
        )
    else:
        for f in findings:
            print(f"[{f.severity}] {f.path}:{f.line} ({f.rule}) - {f.message}")
        print(f"\nAudit complete: {len(errors)} ERROR(s), {len(warns)} WARN(s).")

    if errors or (args.strict and warns):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
