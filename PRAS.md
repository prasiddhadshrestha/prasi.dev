# PRAS.md: Engineering Ownership Notebook (`prasi.dev`)

*Working ownership map and editorial guardrail spec for `prasi.dev`. Plain-English system rules: [docs/EDITORIAL_SYSTEM.md](docs/EDITORIAL_SYSTEM.md).*

## Ownership Status Map

| Module | Status | What I Know / Verified | Link |
| :--- | :--- | :--- | :--- |
| **Editorial System & Privacy Firewall** | `UNDERSTOOD` | Verified 4-part Spec Box format (`Question / Baseline / What Broke / What Changes`), Anti-Slop voice rules from `rlhf v0.3.0`, and strict zero-leak firewall (no private targets/deadlines or staged repos). | [EDITORIAL_SYSTEM.md](docs/EDITORIAL_SYSTEM.md) |
| `src/pages/index.astro`, `projects.astro`, `research.astro`, `about.astro` | `UNDERSTOOD` | Core routes linking directly to public shipped proof (`rlhf v0.3.0`, `tailbench v0.3.0`, `sieve`, `spadio`, `strata`) and Critique -> Next Test failure logs. | [index.astro](src/pages/index.astro) |
| `src/content.config.ts` & `src/pages/notes/` | `UNDERSTOOD` | Typed Astro 5 MDX Field Notes with `10-second` frontmatter Spec Boxes (`rlhf-goodhart-gap`, `sieve-visual-pdf-traps`, `tailbench-fat-tails`). | [content.config.ts](src/content.config.ts) |
| `src/layouts/BaseLayout.astro`, `CommandPalette.astro`, `rss.xml.ts`, `global.css` | `D1/D2` | Astro `<ClientRouter />` View Transitions, `Cmd+K` quick-jump, RSS feed, CAD `+` ticks, and CSS tokens. | [BaseLayout.astro](src/layouts/BaseLayout.astro) |
| `src/components/JevonsLab.astro`, `QwenSlider.astro`, `TailbenchLab.astro`, `RlhfChart.astro`, `SieveDiagram.astro` | `D1/D2` | Observable Plot interactive widgets and animated inline SVG schematics re-bound on `astro:page-load`. | [QwenSlider.astro](src/components/QwenSlider.astro) |
