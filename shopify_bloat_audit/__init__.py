"""Storefront bloat and Core Web Vitals static HTML analyzer."""

from .analyzer import AuditReport, analyze_html, fetch_and_analyze

__all__ = ["AuditReport", "analyze_html", "fetch_and_analyze"]
