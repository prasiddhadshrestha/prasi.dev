# `prasi.dev` Synthesis & Execution Blueprint

*Synthesized from Pras's identity doctrine + GPT's Living Portfolio blueprint + Antigravity's real-calendar constraints (`2026-12-04`).*

---

## 1. Core Thesis
`prasi.dev` is **not** a résumé wrapper and **not** a playground for Three.js/AI-chatbot gimmicks. It is the **public interface to how Pras thinks and verifies**:

> **Prasiddha Das Shrestha:** *AI Engineering & Systems Builder (CS @ Knox '29)*  
> **Build. Investigate. Understand.**  
> I investigate where intelligent systems fail, build reproducible harnesses and deterministic tools to measure them, and explain what the evidence actually changes.

Your moat is not the domain name or CSS grid. Your moat is the compounding loop:
`Observation -> Question -> Build & Verify -> Honest Failure Log -> Plain-English Field Note -> Discoverability`.

---

## 2. Information Architecture (5 Clean Routes, Zero Bloat)

| Route | Purpose | What Lives Here |
| :--- | :--- | :--- |
| **`/` (Home)** | 15-second clarity | Umbrella 2-line intro + **`Questions I'm Exploring`** (active questions linked to real repos) + 3-4 Selected Evidence cards. |
| **`/work`** | Engineering proof | Grouped by evidence type (`Research & Eval`, `Deterministic Infra`, `Applied Systems`) with 5-Layer `"So What?"` outcomes (`rlhf v0.3.0`, `sieve`, `spadio`, `strata`). |
| **`/research`** | Scientific honesty | Hypotheses, baselines, what actually broke (`FN-01` to `FN-06`), and open limitations. |
| **`/notes`** | **Field Notes** | `700-1,000` word MDX investigations (`Intuition -> Complication -> Mechanism -> Evidence -> So What?`), zero recycled AI news. |
| **`/now` & `/about`** | Living trajectory | What you're building/reading right now (`tailbench`, `DSI Jan 8`), working philosophy, GitHub / LinkedIn / Email. |

### Explicitly Refused ("Do Not Build Yet")
- No custom AI chatbot trained on your bio.
- No animated 3D hero, fake terminal windows, or 20 skill badges.
- No custom CMS or analytics dashboard.
- No `$` monetization (strict `$0` F-1 compliance).

---

## 3. Visual & Stack Choice (Manush-Grade Without Framer)
- **Stack:** **Astro + Tailwind + MDX** on **Cloudflare Pages** or **Vercel Hobby** (`$0/mo`, auto-SSL, Git deploy from Namecheap `prasi.dev`).
- **Aesthetics:** Clone a proven human-designed minimalist starter (`Astro Micro` / `Astro Cactus` / `leerob.io`-style strict typography), then apply the exact CSS tokens from `manush_dev_blueprint/01_ENGINEERING_AESTHETICS_DESIGN_SYSTEM.md` (1px hairline grids, crisp sans + mono font pairing, generous whitespace, 1 accent color, zero glowing gradients).

---

## 4. Engine Pushback & Real-Calendar Split
*Why we do NOT try to build all 5 routes + 3 Field Notes in one sitting today:* your Colab Pro units expire in `<10` days (`tailbench` Phase 0), and UChicago DSI is **Jan 8**.

### Phase A: Move the First String NOW (`1-2` Hours Max)
1. Initialize the clean **Astro + Tailwind + MDX** scaffold in `C:\Users\pds88\dev\prasi.dev`.
2. Wire the hairline-grid layout + `/` (Umbrella + `Questions I'm Exploring`), `/work` (`rlhf v0.3.0`, `sieve`, `spadio`, `strata`), and `/now` + `/about`.
3. Verify `npm run build` (`0` errors, clean mobile/desktop).
4. Point Namecheap `prasi.dev` DNS to **Cloudflare Pages / Vercel** so `https://prasi.dev` goes live today.

### Phase B: Density & Interactive Proof (`Dec 26 - Jan 6`, Ahead of Jan 8 DSI)
1. Add `/research` + interactive **`Qwen3` next-token probability slider** widget (`Min-P` / `Logit Bias` / `KV` effect).
2. Publish first **2 Field Notes** in `/notes`:
   - *Note 1:* Why improving AI style counters (`-75%` clichés, `65%` flow) still split `50/50` with blind human readers (`rlhf v0.3.0`).
   - *Note 2:* Why comparing two STEM PDFs is a visual and symbolic problem, not a text-diff problem (`sieve`).
3. Add `tailbench` + `java-breakit-cli` + `cs142-parallel-bench` cards as they ship.

---

## 5. Non-Negotiable Quality Gate
Every entry in **`Questions I'm Exploring`** on `/` must link to a real repository or Field Note. No orphan promises, no "coming soon" placeholders, and every README/Note ends with honest limitations + **"So What?"**.
