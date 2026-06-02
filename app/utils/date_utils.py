from datetime import UTC, datetime, timedelta


def utcnow() -> datetime:
    return datetime.now(UTC)


def days_from_now(days: int) -> datetime:
    return utcnow() + timedelta(days=days)


def is_expired(expiration_date: datetime | None) -> bool:
    return expiration_date is not None and expiration_date < utcnow()
