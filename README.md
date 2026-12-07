# Beslutsradar

A free, SEO-driven lead magnet for [kommunradar.online](https://kommunradar.online):
one radar page per Swedish municipality (all 290) that shows where protokoll,
upphandlingar and bygg-/markärenden are published — and converts visitors into
Kommunradar subscribers (7-day trial, founder price, free weekly letter).

Built as a Mistral App: a single FastAPI module (`apps/api`), no database.

## Pages

| Path              | Purpose                                                                 |
| ----------------- | ----------------------------------------------------------------------- |
| `/`               | Landing page with live municipality search (vanilla JS, no framework)  |
| `/kommun`         | Index of all 290 kommuner, grouped by län                               |
| `/kommun/{slug}`  | Per-kommun radar page: official sources, FAQ + JSON-LD, CTAs (UTM-tagged) |
| `/sitemap.xml`    | All public URLs                                                         |
| `/robots.txt`     | Points crawlers at the sitemap                                          |
| `/api/health`     | Health probes (capability standard)                                     |

All outgoing municipal links are the kommun's own public pages (website +
site-restricted Google searches), so the tool stays accurate without scraping.

## Data

`apps/api/src/api/data/kommuner.json` — kommunkoder and names follow SCB
conventions ([sjbrg/swedish-geodata](https://github.com/sjbrg/swedish-geodata),
CC0); official websites come from a Wikidata P856 snapshot (see
`apps/api/src/api/data/README.md`).

## Run and test

```bash
bash tools/install.sh
bash tools/uv.sh run --all-packages pytest apps/api/tests -q
mistral dev --no-open   # local dev server
```

## Deploy

```bash
mistral login
mistral deploy          # builds the pushed commit and deploys to production
```

`mistral deploy` requires the Mistral plan to include Apps (pay-as-you-go).
After the first deploy, publish to the apps catalog from Vibe if desired.
