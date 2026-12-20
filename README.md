# prasi.dev

Personal engineering portfolio, interactive evaluation labs, and technical case studies for Prasiddha Das Shrestha.

- **Live URL:** [https://prasi.dev](https://prasi.dev)
- **Status:** Live in production (Astro static site + `@observablehq/plot` + Cloudflare Workers)
- **Routes:**
  - `/`: Overview, selected work, latest note, and other builds
  - `/projects`: Interactive workbench (`rlhf-mode-collapse-bench`, `jevons-compute-telemetry`, `tailbench`, `sieve`, `spadio`, `video-gen-lab`)
  - `/notes`: Six notes grouped by project (`rlhf-goodhart-gap`, `grpo-format-and-openings`, `jevons-gpu-board-gap`, `jevons-awq-marlin-vllm`, `tailbench-fat-tails`, `sieve-visual-pdf-traps`)
  - `/research`: Failure log and next tests
  - `/archive`: Site changelog and corrections
  - `/about`: background and contact

## Local Development
```bash
npm install
npm run dev
npm run build
```
