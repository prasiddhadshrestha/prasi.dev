# `prasi.dev` Editorial, Layout & Verification System (v2.0)

This document governs every page, Field Note, interactive widget, and machine-readable index published on `https://prasi.dev`.

---

## 1. Anti-Slop Voice Standard (Derived From `rlhf-mode-collapse-bench v0.3.0`)

Our own Stage 5 blind human evaluation (`FN-06`) showed that banning cliché words alone does not make writing sound human. To keep `prasi.dev` crisp and credible:

1. **Concrete specificity over abstract praise:** Lead with exact numbers, failure modes, and baselines (`3/251 breaks`, `F1 = 1.000 at 22.55 ms/page`), never vague adjectives (`robust`, `cutting-edge`, `seamless`, `state-of-the-art`, `groundbreaking`, `game-changer`).
2. **Ban antithesis templates:** Avoid *"X isn't just Y, it's Z"* or *"A is easy, B is hard"* symmetry tricks. State the real mechanism directly.
3. **Ban defensive meta-talk:** Never write *"Rather than faking..."*, *"Instead of hardcoding..."*, or *"We did not cheat by..."*. State what was actually built, measured, and verified.
4. **Zero em-dashes:** Never use em-dashes (`U+2014` or HTML em-dash entities). Use commas, colons, parentheses, or shorter sentences.
5. **Vary sentence cadence:** Mix short punchy takeaways with clear multi-step explanations without turning into choppy slogans.

---

## 2. Field Note Contract (`src/content/notes/*.mdx`)

Every Field Note must define these 4 frontmatter Spec Box fields so any reviewer can scan the entire investigation in 10 seconds:
* `question`: The exact empirical question tested.
* `baseline`: What naive or standard setup we compared against.
* `whatBroke`: What failed, tripped guardrails, or exposed Goodhart's Law.
* `whatChanges`: What concrete engineering decision changes as a result.

Body structure: `Intuition -> Complication -> Mechanism -> Evidence -> So What?`.

---

## 3. `/research` Critique -> Next Test Standard

Never publish a bare bug list. Every Failure Node (`FN-XX`) on `/research` must state:
1. **What broke** (with verified numbers).
2. **Next test:** The exact ablative experiment or fix to test next.

---

## 4. Non-Negotiable Public Privacy & Hygiene Firewall

Before pushing any edit to `prasi.dev`:
* **Zero private application targets or deadlines:** Never mention specific fellowship/company targets, application dates, or personal academic timelines on public pages.
* **Zero internal agent/OS terminology:** Never publish internal workspace filenames, private protocol names, or staged/private repositories.
* **Zero raw internal module paths in prose or headings:** Do not drop internal repo paths like `src/tailbench/prem/market.py` or `src/jct/econ.py` into public prose or headings. Describe the module's role in plain English and link to the repository root or documented failure log instead.
* **Verify with audit + build:** Run `python scripts/editorial_audit.py` and `npm run build` (`0` errors) before pushing to `main`.

---

## 5. Surprise-First Headline & 3-Number Budget Rule

Every project card and `README.md` top fold must pass a 5-second non-specialist scan:
1. **Naive Intuition first:** State what a smart reader expects to happen.
2. **Verified Reversal second:** State the exact empirical twist that broke that expectation.
3. **Real-world cause third:** Explain why in plain human terms before introducing symbols.
4. **No orphan numbers above the fold:** Cap the selector/summary fold at plain-English takeaways (max 2-3 numbers per sentence or bullet); push secondary metrics, confidence intervals, and p-values into the `Evidence` layer, a compact table, or an audit footnote.
5. **Plain-English acronym gloss:** Never drop unexplained domain acronyms or symbols (`MDE`, `B_req`, `MATTR-50`, `eps*`, `DIAGRAM_CONFLICT`, `p_cc`, `n11`) above the fold without an immediate plain-English gloss.
6. **Post-Clearance "What Actually Surprised Me" Rewrite (Mandatory):** Immediately after a repository clears internal module verification, rewrite the top fold of its `README.md` (above metric tables) and its `prasi.dev` Field Note (`Intuition` / `Complication`) around a **3-item "What Actually Surprised Me" block** using the exact 3-beat loop: `Naive expectation -> Verified flip -> Real-world physical cause`. Never ship this prose before the modules are verified.

---

## 6. Cross-Surface Parity Lock (`/projects` <-> `/notes` <-> `/research` <-> `llms.txt`)

