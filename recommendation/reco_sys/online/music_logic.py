import ast
import json
from dataclasses import dataclass
from typing import Iterable, Mapping


POSITIVE_SONG_ACTIONS = frozenset({"click", "collect", "like", "share"})


@dataclass(frozen=True)
class SongActionEvent:
    action: str
    user_id: str
    song_id: str
    style: str


def _normalize_text(value):
    if value is None:
        return None
    text = str(value).strip()
    return text or None


def _to_text(value):
    if isinstance(value, bytes):
        return value.decode("utf-8")
    return str(value)


def is_positive_song_action(action):
    normalized_action = _normalize_text(action)
    return normalized_action in POSITIVE_SONG_ACTIONS


def parse_song_action_message(raw_message):
    try:
        payload = json.loads(raw_message)
    except (TypeError, ValueError):
        return None

    if not isinstance(payload, dict):
        return None

    params = payload.get("param")
    if not isinstance(params, dict):
        return None

    style = _normalize_text(payload.get("style"))
    action = _normalize_text(params.get("action"))
    user_id = _normalize_text(params.get("userId"))
    song_id = _normalize_text(params.get("songId"))

    if not all([style, action, user_id, song_id]):
        return None

    return SongActionEvent(action=action, user_id=user_id, song_id=song_id, style=style)


def build_hot_song_updates(raw_messages: Iterable[str]):
    updates = []
    for raw_message in raw_messages:
        event = parse_song_action_message(raw_message)
        if event and is_positive_song_action(event.action):
            updates.append((event.style, event.song_id))
    return updates


def build_new_song_update(raw_message):
    if raw_message is None:
        return None

    parts = [part.strip() for part in str(raw_message).split(",", 1)]
    if len(parts) != 2 or not parts[0] or not parts[1]:
        return None

    return parts[0], parts[1]


def top_similar_song_ids(similar_cells: Mapping[bytes, bytes], top_k: int):
    ranked = []
    for raw_key, raw_value in (similar_cells or {}).items():
        try:
            qualifier = _to_text(raw_key)
            _, song_id = qualifier.split(":", 1)
            score = float(_to_text(raw_value))
            ranked.append((int(song_id), score))
        except (TypeError, ValueError):
            continue

    ranked.sort(key=lambda item: item[1], reverse=True)
    return [song_id for song_id, _score in ranked[: max(top_k, 0)]]


def load_history_song_ids(history_cells):
    history_song_ids = []
    seen = set()

    for raw_cell in history_cells or []:
        try:
            parsed = ast.literal_eval(_to_text(raw_cell))
        except (SyntaxError, ValueError):
            continue

        if not isinstance(parsed, (list, tuple, set)):
            continue

        for raw_song_id in parsed:
            try:
                song_id = int(raw_song_id)
            except (TypeError, ValueError):
                continue

            if song_id in seen:
                continue

            seen.add(song_id)
            history_song_ids.append(song_id)

    return history_song_ids


def filter_recalled_song_ids(candidate_song_ids, history_song_ids):
    blocked_song_ids = set(history_song_ids or [])
    filtered_song_ids = []
    seen = set()

    for raw_song_id in candidate_song_ids or []:
        try:
            song_id = int(raw_song_id)
        except (TypeError, ValueError):
            continue

        if song_id in blocked_song_ids or song_id in seen:
            continue

        seen.add(song_id)
        filtered_song_ids.append(song_id)

    return filtered_song_ids


def make_history_row_key(user_id):
    return f"reco:his:{user_id}".encode("utf-8")


def make_history_style_column(style):
    return f"style:{style}".encode("utf-8")


def make_recall_row_key(user_id):
    return f"recall:user:{user_id}".encode("utf-8")


def make_online_recall_column(style):
    return f"online:{style}".encode("utf-8")


def encode_song_id_list(song_ids):
    return str(list(song_ids)).encode("utf-8")


def make_hot_song_key(style):
    return f"ch:{style}:hot"


def make_new_song_key(style):
    return f"ch:{style}:new"
