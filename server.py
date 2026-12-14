"""Lightweight MCP JSON-RPC 2.0 stdio server wrapping 17 Apify B2B Intelligence Actors."""
from __future__ import annotations

import json
import os
import sys
from typing import Any

import httpx

PROTOCOL_VERSION = "2024-11-05"
SERVER_INFO = {"name": "apify-mcp-b2b-suite", "version": "1.2.0"}

TOOLS: list[dict[str, Any]] = [
    {
        "name": "b2b_website_signal_enricher",
        "actor": "b2b-website-signal-enricher",
        "description": "Extract public emails, WhatsApp links, socials, CMS/e-commerce stack, ad pixels, CRMs, and payment gateways from company domains.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "domains": {"type": "array", "items": {"type": "string"}, "description": "List of domains or URLs to enrich."}
            },
            "required": ["domains"],
        },
    },
    {
        "name": "ai_search_geo_readiness_auditor",
        "actor": "ai-search-geo-readiness-auditor",
        "description": "Audit robots.txt for GPTBot/ClaudeBot/PerplexityBot/OAI-SearchBot, validate /llms.txt, JSON-LD & SSR readiness (0-100 score).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "domains": {"type": "array", "items": {"type": "string"}, "description": "List of domains to audit for AI search readiness."}
            },
            "required": ["domains"],
        },
    },
    {
        "name": "domain_deliverability_security_auditor",
        "actor": "domain-deliverability-security-auditor",
        "description": "Audit MX/email provider, SPF, DMARC, DKIM, BIMI, SSL expiry, and HTTP security headers (HSTS/CSP) with 0-100 score.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "domains": {"type": "array", "items": {"type": "string"}, "description": "List of domains to audit."}
            },
            "required": ["domains"],
        },
    },
    {
        "name": "shopify_store_apps_theme_analyzer",
        "actor": "shopify-store-apps-theme-analyzer",
        "description": "Detect active Shopify theme, 25+ installed apps, catalog price stats, currency, and public contacts.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "storeUrls": {"type": "array", "items": {"type": "string"}, "description": "Shopify store URLs or domains."}
            },
            "required": ["storeUrls"],
        },
    },
    {
        "name": "ats_hiring_intent_jobs_scraper",
        "actor": "ats-hiring-intent-jobs-scraper",
        "description": "Query Greenhouse, Lever, and Ashby job boards via official JSON APIs with buying-intent department tags.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "boardUrls": {"type": "array", "items": {"type": "string"}, "description": "Greenhouse, Lever, or Ashby board URLs."}
            },
            "required": ["boardUrls"],
        },
    },
    {
        "name": "ecommerce_price_delta_monitor",
        "actor": "ecommerce-price-delta-monitor",
        "description": "Stateful price & stock delta monitor for Shopify, VTEX, and WooCommerce emitting only real changes.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "storeUrls": {"type": "array", "items": {"type": "string"}, "description": "E-commerce store URLs to monitor."}
            },
            "required": ["storeUrls"],
        },
    },
    {
        "name": "vtex_tiendanube_product_scraper",
        "actor": "vtex-tiendanube-product-scraper",
        "description": "Extract normalized SKU, EAN, variant prices, discounts, and stock from LATAM VTEX & Tiendanube/Nuvemshop stores.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "storeUrls": {"type": "array", "items": {"type": "string"}, "description": "VTEX or Tiendanube store URLs."}
            },
            "required": ["storeUrls"],
        },
    },
    {
        "name": "rss_changelog_delta_monitor",
        "actor": "rss-changelog-delta-monitor",
        "description": "Stateful RSS, Atom & product changelog delta monitor with keyword filtering.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "feedUrls": {"type": "array", "items": {"type": "string"}, "description": "RSS/Atom feed URLs."}
            },
            "required": ["feedUrls"],
        },
    },
    {
        "name": "saas_status_outage_monitor",
        "actor": "saas-status-outage-monitor",
        "description": "Check Statuspage.io & Instatus operational status, degraded components, and active incidents.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "statusUrls": {"type": "array", "items": {"type": "string"}, "description": "Status page URLs."}
            },
            "required": ["statusUrls"],
        },
    },
    {
        "name": "app_review_pain_point_miner",
        "actor": "app-review-pain-point-miner",
        "description": "Mine 1-3 star reviews from Apple App Store and Shopify App Store with automatic pain-point tags.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "appUrls": {"type": "array", "items": {"type": "string"}, "description": "App Store or Shopify App Store URLs."}
            },
            "required": ["appUrls"],
        },
    },
    {
        "name": "latam_fx_parallel_rates_api",
        "actor": "latam-fx-parallel-rates-api",
        "description": "Fetch live Argentina Blue/MEP/CCL/Oficial and 10 LATAM USD exchange rates with parallel spreads.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "currencies": {"type": "array", "items": {"type": "string"}, "description": "Optional ISO currency codes (e.g. ARS, BRL, MXN)."}
            },
        },
    },
    {
        "name": "oss_package_cve_risk_auditor",
        "actor": "oss-package-cve-risk-auditor",
        "description": "Audit PyPI & npm packages against OSV.dev CVEs, release freshness, and supply-chain risk (0-100 score).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "packages": {"type": "array", "items": {"type": "string"}, "description": "Packages like 'pypi:httpx' or 'npm:axios'."}
            },
            "required": ["packages"],
        },
    },
    {
        "name": "wordpress_plugin_opportunity_miner",
        "actor": "wordpress-plugin-opportunity-miner",
        "description": "Mine WordPress.org plugins with high active installs and low ratings or stale updates for micro-SaaS opportunities.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "queries": {"type": "array", "items": {"type": "string"}, "description": "Search keywords on WordPress.org plugin directory."}
            },
            "required": ["queries"],
        },
    },
    {
        "name": "universal_ecommerce_product_jsonld_extractor",
        "actor": "universal-ecommerce-product-jsonld-extractor",
        "description": "Extract normalized title, brand, SKU, price, currency & stock from any product URL via JSON-LD/OpenGraph.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "urls": {"type": "array", "items": {"type": "string"}, "description": "Product page URLs."}
            },
            "required": ["urls"],
        },
    },
    {
        "name": "global_company_kyb_lei_sec_enricher",
        "actor": "global-company-kyb-lei-sec-enricher",
        "description": "Verify legal entities globally via official GLEIF LEI Registry & US SEC EDGAR (10-K/10-Q/8-K filings, CIK, jurisdiction).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "companies": {"type": "array", "items": {"type": "string"}, "description": "Company names, tickers, or LEI codes."}
            },
            "required": ["companies"],
        },
    },
    {
        "name": "rdap_domain_whois_expiry_monitor",
        "actor": "rdap-domain-whois-expiry-monitor",
        "description": "Query official RDAP (RFC 7483) WHOIS registries for registrar, IANA ID, expiration date, daysUntilExpiry, DNSSEC & transfer lock.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "domains": {"type": "array", "items": {"type": "string"}, "description": "List of domains to inspect."}
            },
            "required": ["domains"],
        },
    },
    {
        "name": "ssl_certificate_ct_subdomain_monitor",
        "actor": "ssl-certificate-ct-subdomain-monitor",
        "description": "Inspect live SSL/TLS certificates, expiry, HTTP security headers (0-100 score), and crt.sh Certificate Transparency subdomains.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "domains": {"type": "array", "items": {"type": "string"}, "description": "List of domains to monitor."}
            },
            "required": ["domains"],
        },
    },
]

