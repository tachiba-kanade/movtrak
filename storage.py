import json
from datetime import datetime, timezone
from pathlib import Path


TRACKER_FILE = Path("tracker.json")
ALLOWED_STATUSES = {"suggested", "watching", "watched"}


def _ensure_tracker_file() -> None:
    if not TRACKER_FILE.exists():
        TRACKER_FILE.write_text("[]", encoding="utf-8")


def _normalize_status(status: str) -> str:
    if status in ALLOWED_STATUSES:
        return status
    return "suggested"


def _item_key(item: dict) -> tuple:
    return (item.get("trakt_id"), item.get("type"))


def load_items() -> list[dict]:
    _ensure_tracker_file()

    try:
        raw = TRACKER_FILE.read_text(encoding="utf-8").strip()
        if not raw:
            TRACKER_FILE.write_text("[]", encoding="utf-8")
            return []

        items = json.loads(raw)
        if isinstance(items, list):
            return items
    except (json.JSONDecodeError, OSError):
        pass

    TRACKER_FILE.write_text("[]", encoding="utf-8")
    return []


def save_items(items: list[dict]) -> list[dict]:
    _ensure_tracker_file()
    TRACKER_FILE.write_text(json.dumps(items, indent=2), encoding="utf-8")
    return items


def item_exists(items: list[dict], trakt_id, media_type: str) -> bool:
    return any(
        item.get("trakt_id") == trakt_id and item.get("type") == media_type
        for item in items
    )


def add_item(items: list[dict], new_item: dict, status: str = "suggested") -> list[dict]:
    normalized_status = _normalize_status(status)
    trakt_id = new_item.get("trakt_id")
    media_type = new_item.get("type")

    if item_exists(items, trakt_id, media_type):
        return save_items(items)

    item_to_store = {
        "trakt_id": trakt_id,
        "slug": new_item.get("slug"),
        "title": new_item.get("title", "Unknown Title"),
        "type": media_type,
        "year": new_item.get("year", "N/A"),
        "overview": new_item.get("overview", ""),
        "rating": new_item.get("rating"),
        "status": normalized_status,
        "poster_url": new_item.get("poster_url"),
        "added_at": new_item.get("added_at")
        or datetime.now(timezone.utc).isoformat(),
    }

    items.append(item_to_store)
    return save_items(items)


def update_status(items: list[dict], trakt_id, media_type: str, status: str) -> list[dict]:
    normalized_status = _normalize_status(status)

    for item in items:
        if item.get("trakt_id") == trakt_id and item.get("type") == media_type:
            item["status"] = normalized_status
            break

    return save_items(items)


def delete_item(items: list[dict], trakt_id, media_type: str) -> list[dict]:
    filtered_items = [
        item
        for item in items
        if not (
            item.get("trakt_id") == trakt_id and item.get("type") == media_type
        )
    ]
    return save_items(filtered_items)


def get_items_by_status(items: list[dict], status: str) -> list[dict]:
    normalized_status = _normalize_status(status)
    filtered = [item for item in items if item.get("status") == normalized_status]
    return sorted(filtered, key=lambda item: item.get("added_at", ""), reverse=True)


def get_stats(items: list[dict]) -> dict:
    return {
        "total": len(items),
        "suggested": len(get_items_by_status(items, "suggested")),
        "watching": len(get_items_by_status(items, "watching")),
        "watched": len(get_items_by_status(items, "watched")),
        "movies": len([item for item in items if item.get("type") == "movie"]),
        "shows": len([item for item in items if item.get("type") == "show"]),
    }
