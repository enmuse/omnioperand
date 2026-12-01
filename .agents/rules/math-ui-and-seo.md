---
trigger: glob
globs: "**/*.html"
---

# OmniOperand Mathematical UI, Zero-LaTeX & SEO Standards

- **Zero Raw LaTeX**: NEVER write raw TeX backslashes (`\frac`, `\alpha`, `\sqrt`, `\cdot`, `\implies`) in `.html` files (except downloadable TikZ exports in `blueprint-engine.js`). Use Unicode (`α`, `β`, `θ`, `π`, `√`, `·`, `×`, `÷`, `±`, `≈`, `≤`, `≥`, `→`, `∞`) and `<sup>`/`<sub>`.
- **Proof Completeness**: Every solver must show exact radical forms, symmetry group / angle / Law of Cosines / area derivations, and practical heuristics.
- **Polygon Switcher Bar**: Keep the persistent switcher bar (`Universal N-Gon`, `Triangle`, `Square`, `Pentagon`, `Hexagon`, `Octagon`, `Decagon`, `All Shapes`) above shape solver HUDs and link prominently to `/geometry/2d/shapes/regular-polygon/`.
- **SEO & LLM Manifests**: Maintain canonical URL, OpenGraph/Twitter tags, `WebApplication` + `BreadcrumbList` + `FAQPage` JSON-LD, copyable LLM verification prompt, `/llms.txt`, and `/llms-full.txt`.
