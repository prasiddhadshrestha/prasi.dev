# `prasi.dev` Editorial & Ownership System

This document governs every page, Field Note, and interactive widget published on `https://prasi.dev`.

---

## 1. Anti-Slop Voice Standard (Derived From `rlhf-mode-collapse-bench v0.3.0`)

Our own Stage 5 blind human evaluation (`FN-06`) showed that banning cliché words alone does not make writing sound human. To keep `prasi.dev` crisp and credible:

1. **Concrete specificity over abstract praise:** Lead with exact numbers, failure modes, and baselines (`3/251 breaks`, `F1 = 1.000 at 22.55 ms/page`), never vague adjectives (`robust`, `cutting-edge`, `seamless`).
2. **Ban antithesis templates:** Avoid *"X isn't just Y, it's Z"* or *"A is easy, B is hard"* symmetry tricks. State the real mechanism directly.
3. **Zero em-dashes:** Use commas, colons, parentheses, or shorter sentences.
4. **Vary sentence cadence:** Mix short punchy takeaways with clear multi-step explanations without turning into choppy slogans.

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

## 4. Non-Negotiable Public Privacy Firewall

Before pushing any edit to `prasi.dev`:
* **Zero private application targets or deadlines:** Never mention specific fellowship/company targets, application dates, or personal academic timelines on public pages.
* **Zero internal agent/OS terminology:** Never publish internal workspace filenames, private protocol names, or staged/private repositories.
* **Verify with build + audit:** Run `npm run build` (`0` errors) and scan `src/` before pushing to `main`.

---

## 5. Surprise-First Headline & 3-Number Budget Rule

Every project card and `README.md` top fold must pass a 5-second non-specialist scan:
1. **Naive Intuition first:** State what a smart reader expects to happen.
2. **Verified Reversal second:** State the exact empirical twist that broke that expectation.
3. **Real-world cause third:** Explain why in plain human terms before introducing symbols.
4. **No orphan numbers above the fold:** Cap the selector/summary fold at plain-English takeaways (max 2-3 numbers); push secondary metrics, CIs, and p-values into the Evidence layer or Field Note.
5. **Post-Clearance "What Actually Surprised Me" Rewrite (Mandatory):** Immediately after a repository clears internal module verification, rewrite the top fold of its `README.md` (above metric tables) and its `prasi.dev` Field Note (`Intuition` / `Complication`) around a **3-item "What Actually Surprised Me" block** using the exact 3-beat loop: `Naive expectation -> Verified flip -> Real-world physical cause`. Never ship this prose before the modules are verified.

---

## 6. Cross-Surface Parity Lock (`/projects` <-> `/notes` <-> `/research`)

Whenever any repository ships a new version, failure mode, or rewrite, all 3 `prasi.dev` surfaces must be audited and updated in the **same commit**:
* `/projects` (`src/pages/projects.astro`): 30-second showroom card, Surprise-First takeaway, and root GitHub link (`GitHub Repo: <name>`).
* `/notes` (`src/content/notes/*.mdx`): Full `Intuition -> Complication -> Mechanism -> Evidence -> So What?` investigation.
* `/research` (`src/pages/research.astro`): Exact current version tag, active caveats / `FN-XX` logs, and accurate **Next test** (never leaving an already-completed experiment listed as a future "Next test").
