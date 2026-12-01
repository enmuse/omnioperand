---
trigger: glob
globs: "{src/**,mcp/**,functions/**,tests/**,test/**}"
---

# OmniOperand API, MCP & Base Payment Rules

- **REST API (`/functions/api/v1/`)**: Pure algebraic JS (<0.5ms CPU), return floats (up to 14 decimals) + exact radical form + `is_valid: true` invariant check, open CORS, cache headers, and sync `/api/v1/openapi.json`.
- **TypeScript & MCP**: Strict null checks; follow `@modelcontextprotocol/sdk` patterns.
- **Payments (Base)**: Use `viem` (never `web3.js`). Keep wallet secrets in `.env` (`v-env sync`). Mock all on-chain settlements in unit tests.
