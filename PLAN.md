# Build Plan: `prasi.dev`

- **Trigger / Window:** Scaffold `Dec 26` -> Preview `Jan 06` (ahead of `Jan 08` UChicago DSI) -> Public `v0.1.0` launch `Jan 13, 2027` (`GIT_RELEASE_SCHEDULER.md`).
- **Hosting & Cost:** `$0/month` on **Vercel (Hobby)** or **Cloudflare Pages** (custom domain `prasi.dev`, auto-SSL, Git deploy, `$0` F-1 compliance with zero ads/monetization).

---

## 1. Umbrella Identity & Editorial Voice (Updated `2026-12-04`)
- **Positioning:** **Pras: AI Engineering & Systems Builder** (*"An engineer who makes complex systems understandable"*). Economics, Statistics, and Decision Theory appear as lenses inside projects, not diluted bio tags.
- **5-Layer Content Standard:** Every project card and MDX article follows `Intuition -> Mechanism -> Implementation -> Evidence -> "So What?"` (who benefits and what decision changes).
- **Content Funnel:** Write tight **700-1,000 word MDX blog posts first** (`Intuition -> Complication -> Mechanism -> Evidence -> So What?`); only compile top 1-2 flagship series into Baseten-grade editorial PDFs (`Post-Feb 2027`).

## 2. Design Direction (Zero AI Slop)
- **No AI-invented gradient/glow Tailwind cards.**
- Start from a **human-designed open-source Astro or Next.js minimal editorial template** (strict grid, 1 sans font + 1 mono font, generous whitespace, 1 accent color: `3Blue1Brown x manush.dev` / `leerob.io` clarity).
- Keep Framer Free (`prasi.framer.website`) strictly as an optional visual sandbox, not a `$10/mo` dependency.

## 3. Core Content & Interactive Proof
1. **Home / Identity:** Umbrella 2-line intro + live links (`GitHub`, `LinkedIn`, `prasi.dev` repos).
2. **Shipped Evidence Portfolio Grid:**
   - **Research & Eval (`rlhf-mode-collapse-bench v0.3.0`):** Interactive next-token probability / `Min-P` / `Logit Bias` / `Style Strength` slider + Goodhart's Law finding (`65%` Flow vs. `50%` blind human Naturalness, `FN-06`, `49/49` pytest).
   - **Deterministic Infra (`sieve`):** `22.55 ms/page`, `$0` pre-LLM STEM trap catcher (`14/14` pytest, `DIAGRAM_CONFLICT`).
   - **Applied Systems (`spadio` & `strata`):** Live NASA Earth-to-Audio demo + zero-CDN offline exam compiler (`23/23` pytest).
   - **Dec/Jan Pipeline:** `tailbench` (fat tails & VaR/CVaR), `java-breakit-cli`, `cs142-parallel-bench`, and upcoming `writing-alignment-bench`.
3. **MDX Technical Blogs (`The Interesting Part`):**
   - *Post 1:* Why improving AI style counters (`-75%` clichés, `65%` flow) still split `50/50` with blind human readers (`rlhf v0.3.0`).
   - *Post 2:* Why comparing two PDFs is a visual and symbolic problem, not a text-diff problem (`sieve`).
   - *Post 3 (Later):* Harness energy rebound on a GPU watt-meter (`jevons-compute-telemetry`, `Post-Feb 2027`).

## 4. Pre-Launch Checklist (Phase A Live `2026-12-05`)
- [x] Initialize Astro + MDX editorial scaffold in `C:\Users\pds88\dev\prasi.dev` (`3e5b3cf`, `4 page(s) built in 3.00s`).
- [x] Push live GitHub repo `https://github.com/prasiddhadshrestha/prasi.dev`.
- [x] Set Namecheap custom nameservers (`izabella.ns.cloudflare.com`, `julian.ns.cloudflare.com`) and deploy via Cloudflare Workers Static Assets (`wrangler.jsonc`).
- [x] Live on `https://prasi.dev` (QA verified across desktop/mobile, `0` console/network errors, `4f0737a`).
- [ ] **Phase B (`Dec 26 - Jan 6` — Non-Generic Revamp):**
  - [ ] Interactive `Qwen3` next-token probability / burstiness slider + `JCT` ($r_e$ vs. $\varepsilon$) rebound visualizer.
  - [ ] Monochrome `1px` SVG architecture schematics (`sieve`, `rlhf` `65%` vs. `50%` Goodhart chart).
  - [ ] `stephango`-style typed MDX `src/content/notes/` Field Notes + Astro View Transitions + lightweight `⌘K` quick-jump (`markhorn-dev/astro-nano` / `rauno.me` restraint).
  - [ ] CAD `+` hairline grid corner ticks + dynamic `og:image` link cards + RSS feed.
