# Directions — QuantumNest-CrawlOrchestrator

## What this is
BFS site crawler orchestrated by an LLM that ranks which discovered links to follow next based on a goal.

## Setup
1. `python -m venv .venv && source .venv/bin/activate`
2. `pip install -r requirements.txt`
3. `cp .env.example .env` → `OPENAI_API_KEY`

## Run
```bash
python -m src.main crawl https://example.com --goal "Find contact or about information" --max 5
```

## API keys
| Variable | Required | Source |
|----------|----------|--------|
| OPENAI_API_KEY | Yes | https://platform.openai.com/api-keys |
| CRAWL_MAX_PAGES | No | default 8 |
