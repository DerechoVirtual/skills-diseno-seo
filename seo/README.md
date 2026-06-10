# skills-seo — SEO

Colección de **Agent Skills de Claude**. Cada carpeta es una skill autónoma con su `SKILL.md`.

## Instalación

Copia la carpeta de la skill a tu directorio de skills:

```
~/.claude/skills/<nombre-skill>/
```

## Catálogo (31 skills)

| Skill | Qué hace |
|---|---|
| `seo` | Comprehensive SEO analysis for any website or business type. Full site audits, single-page analysis, technical SEO (crawlability, indexability, Core Web Vitals … |
| `seo-ahrefs` | Ahrefs API analyst (extension). Reads referring domains, backlinks, organic keywords, and content explorer data via the official @ahrefs/mcp server. Pairs with … |
| `seo-audit` | Full website SEO audit with parallel subagent delegation. Crawls up to 500 pages, detects business type, delegates to up to 15 specialists (8 always + 7 conditi… |
| `seo-backlinks` | Backlink profile analysis: referring domains, anchor text distribution, toxic link detection, competitor gap analysis. Works with free APIs (Moz, Bing Webmaster… |
| `seo-bing` | Bing Webmaster Tools + IndexNow extension. Microsoft Copilot citations are fed by the Bing index; this skill makes Bing visibility, link data, and IndexNow URL … |
| `seo-cluster` | > |
| `seo-competitor-pages` | > |
| `seo-content` | > |
| `seo-content-brief` | > |
| `seo-dataforseo` | > |
| `seo-drift` | > |
| `seo-ecommerce` | > |
| `seo-firecrawl` | > |
| `seo-flow` | > |
| `seo-geo` | > |
| `seo-google` | > |
| `seo-hreflang` | > |
| `seo-image-gen` | AI image generation for SEO assets: OG/social preview images, blog hero images, schema images, product photography, infographics. Powered by Gemini via nanobana… |
| `seo-images` | > |
| `seo-local` | > |
| `seo-maps` | > |
| `seo-page` | > |
| `seo-plan` | > |
| `seo-profound` | Profound LLM citation tracker (extension). Time-series brand citation rates across ChatGPT, Perplexity, and other LLMs. Pairs with seo-seranking for triangulate… |
| `seo-programmatic` | > |
| `seo-schema` | > |
| `seo-seranking` | SE Ranking AI visibility analyst (extension). Tracks AI Share-of-Voice across ChatGPT, Gemini, Perplexity, AI Overviews, and AI Mode in a single query. Highest-… |
| `seo-sitemap` | > |
| `seo-sxo` | > |
| `seo-technical` | > |
| `seo-unlighthouse` | Multi-page Lighthouse audit via the MIT-licensed Unlighthouse CLI. Free-tier alternative to running PageSpeed against every URL on a site — no API quota burn, r… |

## Notas
- Las API keys se leen de variables de entorno; **no** hay credenciales en el código.
- Se excluyeron outputs generados, ejemplos pesados y binarios grandes; las imágenes se optimizaron a <1 MB.
