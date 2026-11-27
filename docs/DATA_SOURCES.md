# Data sources cheat-sheet

Fetch commands for common open-data sources, India-focused. **Pre-event:** create the accounts
and API keys below *before* the hackathon, because sign-ups can take hours.

| Source | Best for | Access | Account? |
|---|---|---|---|
| Organisers' data | Always check first | Provided | n/a |
| [Kaggle](https://www.kaggle.com/datasets) | Ready-made CSVs on almost anything | `kaggle` CLI | Yes (API token) |
| [data.gov.in (OGD)](https://data.gov.in) | Indian govt data: education, health, agriculture, district stats | REST API | Yes (free API key) |
| [MoSPI eSankhyiki](https://esankhyiki.mospi.gov.in) | PLFS (jobs/wages), CPI, IIP, national accounts | Web + MCP server (beta) | No |
| [microdata.gov.in](https://microdata.gov.in) | NSSO / PLFS unit-level microdata | Download | Yes (free) |
| [AISHE](https://aishe.gov.in) | Higher-education enrolment, institutions | Reports / tables | No |
| [World Bank](https://data.worldbank.org) | Country indicators, time series | `wbgapi` | No |
| [Hugging Face](https://huggingface.co/datasets) | ML-ready datasets, text corpora | `datasets` lib | Optional |
| [OpenStreetMap / Overpass](https://overpass-turbo.eu) | Locations (schools, hospitals) | API | No |

## Commands

**Kaggle**: put your token at `~/.kaggle/kaggle.json` (never in the repo).
```bash
uvx kaggle datasets download -d <owner>/<dataset-slug> -p data/raw --unzip
uvx kaggle datasets list -s "career guidance india"
```

**data.gov.in**: get a key from "My Account" after signing in, and put it in `.env` as `DATA_GOV_IN_API_KEY`.
```bash
curl "https://api.data.gov.in/resource/<resource_id>?api-key=$DATA_GOV_IN_API_KEY&format=csv&limit=10000" -o data/raw/ogd_<name>.csv
```
The `resource_id` is in the dataset page URL or its "API" tab. Filters: `&filters[state]=Tamil%20Nadu`.

**World Bank** (no key)
```bash
uv add wbgapi
uv run python -c "import wbgapi as wb; wb.data.DataFrame('SL.UEM.TOTL.ZS', 'IND', time=range(2000, 2025)).to_csv('data/raw/wb_unemployment.csv')"
```

**Hugging Face**
```bash
uv add datasets
uv run python -c "from datasets import load_dataset; load_dataset('<org>/<name>', split='train').to_pandas().to_csv('data/raw/hf.csv', index=False)"
```

**MoSPI MCP server (optional, beta)**: lets Claude query official statistics directly.
Add it per user, after checking the current URL on the MoSPI site:
```bash
claude mcp add --transport http mospi https://mcp.mospi.gov.in/
```

## Theme cheat-sheet (Indian datasets teams have used)
| Theme | Datasets |
|---|---|
| Education / careers | [openpsychometrics raw data](http://openpsychometrics.org/_rawdata/) (RIASEC ~146k, Big Five ~1M responses; mostly non-Indian, so say so) · [O*NET interests](https://www.onetcenter.org/dictionary/30.2/text/interests.html) (RIASEC profile per occupation) · [NIRF](https://nirfindia.org/) rankings ([clean tables on Dataful](https://dataful.in/datasets/19320)) · AISHE reports · JoSAA opening/closing ranks (josaa.nic.in, PDFs, so budget parsing time) · PLFS published earnings tables · India Skills Report (employability %) |
| Agriculture | [ICRISAT–TCI District Level Database](https://tci.cornell.edu/data) (571 districts, 1966–2020) · mandi prices and rainfall via data.gov.in |
| Health | NFHS-5 state/district indicators (data.gov.in; [district dashboards](https://geographicinsights.iq.harvard.edu/india.md)) |
| Fintech | NPCI UPI volumes (aggregate); no public fraud microdata, so use labelled synthetic or Kaggle sets |
| Climate / cities | City AQI on [Dataful](https://dataful.in/analysts-pack) · MoSPI [Compendium of Datasets](https://mospi.gov.in/sites/default/files/publication_reports/Compendium_of_Datasets_and_Registries_in_India_2024.pdf) (master index) |

_Compiled from web research in Nov 2026; check each source before relying on it._

## Evaluating a dataset in 5 minutes
1. Does it contain the **outcome** we care about (or a proxy)?
2. Granularity: individual > district > state > national. Coarse data limits the story.
3. Freshness: last 3–5 years? Judges notice 2011 data.
4. Size: under ~200 rows only supports descriptive charts, not ML.
5. Licence and provenance: can we cite it on a slide?
6. Can we join it to something else (state names, district codes, year)?

If nothing real fits, **say so in the pitch** and use a clearly labelled synthetic dataset
generated from published distributions (see `scripts/make_sample_data.py` for the pattern).
