#!/usr/bin/env python3
"""Unit tests for scripts/editorial_audit.py."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import editorial_audit as ea  # noqa: E402


def _make_minimal_repo(root: Path) -> None:
    (root / "src" / "layouts").mkdir(parents=True)
    (root / "src" / "pages").mkdir(parents=True)
    (root / "src" / "components").mkdir(parents=True)
    (root / "src" / "content" / "notes").mkdir(parents=True)
    (root / "docs").mkdir(parents=True)
    (root / "public").mkdir(parents=True)

    (root / "src" / "layouts" / "BaseLayout.astro").write_text(
        '<html><head><script type="application/ld+json">{}</script></head>'
        "<body><main><slot /></main></body></html>\n",
        encoding="utf-8",
    )
    (root / "src" / "pages" / "index.astro").write_text(
        '---\nimport BaseLayout from "../layouts/BaseLayout.astro";\n---\n'
        "<BaseLayout><h1>Home</h1><p>Clean sentence.</p></BaseLayout>\n",
        encoding="utf-8",
    )
    (root / "src" / "content" / "notes" / "sample-note.mdx").write_text(
        "---\n"
        'title: "Sample Note"\n'
        'date: "2026-12-01"\n'
        'tag: "Field Note 01"\n'
        'summary: "A 12% drop occurred."\n'
        'repo: "sample v0.1.0"\n'
        'repoUrl: "https://github.com/example/sample"\n'
        'readTime: "3 min read"\n'
        'question: "Does X hold?"\n'
        'baseline: "Standard Y"\n'
        'whatBroke: "Z failed."\n'
        'whatChanges: "Use W."\n'
        "---\n\n"
        "## Intuition\nShort.\n\n"
        "## Complication\nShort.\n\n"
        "## Mechanism\nShort.\n\n"
        "## So What?\nShort.\n",
        encoding="utf-8",
    )
    (root / "public" / "llms.txt").write_text(
        "# prasi.dev\n- Note: https://prasi.dev/notes/sample-note\n",
        encoding="utf-8",
    )


class EditorialAuditTests(unittest.TestCase):
    def test_clean_repo_passes_with_zero_findings(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_minimal_repo(root)
            findings = ea.run_audit(root)
            self.assertEqual(findings, [])
            self.assertEqual(ea.main(["--root", str(root), "--strict"]), 0)

    def test_catches_em_dash_variants(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_minimal_repo(root)
            (root / "docs" / "GUIDE.md").write_text(
                "Bad\u2014dash\nAlso &mdash; here\nAnd &#8212; there\n",
                encoding="utf-8",
            )
            findings = ea.run_audit(root)
            em_findings = [f for f in findings if f.rule == "zero-em-dash"]
            self.assertEqual(len(em_findings), 3)
            self.assertEqual(ea.main(["--root", str(root)]), 1)

    def test_catches_defensive_meta_talk_and_raw_paths(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_minimal_repo(root)
            (root / "src" / "pages" / "about.astro").write_text(
                "---\n"
                'import BaseLayout from "../layouts/BaseLayout.astro";\n'
                "// scripts/helper.py in frontmatter comment should be ignored\n"
                "---\n"
                "<BaseLayout><h1>About</h1>"
                "<p>Rather than faking results, see src/tailbench/prem/market.py.</p>"
                "</BaseLayout>\n",
                encoding="utf-8",
            )
            findings = ea.run_audit(root)
            rules = {f.rule for f in findings}
            self.assertIn("defensive-meta-talk", rules)
            self.assertIn("raw-internal-path", rules)

    def test_layer_order_lock_on_projects(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_minimal_repo(root)
            (root / "src" / "pages" / "projects.astro").write_text(
                "<BaseLayout><h1>Projects</h1>\n"
                '<article class="work-item" id="bad">'
                '<div class="work-layers">'
                '<div class="layer-row"><span class="layer-label">Takeaway</span><span>First.</span></div>'
                '<div class="layer-row"><span class="layer-label">Question</span><span>Second.</span></div>'
                "</div></article>\n"
                '<article class="work-item" id="good">'
                '<div class="work-layers">'
                '<div class="layer-row"><span class="layer-label">Question</span><span>First.</span></div>'
                '<div class="layer-row"><span class="layer-label">Takeaway</span><span>Second.</span></div>'
                "</div></article></BaseLayout>\n",
                encoding="utf-8",
            )
            findings = ea.run_audit(root)
            order_errs = [f for f in findings if f.rule == "layer-order"]
            self.assertEqual(len(order_errs), 1)
            self.assertIn("'bad'", order_errs[0].message)

    def test_number_density_and_paragraph_ceiling_warnings(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_minimal_repo(root)
            long_para = " ".join(["word"] * 120)
            (root / "src" / "content" / "notes" / "sample-note.mdx").write_text(
                "---\n"
                'title: "Sample Note"\n'
                'date: "2026-12-01"\n'
                'tag: "Field Note 01"\n'
                'summary: "We saw 10%, 20%, 30%, 40%, and 50% across 6 runs."\n'
                'repo: "sample v0.1.0"\n'
                'repoUrl: "https://github.com/example/sample"\n'
                'readTime: "3 min read"\n'
                'question: "Does X hold?"\n'
                'baseline: "Standard Y"\n'
                'whatBroke: "Z failed."\n'
                'whatChanges: "Use W."\n'
                "---\n\n"
                "## Intuition\n" + long_para + "\n\n"
                "## Complication\nShort.\n\n"
                "## Mechanism\nShort.\n\n"
                "## So What?\nShort.\n",
                encoding="utf-8",
            )
            findings = ea.run_audit(root)
            rules = {f.rule for f in findings}
            self.assertIn("number-budget", rules)
            self.assertIn("paragraph-ceiling", rules)
            # Warnings pass normal mode, fail --strict mode
            self.assertEqual(ea.main(["--root", str(root)]), 0)
            self.assertEqual(ea.main(["--root", str(root), "--strict"]), 1)

    def test_nested_readout_clutter_and_llms_parity(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_minimal_repo(root)
            (root / "src" / "components" / "Lab.astro").write_text(
                '<div class="diagram-box">'
                '<div class="readout-bar">A</div>'
                '<div class="readout-bar">B</div>'
                "</div>\n",
                encoding="utf-8",
            )
            (root / "public" / "llms.txt").write_text("# empty\n", encoding="utf-8")
            findings = ea.run_audit(root)
            rules = {f.rule for f in findings}
            self.assertIn("nested-readout-clutter", rules)
            self.assertIn("llms-txt-parity", rules)

    def test_privacy_firewall_catches_internal_tokens(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_minimal_repo(root)
            (root / "src" / "pages" / "about.astro").write_text(
                "<BaseLayout><h1>About</h1><p>See PRAS_SYNC.md for details.</p></BaseLayout>\n",
                encoding="utf-8",
            )
            findings = ea.run_audit(root)
            self.assertTrue(any(f.rule == "privacy-firewall" for f in findings))

    def test_json_output_format(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_minimal_repo(root)
            import io
            from contextlib import redirect_stdout

            buf = io.StringIO()
            with redirect_stdout(buf):
                rc = ea.main(["--root", str(root), "--json"])
            self.assertEqual(rc, 0)
            payload = json.loads(buf.getvalue())
            self.assertEqual(payload["errors"], 0)
            self.assertEqual(payload["warnings"], 0)
            self.assertEqual(payload["findings"], [])

    def test_quoted_slop_ignored_and_multiple_paths_per_line_caught(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_minimal_repo(root)
            (root / "src" / "pages" / "about.astro").write_text(
                "<BaseLayout><h1>About</h1>\n"
                '<p>Models overuse *"delve"* and *"it isn\'t just X, it\'s Y"*.</p>\n'
                "<p>See src/a/one.py and src/b/two.py for details.</p>\n"
                "</BaseLayout>\n",
                encoding="utf-8",
            )
            findings = ea.run_audit(root)
            rules = [f.rule for f in findings]
            self.assertNotIn("ai-slop-adjective", rules)
            self.assertNotIn("antithesis-template", rules)
            self.assertEqual(rules.count("raw-internal-path"), 2)

    def test_nested_diagram_box_with_trailing_html_and_redirect_page(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_minimal_repo(root)
            (root / "src" / "components" / "NestedLab.astro").write_text(
                '<div class="diagram-box">\n'
                '  <div class="controls"><span>Label</span></div>\n'
                '  <div class="readout-bar">A</div>\n'
                '  <div class="readout-bar">B</div>\n'
                "</div>\n"
                "<p>Trailing explanation outside diagram-box.</p>\n",
                encoding="utf-8",
            )
            (root / "src" / "pages" / "work.astro").write_text(
                '<html><head><meta http-equiv="refresh" content="0;url=/projects" /></head>'
                "<body><p>Redirecting...</p></body></html>\n",
                encoding="utf-8",
            )
            findings = ea.run_audit(root)
            rules = [f.rule for f in findings]
            self.assertIn("nested-readout-clutter", rules)
            self.assertNotIn("single-h1", rules)

    def test_unexplained_acronym_above_the_fold(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _make_minimal_repo(root)
            (root / "src" / "pages" / "projects.astro").write_text(
                "<BaseLayout><h1>Projects</h1>\n"
                '<article class="work-item" id="bare">'
                '<div class="work-layers">'
                '<div class="layer-row"><span class="layer-label">Question</span><span>Does MATTR-50 drop?</span></div>'
                '<div class="layer-row"><span class="layer-label">Takeaway</span><span>Yes, MDE (minimum detectable effect) held.</span></div>'
                "</div></article></BaseLayout>\n",
                encoding="utf-8",
            )
            findings = ea.run_audit(root)
            acro = [f for f in findings if f.rule == "unexplained-acronym"]
            self.assertEqual(len(acro), 1)
            self.assertIn("MATTR-50", acro[0].message)


if __name__ == "__main__":
    unittest.main()
