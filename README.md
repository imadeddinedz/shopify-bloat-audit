# shopify-bloat-audit

[![CI](https://github.com/imadeddinedz/shopify-bloat-audit/actions/workflows/ci.yml/badge.svg)](https://github.com/imadeddinedz/shopify-bloat-audit/actions/workflows/ci.yml)

Fast, lightweight HTML analyzer for Shopify and static storefronts. Detects render-blocking `<head>` scripts, leftover third-party app tags (Klaviyo, Privy, Loox, ReCharge, Judge.me, Yotpo, Vitals, etc.), below-the-fold images missing `loading="lazy"`, images missing explicit `width`/`height` (CLS risk), and JSON-LD schema gaps.

## Install & Usage

```bash
pip install -e .
shopify-bloat-audit https://yourstore.com
shopify-bloat-audit https://yourstore.com --json
```

## Example Output

```markdown
## Storefront Audit: `yourstore.com`
- **URL:** https://yourstore.com
- **Shopify Detected:** Yes
- **External `<script>` tags:** `19`
- **Render-blocking `<head>` scripts:** `3`
- **Third-party app signatures:** Klaviyo, Loox Reviews, Privy Popups
- **Below-fold `<img>` missing `loading="lazy"`:** `7` / `12`
- **`<img>` missing explicit `width`/`height` (CLS risk):** `4`
- **JSON-LD blocks:** `1`
```

## Run Tests

```bash
ruff check .
PYTHONPATH=. pytest -v
```

## Portfolio & Services

- **Portfolio & Technical Tear-Downs:** [imadeddine.pages.dev](https://imadeddine.pages.dev)
- **Fixed-Scope Sprints (Escrow):** [Contra Services](https://contra.com/imad_eddine_6kio6u47/services)
