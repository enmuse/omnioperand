# calculator-site (OmniOperand)

Bidirectional math/engineering solver platform, REST API (`functions/api/v1/`), and MCP/x402 payment server (`omnioperand.com`, `enmuse/omnioperand`).

## Commands
- `./scripts/agent-run.sh verify` — Run Node payment/monetization tests + `python3 scripts/test_site.py`
- `./scripts/agent-run.sh build` — `python3 scripts/generate_calculators.py --build-all`
- `python3 scripts/deploy.py` — Deploy to Cloudflare Pages (`gh auth switch --user enmuse`)

## Invariants
- **Bidirectional Solvers**: Never silo one-way pages; every parameter solves all others with closed-form radicals + 4–10 decimal precision.
- **Zero Raw LaTeX in HTML**: Never emit raw `rac`, `	heta`, `\sqrt`, etc. in HTML; use mathematical Unicode (`α`, `π`, `√`, `·`, `<sup>`/`<sub>`). `test_site.py` blocks deployment on failure.
- **100/100 PageSpeed**: Vanilla HTML/CSS/JS + inline SVG blueprints + system font stack (no React/Next/MathJax/Google Fonts).
- **MCP / Payments**: Strict TypeScript, Viem (not Web3.js) on Base, mock on-chain settlements in tests.

## Deeper Rules
- @.agents/rules/math-ui-and-seo.md
- @.agents/rules/mcp-and-payments.md
