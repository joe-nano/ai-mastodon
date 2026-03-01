from fastapi import FastAPI, HTTPException
from ai_mastodon.client import MastodonClient
from ai_mastodon.analytics import summary

app = FastAPI(title="ai-mastodon")


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/post")
def post_toot(payload: dict):
    text = payload.get("text")
    visibility = payload.get("visibility", "public")
    if not text:
        raise HTTPException(status_code=400, detail="Missing 'text'")
    client = MastodonClient()
    status = client.post(text=text, visibility=visibility)
    return {"id": status["id"], "url": status.get("url")}


@app.post("/analytics/refresh")
def refresh_metrics(limit: int = 20):
    client = MastodonClient()
    count = client.refresh_metrics(limit=limit)
    return {"refreshed": count}


@app.get("/analytics/summary")
def analytics_summary(days: int = 7):
    return summary(days=days)