TOOL_BY_NAME = {t["name"]: t for t in TOOLS}


def _write_message(msg: dict[str, Any]) -> None:
    sys.stdout.write(json.dumps(msg, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def _error_response(req_id: Any, code: int, message: str) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}}


def _call_apify_actor(actor_slug: str, arguments: dict[str, Any]) -> dict[str, Any]:
    token = os.environ.get("APIFY_TOKEN") or os.environ.get("APIFY_API_TOKEN")
    if not token:
        return {
            "content": [{"type": "text", "text": "APIFY_TOKEN environment variable is required to invoke Apify Actors."}],
            "isError": True,
        }
    url = f"https://api.apify.com/v2/acts/stdelprato~{actor_slug}/run-sync-get-dataset-items"
    try:
        resp = httpx.post(
            url,
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
            json=arguments,
            timeout=60.0,
        )
        resp.raise_for_status()
        items = resp.json()
        return {
            "content": [{"type": "text", "text": json.dumps(items, ensure_ascii=False)}],
            "isError": False,
        }
    except Exception as exc:
        return {
            "content": [{"type": "text", "text": f"Apify call failed for {actor_slug}: {exc}"}],
            "isError": True,
        }


def handle_request(req: dict[str, Any]) -> dict[str, Any] | None:
    req_id = req.get("id")
    method = req.get("method", "")
    params = req.get("params") or {}

    if method == "notifications/initialized" or req_id is None:
        return None
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {}},
                "serverInfo": SERVER_INFO,
            },
        }
    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}
    if method == "tools/list":
        public_tools = [
            {"name": t["name"], "description": t["description"], "inputSchema": t["inputSchema"]}
            for t in TOOLS
        ]
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": public_tools}}
    if method == "tools/call":
        name = params.get("name", "")
        tool = TOOL_BY_NAME.get(name)
        if not tool:
            return _error_response(req_id, -32602, f"Unknown tool: {name}")
        result = _call_apify_actor(tool["actor"], params.get("arguments") or {})
        return {"jsonrpc": "2.0", "id": req_id, "result": result}

    return _error_response(req_id, -32601, f"Method not found: {method}")


def main() -> None:
    for line in sys.stdin:
        raw = line.strip()
        if not raw:
            continue
        try:
            req = json.loads(raw)
        except json.JSONDecodeError as exc:
            _write_message(_error_response(None, -32700, f"Parse error: {exc}"))
            continue
        resp = handle_request(req)
        if resp is not None:
            _write_message(resp)


if __name__ == "__main__":
    main()
