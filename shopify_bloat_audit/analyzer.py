"""Static storefront HTML checks for render-blocking tags, leftover app embeds, CLS, and JSON-LD."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from urllib.parse import urlparse

import httpx
from bs4 import BeautifulSoup

KNOWN_APP_SIGNATURES: dict[str, str] = {
    "klaviyo": "Klaviyo",
    "loox": "Loox Reviews",
    "judge.me": "Judge.me Reviews",
    "privy": "Privy Popups",
    "recharge": "ReCharge Subscriptions",
    "yotpo": "Yotpo",
    "vitals": "Vitals Bundle",
    "tidio": "Tidio Chat",
    "gorgias": "Gorgias Chat",
    "omnisend": "Omnisend",
    "pagefly": "PageFly",
    "gempages": "GemPages",
    "shogun": "Shogun",
    "hotjar": "Hotjar",
    "luckyorange": "Lucky Orange",
}


@dataclass(frozen=True)
class AuditReport:
    url: str
    domain: str
    is_shopify: bool
    external_scripts: int
    head_blocking_scripts: list[str]
    detected_apps: list[str]
    total_images: int
    images_missing_lazy_below_fold: int
    images_missing_dimensions: int
    json_ld_count: int

    def to_dict(self) -> dict:
        return asdict(self)

    def to_markdown(self) -> str:
        lines = [
            f"## Storefront Audit: `{self.domain}`",
            f"- **URL:** {self.url}",
            f"- **Shopify Detected:** {'Yes' if self.is_shopify else 'No'}",
            f"- **External `<script>` tags:** `{self.external_scripts}`",
            f"- **Render-blocking `<head>` scripts:** `{len(self.head_blocking_scripts)}`",
            f"- **Third-party app signatures:** {', '.join(self.detected_apps) if self.detected_apps else 'None detected'}",
            f"- **Below-fold `<img>` missing `loading=\"lazy\"`:** `{self.images_missing_lazy_below_fold}` / `{self.total_images}`",
            f"- **`<img>` missing explicit `width`/`height` (CLS risk):** `{self.images_missing_dimensions}`",
            f"- **JSON-LD blocks:** `{self.json_ld_count}`",
        ]
        if self.head_blocking_scripts:
            lines.append("\n### Blocking `<head>` Scripts")
            for src in self.head_blocking_scripts[:10]:
                lines.append(f"- `{src}`")
        return "\n".join(lines)


def analyze_html(html: str, url: str = "https://example.com") -> AuditReport:
    """Analyze raw storefront HTML for common speed and technical SEO defects."""
    soup = BeautifulSoup(html, "html.parser")
    domain = urlparse(url).netloc.lower().removeprefix("www.") or "unknown"

    all_scripts = [s.get("src", "").strip() for s in soup.find_all("script") if s.get("src")]
    head_blocking = [
        s.get("src", "").strip()
        for s in (soup.head.find_all("script") if soup.head else [])
        if s.get("src")
        and not s.has_attr("async")
        and not s.has_attr("defer")
        and s.get("type") != "module"
    ]

    lower_html = html.lower()
    detected_apps = sorted(
        label
        for sig, label in KNOWN_APP_SIGNATURES.items()
        if sig in lower_html or any(sig in src.lower() for src in all_scripts)
    )

    imgs = soup.find_all("img")
    missing_lazy = sum(
        1 for idx, img in enumerate(imgs) if idx >= 2 and (img.get("loading") or "").lower() != "lazy"
    )
    missing_dims = sum(
        1 for img in imgs if not (img.get("width") and img.get("height"))
    )
    json_ld_count = len(soup.find_all("script", type="application/ld+json"))
    is_shopify = "cdn.shopify.com" in lower_html or "shopify.theme" in lower_html

    return AuditReport(
        url=url,
        domain=domain,
        is_shopify=is_shopify,
        external_scripts=len(all_scripts),
        head_blocking_scripts=head_blocking,
        detected_apps=detected_apps,
        total_images=len(imgs),
        images_missing_lazy_below_fold=missing_lazy,
        images_missing_dimensions=missing_dims,
        json_ld_count=json_ld_count,
    )


def fetch_and_analyze(url: str, timeout: float = 15.0) -> AuditReport:
    target = url if url.startswith(("http://", "https://")) else f"https://{url}"
    headers = {"User-Agent": "shopify-bloat-audit/0.1"}
    with httpx.Client(timeout=timeout, follow_redirects=True, headers=headers) as client:
        resp = client.get(target)
        resp.raise_for_status()
        return analyze_html(resp.text, url=str(resp.url))
