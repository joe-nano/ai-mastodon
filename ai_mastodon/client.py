from mastodon import Mastodon
from typing import List, Optional
from ai_mastodon.settings import settings
from ai_mastodon.analytics import upsert_metric


class MastodonClient:
    def __init__(self):
        self.api = Mastodon(
            access_token=settings.MASTODON_ACCESS_TOKEN,
            api_base_url=settings.MASTODON_BASE_URL,
        )

    def post(self, text: str, visibility: str = "public"):
        status = self.api.status_post(text, visibility=visibility)
        # Persist initial metrics
        upsert_metric(
            status_id=str(status["id"]),
            favs=status.get("favourites_count", 0),
            boosts=status.get("reblogs_count", 0),
            replies=status.get("replies_count", 0),
        )
        return status

    def recent(self, limit: int = 5):
        return self.api.account_statuses(self.api.me()["id"], limit=limit)

    def refresh_metrics(self, limit: int = 20):
        statuses = self.recent(limit=limit)
        for s in statuses:
            upsert_metric(
                status_id=str(s["id"]),
                favs=s.get("favourites_count", 0),
                boosts=s.get("reblogs_count", 0),
                replies=s.get("replies_count", 0),
            )
        return len(statuses)
