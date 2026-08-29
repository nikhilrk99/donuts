# donuts — Treehouse Industry Digest (POC)

A prototype that curates domain/industry updates for **Treehouse**, a residential electrification
company (EV chargers + home batteries). It pulls from 10 fixed sources, scores each update for
relevance using an LLM, and generates a ranked, actionable Markdown digest.

This POC uses mocked/sample articles for all 10 sources (see [data/sources.json](data/sources.json))
rather than live scraping, so the focus is on the curation and presentation logic.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Get a free API key from [console.groq.com/keys](https://console.groq.com/keys) and add it to `.env`:

```
GROQ_API_KEY=your-key-here
```

## Run

```bash
python main.py
```

This writes a dated digest to `digests/YYYY-MM-DD-treehouse-digest.md`, ranking the 10 most relevant
updates (out of all mock articles) into categories, each with a summary, why it matters to Treehouse,
and a suggested action.

## Structure

- `data/sources.json` — 10 hardcoded sources with mock articles (swap in real feeds/APIs later)
- `curation/` — scoring (via the Groq API) and ranking pipeline
- `digest/` — renders curated items into a Markdown digest
- `main.py` — entry point
