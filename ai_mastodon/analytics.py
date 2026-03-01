from sqlalchemy import Integer, String, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime, timedelta
from ai_mastodon.db import Base, SessionLocal, engine


class TootMetric(Base):
    __tablename__ = "toot_metrics"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    status_id: Mapped[str] = mapped_column(String, index=True, unique=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=func.now())
    favourites_count: Mapped[int] = mapped_column(Integer, default=0)
    reblogs_count: Mapped[int] = mapped_column(Integer, default=0)
    replies_count: Mapped[int] = mapped_column(Integer, default=0)


Base.metadata.create_all(bind=engine)


def upsert_metric(status_id: str, favs: int, boosts: int, replies: int) -> None:
    with SessionLocal() as db:
        m = db.query(TootMetric).filter_by(status_id=status_id).one_or_none()
        if m is None:
            m = TootMetric(status_id=status_id)
            db.add(m)
        m.favourites_count = favs
        m.reblogs_count = boosts
        m.replies_count = replies
        db.commit()


def summary(days: int = 7):
    since = datetime.utcnow() - timedelta(days=days)
    with SessionLocal() as db:
        rows = (
            db.query(TootMetric)
            .filter(TootMetric.created_at >= since)
            .order_by(TootMetric.created_at.desc())
            .all()
        )
        total = len(rows)
        favs = sum(r.favourites_count for r in rows)
        boosts = sum(r.reblogs_count for r in rows)
        replies = sum(r.replies_count for r in rows)
        return {
            "since": since.isoformat(),
            "count": total,
            "favourites": favs,
            "boosts": boosts,
            "replies": replies,
        }
