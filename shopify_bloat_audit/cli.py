"""CLI entry point for shopify-bloat-audit."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .analyzer import analyze_html, fetch_and_analyze


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="shopify-bloat-audit",
        description="Audit a storefront URL or HTML file for script bloat, render-blocking tags, and CLS risks.",
    )
    parser.add_argument("target", help="Live URL (https://...) or path to a local HTML file")
    parser.add_argument("--json", action="store_true", help="Print JSON instead of Markdown")
    args = parser.parse_args(argv)

    candidate = Path(args.target)
    if candidate.exists() and candidate.is_file():
        report = analyze_html(candidate.read_text(encoding="utf-8", errors="ignore"), url=f"https://{candidate.stem}.local")
    else:
        report = fetch_and_analyze(args.target)

    if args.json:
        print(json.dumps(report.to_dict(), indent=2))
    else:
        print(report.to_markdown())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
