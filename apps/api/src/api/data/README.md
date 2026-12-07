# Data

`kommuner.json` — Sweden's 290 municipalities.

- Codes, names and county codes: SCB conventions, via the public
  [sjbrg/swedish-geodata](https://github.com/sjbrg/swedish-geodata) CSV (CC0).
- Official website per municipality: Wikidata (P856), snapshot taken 2026-12;
  six missing entries filled manually and verified over HTTPS.

Regenerate: query
`https://query.wikidata.org/sparql` for `?item wdt:P31 wd:Q127448; wdt:P856 ?webb`
and match on the Swedish label.