Whenever any repository ships a new version, failure mode, or rewrite, all 4 `prasi.dev` surfaces must be audited and updated in the **same commit**:
* `/projects` (`src/pages/projects.astro`): 30-second showroom card, Surprise-First takeaway, and root GitHub link (`GitHub Repo: <name>`).
* `/notes` (`src/content/notes/*.mdx`): Full `Intuition -> Complication -> Mechanism -> Evidence -> So What?` investigation.
* `/research` (`src/pages/research.astro`): Exact current version tag, active caveats / `FN-XX` logs, and accurate **Next test** (never leaving an already-completed experiment listed as a future "Next test").
* `public/llms.txt`: Exact live routes, version tags, and links to every published Field Note.

---

## 7. Human-Eye Layout, Spacing & Visual Calm Standard

Good engineering writing fails if the page looks like a wall of text or a stack of bordered cages. Every page and interactive component must respect human visual working memory:

### 7.1 Calm Layout Grammar (Gestalt Restraint)
* **Grid restraint:** Cap discovery card grids (`.notes-grid`) at 2 columns on desktop and summary cards (`.grid-3`) at 3 columns. Avoid cramped 2x2 sub-cages inside narrow panels.
* **One visual cue per card:** Each discovery card gets at most one clean visual element (e.g., a monochrome SVG diagram or a single Plot chart) plus minimal metadata (`Note XX · Date`).
* **Zero nested bordered boxes:** Never stack multiple bordered readout bars or bordered sub-cards inside an already-bordered `.diagram-box` when a single caption + open canvas communicates the state cleanly.
* **Monochrome hierarchy:** Render diagrams and charts with `currentColor` opacity steps (`0.14` to `0.90`) and reserve `--accent` (`#f6543e`) for the single active focal point.

### 7.2 Reading Rhythm, Line Length & Paragraph Ceiling
* **Measure:** Keep `.prose` line length comfortable (`60ch` to `72ch`) with `1.6+` line height so readers do not lose their place across line wraps.
* **Paragraph ceiling:** Keep prose paragraphs under ~80-100 words (roughly 3-5 lines on desktop). Break longer explanations with a subheading, numbered list, diagram, or audit footnote.
* **Progressive disclosure:** Present `Question -> Takeaway` first for fast scanning, then `My Role -> Evidence -> Boundary` for technical reviewers.

### 7.3 Layer Order Lock (`/projects`)
On `src/pages/projects.astro`, whenever a project panel includes `Question`, `Question` must appear **before** `Takeaway`:
* Standard order: `Question -> Takeaway -> My Role -> Evidence -> Boundary`.
* Applied/short cards without `Question` must still place `Takeaway` (or `My Role`) above `Evidence` / `Outcome`.

---

## 8. Agent-Eye Ergonomics & Machine Readability

`prasi.dev` is read by recruiters, engineers, LLM crawlers, and coding agents. Optimize for clean machine extraction without hurting human readability:

1. **Structured Discovery (`public/llms.txt`):** Keep `public/llms.txt` synchronized with every published Field Note (`/notes/<id>`) and every active project on `/projects` so agents can map the site in one HTTP fetch.
2. **Semantic Landmarks & JSON-LD:** Every page must use `<header>`, `<nav>`, `<main>`, `<section>`, `<article>`, and `<footer>` cleanly, with a single `<h1>` per page. `BaseLayout.astro` emits `Person` JSON-LD globally and `TechArticle` JSON-LD on Field Notes.
3. **Accessible Interactive Controls:** Workbench tabs and plot selectors must expose `role="tablist"` / `role="tab"` / `aria-selected` or `aria-pressed`.
4. **Zero JS-Only Empirical Claims:** Never trap a core finding solely inside client-side JavaScript or `<svg>` text. Every interactive component (`RlhfChart`, `JevonsLab`, `SieveDiagram`, `TailbenchLab`) must pair its chart with plain HTML takeaways in the parent page or a static `.lab-note` so non-JS readers and agents get the complete finding.

---

## 9. Deterministic Pre-Push Verification Harness

Manual review alone does not prevent AI drift. Every change to `prasi.dev` must pass this two-step gate before pushing:

1. **Editorial & Layout Audit:** Run `python scripts/editorial_audit.py` (must exit `0` with zero `ERROR`s; inspect any `WARN`s).
2. **Static Production Build:** Run `npm run build` (must exit `0`). Do not run `npm run check` interactively because it prompts to install `@astrojs/check`.

**Self-Correction Loop:** Whenever a human review catches a recurring drift pattern (voice, density, layout, or parity), codify the rule in this document and add a deterministic check plus unit test in `scripts/editorial_audit.py` and `scripts/test_editorial_audit.py` in the same session.
