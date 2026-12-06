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
* **Zero internal agent/OS terminology:** Never publish internal workspace filenames (`PRAS.md`, `VOCAB.md`), private protocol names, or staged/private repositories.
* **Verify with build + audit:** Run `npm run build` (`0` errors) and scan `src/` before pushing to `main`.
