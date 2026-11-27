# MCP server catalog for hackathons

_Checked Nov 27, 2026 against the official MCP registry, vendor READMEs and the Claude Code MCP docs. ✔ = the exact command appears in vendor docs. **[unverified]** = not confirmed._

`/kickoff` uses this file to recommend servers for the problem. **Commit only 2–4 servers.** Each
one adds startup time, auth prompts and points of failure. Add the rest per person with local scope:

```bash
claude mcp add --transport http <name> <url>          # remote (H)
claude mcp add <name> -- <command ...>                 # local stdio (S)
```

**Commit column:**
- **C**: safe to commit in `.mcp.json` (no secret; OAuth via `/mcp`).
- **E**: commit only with `${ENV_VAR}` placeholders.
- **U**: each person adds it themselves.

Already in this repo: **Playwright** (`.mcp.json`) and **Context7** (plugin).

| Server | Cmd | Auth | Commit | Use when the problem involves… |
|---|---|---|---|---|
| **Docs, code, QA** |||||
| Context7 | plugin `context7@claude-plugins-official`, or `H https://mcp.context7.com/mcp` ✔ | none / free key | C | current library docs (pandas 3, Streamlit, Next.js) |
| Playwright | `S npx -y @playwright/mcp@latest` ✔ | none | C | screenshots, UI checks, JS-heavy scraping |
| Chrome DevTools | `S npx -y chrome-devtools-mcp@latest` ✔ | none | C | performance, console/network debugging |
| GitHub | `H https://api.githubcopilot.com/mcp/` + PAT header ✔ | PAT | U | issues/PRs (the `gh` CLI is lighter) |
| Sentry | `H https://mcp.sentry.dev/mcp` ✔ | OAuth | C | production error triage |
| **Web data** |||||
| Exa | `H https://mcp.exa.ai/mcp` ✔ | none (rate-limited) | C | semantic web search, research |
| Tavily | `H https://mcp.tavily.com/mcp/` ✔ | OAuth | C | search plus extraction |
| Firecrawl | `H https://mcp.firecrawl.dev/v2/mcp` | none for scrape; key for crawl | C/U | website → markdown, crawling |
| Brave Search | `S npx -y @brave/brave-search-mcp-server` + `BRAVE_API_KEY` | key | E | web/news search |
| Apify | `H https://mcp.apify.com/` | OAuth | C | Maps, social, e-commerce scrapers |
| Fetch | `S uvx mcp-server-fetch` | none | C | read one URL (Claude Code has WebFetch built in) |
| **Data & databases** |||||
| DuckDB (local) | `S uvx mcp-server-motherduck --db-path :memory: --read-write` ✔ | none | C | SQL over CSV/Parquet in `data/` |
| Hugging Face | `H "https://huggingface.co/mcp?login"` ✔ | OAuth | C | models, datasets, Spaces |
| MoSPI eSankhyiki | `H https://mcp.mospi.gov.in/` (beta) | none | C | Indian GDP, CPI, PLFS, IIP |
| Supabase | `H "https://mcp.supabase.com/mcp?project_ref=REF&read_only=true"` ✔ | OAuth | C | Postgres/auth/storage backend |
| Neon | `H https://mcp.neon.tech/mcp` | OAuth | C | serverless Postgres |
| Postgres/MySQL (DBHub) | `S npx -y @bytebase/dbhub --dsn "…"` ✔ | DSN (password) | U | an existing DB (use a read-only user) |
| BigQuery | `H https://bigquery.googleapis.com/mcp` | Google OAuth | U | public datasets (3,000-row result cap) |
| Snowflake | `S uvx snowflake-labs-mcp` + `SNOWFLAKE_*` | user/key | E/U | sponsor-provided warehouse |
| Kaggle | **[unverified]** official MCP; use the `kaggle` CLI | token | U | competitions, datasets |
| **Design** |||||
| shadcn/ui | `npx shadcn@latest mcp init --client claude` | none | C | React components (`/web-app`) |
| Figma | `H https://mcp.figma.com/mcp` | OAuth (free tier ≈ 6–20 calls/month) | C | design to code with a paid seat |
| 21st.dev Magic | `H https://21st.dev/api/mcp` + `x-api-key` | key | E | generated UI components |
| **Deploy** |||||
| Vercel | `H https://mcp.vercel.com` | OAuth | C | Next.js deploys |
| Netlify | `S npx -y @netlify/mcp` ✔ | login | C | static sites |
| Cloudflare | `H https://docs.mcp.cloudflare.com/mcp` (+ product servers) | none/OAuth | C | Workers, D1/R2 |
| Render | `H https://mcp.render.com/mcp` + Bearer key | key | E | APIs/workers |
| Railway | `railway mcp install` ✔ | CLI login | U | full-stack deploys |
| **Team** |||||
| Notion | `H https://mcp.notion.com/mcp` ✔ | OAuth | C | specs, shared docs |
| Linear | `H https://mcp.linear.app/mcp` | OAuth | C | task board |
| Slack | `claude plugin install slack` | OAuth + admin | U | team chat |
| **Domain APIs** |||||
| Google Maps (Grounding Lite) | `H https://mapstools.googleapis.com/mcp` + key header | key + billing | E | places, routes |
| Mapbox | `S npx -y @mapbox/mcp-server` + `MAPBOX_ACCESS_TOKEN` | token | E/U | geocoding, isochrones |
| OpenStreetMap | `S npx -y @cyanheads/openstreetmap-mcp-server` (community) | none | C | geodata without billing |
| Open-Meteo | `S npx -y -p open-meteo-mcp-server open-meteo-mcp-server` (community) | none | C | weather, climate, air quality |
| Stripe | `H https://mcp.stripe.com` ✔ | OAuth / test key | U | payments (test mode) |
| Razorpay | `H https://mcp.razorpay.com/mcp` + Basic auth ✔ | key | U | Indian payments/UPI (test mode) |
| Alpha Vantage | `https://mcp.alphavantage.co/mcp` **[unverified auth]** | key | U | stocks, FX, macro data |

## Selection guide
| Problem type | Add |
|---|---|
| Any | Playwright + Context7 (already set up) |
| Data analysis / dashboard | DuckDB, Hugging Face, `kaggle` CLI; MoSPI for Indian stats; BigQuery for public data |
| Needs live web information | one search server (Exa or Tavily) + Firecrawl; Apify for Maps/social |
| Backend / auth | Supabase or Neon (read-only first) |
| Polished website | shadcn (+ Figma with a paid seat, 21st.dev with a key) via `/web-app` |
| Geo / mobility / agriculture | Mapbox or Google Maps; no budget: OpenStreetMap + Open-Meteo |
| Fintech | Stripe/Razorpay test mode, Alpha Vantage |
| Team coordination | Linear or Notion |

## Rules
- Prefer a CLI when it exists (`gh`, `kaggle`, `bq`). CLIs use fewer tokens than MCP tool output.
- Claude Code loads MCP tool schemas lazily ("tool search"), so the cost is mostly output size:
  browser snapshots and SQL dumps. Outputs over 10k tokens trigger a warning.
- `claude -p` and cloud sessions load project servers **without asking**. Keep `.mcp.json` small and read-only.
- Use only vendor namespaces. The registry has many look-alike forks.
- Payment and DB servers can change real data: use test keys and read-only users; never commit DSNs.
- Any number fetched through MCP still needs a `make claims` entry before judges see it.
