# Apify B2B Intelligence, KYB, Domain Security & E-Commerce MCP Server Suite

[![stdelprato/apify-mcp-b2b-suite MCP server](https://glama.ai/mcp/servers/stdelprato/apify-mcp-b2b-suite/badges/score.svg)](https://glama.ai/mcp/servers/stdelprato/apify-mcp-b2b-suite)

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-stdelprato-apify-mcp-b2b-suite-df336d8e/badge.svg)](https://www.tensorblock.co/mcp/servers/github-stdelprato-apify-mcp-b2b-suite-df336d8e)

A curated suite of **17 ultra-fast (<2s), HTTP-first Model Context Protocol (MCP) tools** hosted on Apify (`LIMITED_PERMISSIONS`, Pay-Per-Event, compatible with **Claude Desktop, Cursor, Windsurf, ChatGPT, n8n AI Agents**, and autonomous `x402` / Skyfire payments) — also runnable locally or via Docker as a lightweight Python stdio MCP server.

All 17 tools run on pure async HTTP/2 (256 MB RAM, zero headless browsers) with compact JSON output designed to fit cleanly inside LLM context windows — and **$0 charged for unreachable, invalid, or empty targets**.

---

## Option 1: Hosted MCP Server Connection (Zero Install)

Add all 17 tools to your MCP client via Apify's hosted MCP Server:

```
https://mcp.apify.com/?actors=stdelprato/b2b-website-signal-enricher,stdelprato/ai-search-geo-readiness-auditor,stdelprato/domain-deliverability-security-auditor,stdelprato/shopify-store-apps-theme-analyzer,stdelprato/ats-hiring-intent-jobs-scraper,stdelprato/ecommerce-price-delta-monitor,stdelprato/vtex-tiendanube-product-scraper,stdelprato/rss-changelog-delta-monitor,stdelprato/saas-status-outage-monitor,stdelprato/app-review-pain-point-miner,stdelprato/latam-fx-parallel-rates-api,stdelprato/oss-package-cve-risk-auditor,stdelprato/wordpress-plugin-opportunity-miner,stdelprato/universal-ecommerce-product-jsonld-extractor,stdelprato/global-company-kyb-lei-sec-enricher,stdelprato/rdap-domain-whois-expiry-monitor,stdelprato/ssl-certificate-ct-subdomain-monitor
```

### Claude Desktop / Cursor (`mcp.json`)

```json
{
  "mcpServers": {
    "stdelprato-b2b-intel": {
      "url": "https://mcp.apify.com/?actors=stdelprato/b2b-website-signal-enricher,stdelprato/ai-search-geo-readiness-auditor,stdelprato/domain-deliverability-security-auditor,stdelprato/shopify-store-apps-theme-analyzer,stdelprato/ats-hiring-intent-jobs-scraper,stdelprato/ecommerce-price-delta-monitor,stdelprato/vtex-tiendanube-product-scraper,stdelprato/rss-changelog-delta-monitor,stdelprato/saas-status-outage-monitor,stdelprato/app-review-pain-point-miner,stdelprato/latam-fx-parallel-rates-api,stdelprato/oss-package-cve-risk-auditor,stdelprato/wordpress-plugin-opportunity-miner,stdelprato/universal-ecommerce-product-jsonld-extractor,stdelprato/global-company-kyb-lei-sec-enricher,stdelprato/rdap-domain-whois-expiry-monitor,stdelprato/ssl-certificate-ct-subdomain-monitor",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

## Option 2: Docker / Stdio MCP Server (`server.py`)

```bash
docker build -t apify-mcp-b2b-suite .
docker run -i --rm -e APIFY_TOKEN=YOUR_APIFY_API_TOKEN apify-mcp-b2b-suite
```

Or directly with Python:

```bash
pip install -r requirements.txt
APIFY_TOKEN=YOUR_APIFY_API_TOKEN python server.py
```

---

## Included MCP Tools (17)

| # | Tool | What It Does | Typical Latency |
|---|---|---|---|
| 1 | [B2B Website Signal & Contact Enricher](https://apify.com/stdelprato/b2b-website-signal-enricher) | Extracts emails, WhatsApp, socials, Shopify/VTEX/Tiendanube/CMS stack, ad pixels, CRMs, and MercadoPago/Stripe ($0 dead domains) | ~1.5s |
| 2 | [AI Search Readiness, GEO & llms.txt Bulk Auditor](https://apify.com/stdelprato/ai-search-geo-readiness-auditor) | Audits `robots.txt` for GPTBot/ClaudeBot/PerplexityBot/OAI-SearchBot, validates `/llms.txt`, JSON-LD & SSR risk (0–100 score) | ~0.9s |
| 3 | [Domain Email Deliverability & Security Auditor](https://apify.com/stdelprato/domain-deliverability-security-auditor) | Audits MX/provider, SPF, DMARC, DKIM, BIMI, SSL expiry, and HTTP security headers (HSTS/CSP) with 0–100 score | ~0.6s |
| 4 | [Shopify Store Apps, Theme & Catalog Analyzer](https://apify.com/stdelprato/shopify-store-apps-theme-analyzer) | Detects active Shopify theme, 25+ apps (Klaviyo, Gorgias, Yotpo, ReCharge, Judge.me, Triple Whale), catalog price stats & contacts | ~1.1s |
| 5 | [ATS Jobs & Hiring Intent Scraper](https://apify.com/stdelprato/ats-hiring-intent-jobs-scraper) | Queries Greenhouse, Lever, and Ashby JSON APIs with buying-intent department tags (`ai_ml`, `sales_gtm`, `engineering`, `security`) | ~1.2s |
| 6 | [E-Commerce Price & Stock Delta Monitor](https://apify.com/stdelprato/ecommerce-price-delta-monitor) | Stateful monitor for Shopify, VTEX & WooCommerce emitting only real price drops, promos, and stockouts | ~1.1s |
| 7 | [VTEX & Tiendanube / Nuvemshop Product Scraper](https://apify.com/stdelprato/vtex-tiendanube-product-scraper) | Unified LATAM catalog extractor (SKU, EAN, variant prices, discounts, exact stock) | ~2.5s |
| 8 | [RSS, Atom & Product Changelog Delta Monitor](https://apify.com/stdelprato/rss-changelog-delta-monitor) | Stateful keyword-filtered feed monitor emitting only brand-new entries | ~1.0s |
| 9 | [SaaS Status Page & Outage Monitor](https://apify.com/stdelprato/saas-status-outage-monitor) | Checks Statuspage.io & Instatus operational status, degraded components, and active incidents | ~0.3s |
| 10 | [App Store & Shopify App Review Pain-Point Miner](https://apify.com/stdelprato/app-review-pain-point-miner) | Extracts 1–3★ reviews from Apple App Store (multi-country) & Shopify App Store with automatic pain-point tags | ~1.4s |
| 11 | [LATAM FX & Parallel Dollar Rates API](https://apify.com/stdelprato/latam-fx-parallel-rates-api) | Live Argentina Blue/MEP/CCL/Oficial + 10 LATAM USD exchange rates with official spread calculation | ~1.3s |
| 12 | [OSS Package CVE & Supply-Chain Risk Auditor](https://apify.com/stdelprato/oss-package-cve-risk-auditor) | Audits PyPI & npm packages against OSV.dev CVEs, release freshness, and deprecation risk (0–100 score) | ~0.4s |
| 13 | [WordPress Plugin Opportunity & Pain-Point Miner](https://apify.com/stdelprato/wordpress-plugin-opportunity-miner) | Mines WordPress.org plugins with high active installs + low ratings or stale updates for micro-SaaS acquisition/build ideas | ~0.6s |
| 14 | [Universal E-Commerce Product & Price JSON-LD Extractor](https://apify.com/stdelprato/universal-ecommerce-product-jsonld-extractor) | Extracts normalized title, brand, SKU, price, currency & stock from any store via Schema.org JSON-LD, OpenGraph & Shopify JSON | ~1.2s |
| 15 | [Global Company KYB & Legal Entity Enricher (GLEIF + SEC)](https://apify.com/stdelprato/global-company-kyb-lei-sec-enricher) | Verifies legal entities globally via official GLEIF LEI & SEC EDGAR (`10-K`/`10-Q`/`8-K` filings, CIK, jurisdiction, HQ address) | ~0.9s |
| 16 | [RDAP Domain WHOIS, Registrar & Expiry Monitor](https://apify.com/stdelprato/rdap-domain-whois-expiry-monitor) | Official RDAP (RFC 7483) WHOIS lookup: registrar, IANA ID, expiration date, `daysUntilExpiry`, DNSSEC & transfer lock | ~0.6s |
| 17 | [SSL/TLS Certificate, Headers & CT Subdomain Monitor](https://apify.com/stdelprato/ssl-certificate-ct-subdomain-monitor) | Live TLS cert expiry, SANs, HTTP security header grader (0–100) & `crt.sh` Certificate Transparency subdomain discovery | ~1.2s |

## REST API (RapidAPI Hub)

Prefer a direct REST API with OpenAPI docs? Use our hosted APIs on RapidAPI:
- https://rapidapi.com/stdelprato/api/b2b-domain-intelligence-geo-deliverability
- https://rapidapi.com/stdelprato/api/global-kyb-e-commerce-json-ld-latam-fx-api

---

## Companion n8n Workflow Templates

- [E-Commerce Price Drop & Stockout Alerts (n8n)](https://github.com/stdelprato/n8n-ecommerce-price-delta-alerts)
- [B2B Lead Enrichment Workflow (n8n)](https://github.com/stdelprato/n8n-b2b-lead-enrichment-apify)
- [B2B Prospect Full Audit Suite: Contacts + GEO + Deliverability (n8n)](https://github.com/stdelprato/n8n-b2b-prospect-audit-suite)

## Author & Full Store Profile

- Apify Store: https://apify.com/stdelprato
- LinkedIn: https://www.linkedin.com/in/stdelprato

## License

MIT
