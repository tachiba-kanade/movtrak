import os
from datetime import datetime, timezone
from pathlib import Path

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover - depends on local environment
    load_dotenv = None

try:
    from trakt import Trakt
except ImportError:  # pragma: no cover - depends on local environment
    Trakt = None


_CONFIGURED = False


def _load_environment() -> None:
    if load_dotenv is None:
        return

    candidates = [
        Path(".env"),
        Path(".env.local"),
    ]

    for candidate in candidates:
        if candidate.is_file():
            load_dotenv(candidate)


def _safe_get(data, key, default=None):
    if isinstance(data, dict):
        return data.get(key, default)
    return getattr(data, key, default)


def _safe_float(value):
    try:
        if value in (None, ""):
            return None
        return round(float(value), 1)
    except (TypeError, ValueError):
        return None


def _extract_media_type(item, media_type=None):
    if media_type:
        return media_type

    if isinstance(item, dict):
        if "movie" in item:
            return "movie"
        if "show" in item:
            return "show"
        if item.get("type") in {"movie", "show"}:
            return item.get("type")

    if hasattr(item, "movie"):
        return "movie"
    if hasattr(item, "show"):
        return "show"

    return "movie"


def _extract_media(item, media_type):
    if isinstance(item, dict):
        if media_type in item and item.get(media_type) is not None:
            return item.get(media_type)
        return item

    nested = getattr(item, media_type, None)
    if nested is not None:
        return nested

    return item


def _extract_ids(media):
    ids = _safe_get(media, "ids", {})
    if ids is None:
        return {}
    return ids


def configure_trakt() -> bool:
    global _CONFIGURED

    if _CONFIGURED:
        return True

    if Trakt is None:
        raise RuntimeError(
            "Missing dependency: install packages with `pip install streamlit trakt.py python-dotenv`."
        )

    _load_environment()

    client_id = os.getenv("TRAKT_CLIENT_ID")
    client_secret = os.getenv("TRAKT_CLIENT_SECRET")

    if not client_id or not client_secret:
        raise RuntimeError(
            "Missing Trakt credentials. Add TRAKT_CLIENT_ID and TRAKT_CLIENT_SECRET to your environment file."
        )

    Trakt.configuration.defaults.client(
        id=client_id,
        secret=client_secret,
    )
    _CONFIGURED = True
    return True


def normalize_trakt_item(item, media_type=None) -> dict:
    resolved_type = _extract_media_type(item, media_type)
    media = _extract_media(item, resolved_type)
    ids = _extract_ids(media)

    trakt_id = _safe_get(ids, "trakt", _safe_get(media, "trakt_id"))
    slug = _safe_get(ids, "slug", _safe_get(media, "slug"))
    title = _safe_get(media, "title", _safe_get(item, "title", "Unknown Title"))
    year = _safe_get(media, "year", _safe_get(item, "year", "N/A"))
    overview = _safe_get(media, "overview", _safe_get(item, "overview", "")) or ""
    rating = _safe_float(_safe_get(media, "rating", _safe_get(item, "rating")))
    poster_url = _safe_get(media, "poster_url", _safe_get(item, "poster_url"))
    status = _safe_get(item, "status", "suggested")
    added_at = _safe_get(item, "added_at") or datetime.now(timezone.utc).isoformat()

    if title in (None, ""):
        title = "Unknown Title"
    if year in (None, ""):
        year = "N/A"
    if trakt_id in (None, ""):
        trakt_id = f"{resolved_type}:{slug or title}:{year}"

    return {
        "trakt_id": trakt_id,
        "slug": slug,
        "title": title,
        "type": resolved_type,
        "year": year,
        "overview": overview,
        "rating": rating,
        "status": status or "suggested",
        "poster_url": poster_url,
        "added_at": added_at,
    }


def _normalize_collection(results, media_type=None) -> list[dict]:
    normalized_items = []

    for item in results or []:
        normalized = normalize_trakt_item(item, media_type=media_type)
        if normalized.get("trakt_id") is None and normalized.get("title") == "Unknown Title":
            continue
        normalized_items.append(normalized)

    return normalized_items


def search_media(query: str, limit: int = 20) -> list[dict]:
    configure_trakt()
    results = Trakt["search"].query(
        query,
        media=["movie", "show"],
        extended="full",
        page=1,
        per_page=limit,
    )
    return _normalize_collection(results)


def get_trending_movies(limit: int = 10) -> list[dict]:
    configure_trakt()
    results = Trakt["movies"].trending(
        extended="full",
        page=1,
        per_page=limit,
    )
    return _normalize_collection(results, media_type="movie")


def get_trending_shows(limit: int = 10) -> list[dict]:
    configure_trakt()
    results = Trakt["shows"].trending(
        extended="full",
        page=1,
        per_page=limit,
    )
    return _normalize_collection(results, media_type="show")


def get_popular_movies(limit: int = 10) -> list[dict]:
    configure_trakt()
    results = Trakt["movies"].popular(
        extended="full",
        page=1,
        per_page=limit,
    )
    return _normalize_collection(results, media_type="movie")


def get_popular_shows(limit: int = 10) -> list[dict]:
    configure_trakt()
    results = Trakt["shows"].popular(
        extended="full",
        page=1,
        per_page=limit,
    )
    return _normalize_collection(results, media_type="show")
