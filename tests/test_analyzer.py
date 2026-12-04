from pathlib import Path

from shopify_bloat_audit.analyzer import analyze_html
from shopify_bloat_audit.cli import main

BLOATED_HTML = """<!doctype html>
<html>
<head>
  <script src="https://cdn.shopify.com/s/files/1/theme.js"></script>
  <script src="https://static.klaviyo.com/onsite/js/klaviyo.js"></script>
  <script src="https://widget.privy.com/assets/widget.js" defer></script>
</head>
<body>
  <script>window.Shopify = window.Shopify || {}; Shopify.theme = { name: "Dawn" };</script>
  <img src="hero.jpg" width="1200" height="800" />
  <img src="banner2.jpg" width="800" height="600" />
  <img src="prod1.jpg" />
  <img src="prod2.jpg" loading="lazy" width="400" height="400" />
</body>
</html>
"""

CLEAN_HTML = """<!doctype html>
<html>
<head>
  <script src="https://cdn.shopify.com/s/files/1/theme.js" defer></script>
  <script type="application/ld+json">{"@type":"Product"}</script>
</head>
<body>
  <img src="hero.jpg" width="1200" height="800" />
  <img src="banner2.jpg" width="800" height="600" />
  <img src="prod1.jpg" loading="lazy" width="400" height="400" />
</body>
</html>
"""


def test_detects_shopify_bloat_and_cls():
    rep = analyze_html(BLOATED_HTML, "https://example-shop.com")
    assert rep.is_shopify is True
    assert rep.external_scripts == 3
    assert len(rep.head_blocking_scripts) == 2
    assert "Klaviyo" in rep.detected_apps
    assert "Privy Popups" in rep.detected_apps
    assert rep.images_missing_lazy_below_fold == 1
    assert rep.images_missing_dimensions == 1
    assert rep.json_ld_count == 0


def test_clean_html_passes_zero_blocking():
    rep = analyze_html(CLEAN_HTML, "https://clean.example.com")
    assert rep.is_shopify is True
    assert rep.head_blocking_scripts == []
    assert rep.images_missing_lazy_below_fold == 0
    assert rep.images_missing_dimensions == 0
    assert rep.json_ld_count == 1


def test_cli_json_on_local_file(tmp_path: Path, capsys):
    f = tmp_path / "demo.html"
    f.write_text(BLOATED_HTML, encoding="utf-8")
    assert main([str(f), "--json"]) == 0
    out = capsys.readouterr().out
    assert '"is_shopify": true' in out
