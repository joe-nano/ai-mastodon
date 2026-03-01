# ai-mastodon (MVP)

An MVP service and CLI for posting to Mastodon (“toots”), fetching timelines, and collecting simple analytics. Designed to evolve toward ActivityPub/federation features over time.

## Features (MVP)
- Post text toots to a Mastodon account
- Fetch recent toots and basic engagement metrics (favourites, boosts, replies)
- Store analytics locally in SQLite
- HTTP server (FastAPI) exposing minimal endpoints for health, post, and analytics
- CLI for quick local usage

Planned next steps (federation path):
- Provide a minimal ActivityPub actor + webfinger endpoints (feature-flagged) to explore federation
- Inbound delivery validation + basic outbox/inbox stubs

## Quick Start

1) Requirements
- Python 3.10+

2) Install
```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -r requirements.txt
```

3) Configure
Create a `.env` file:
```
MASTODON_BASE_URL=https://mastodon.social
MASTODON_ACCESS_TOKEN=YOUR_TOKEN_HERE
DATABASE_URL=sqlite:///./data/metrics.db
```

Generate an access token from your Mastodon instance (Preferences → Development → New application). Grant write:statuses, read:accounts, read:statuses, read:favourites, read:notifications.

4) Run API server
```bash
uvicorn ai_mastodon.app:app --reload --port 8080
```

5) CLI examples
```bash
# Post a toot
python -m ai_mastodon.cli post "Hello from ai-mastodon!"

# Fetch recent toots
python -m ai_mastodon.cli list --limit 5

# Show analytics summary
python -m ai_mastodon.cli analytics --days 7
```

## Project Structure
```
ai-mastodon/
  ├─ ai_mastodon/
  │   ├─ app.py               # FastAPI app
  │   ├─ client.py            # Mastodon API client wrapper
  │   ├─ analytics.py         # Metrics model + aggregation
  │   ├─ db.py                # SQLite via SQLAlchemy
  │   ├─ settings.py          # Config via pydantic
  │   └─ cli.py               # Simple CLI
  ├─ tests/
  │   └─ test_smoke.py
  ├─ requirements.txt
  ├─ pyproject.toml
  ├─ .env.example
  ├─ .gitignore
  └─ README.md
```

## License
MIT
