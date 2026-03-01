import click
from rich import print
from ai_mastodon.client import MastodonClient
from ai_mastodon.analytics import summary


@click.group()
def cli():
    pass


@cli.command()
@click.argument("text")
@click.option("--visibility", default="public", type=click.Choice(["public", "unlisted", "private"]))
def post(text: str, visibility: str):
    client = MastodonClient()
    status = client.post(text=text, visibility=visibility)
    print({"id": status["id"], "url": status.get("url")})


@cli.command()
@click.option("--limit", default=5, help="Number of recent toots")
def list(limit: int):  # type: ignore[override]
    client = MastodonClient()
    statuses = client.recent(limit=limit)
    for s in statuses:
        print(f"- {s['id']} | {s['created_at']} | favs={s.get('favourites_count',0)} boosts={s.get('reblogs_count',0)}")


@cli.command()
@click.option("--limit", default=20)
def refresh(limit: int):
    client = MastodonClient()
    n = client.refresh_metrics(limit=limit)
    print({"refreshed": n})


@cli.command()
@click.option("--days", default=7)
def analytics(days: int):
    print(summary(days=days))


if __name__ == "__main__":
    cli()
