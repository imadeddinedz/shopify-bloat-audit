# shopify-bloat-audit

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
pytest
```
