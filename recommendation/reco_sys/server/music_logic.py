import ast
import json


def decode_text(value):
    if isinstance(value, bytes):
        return value.decode("utf-8")
    if value is None:
        return ""
    return str(value)


def parse_song_id_list(raw_value):
    if isinstance(raw_value, (list, tuple, set)):
        values = raw_value
    else:
        text = decode_text(raw_value).strip()
        if not text:
            return []

        values = None
        try:
            parsed = json.loads(text)
            if isinstance(parsed, list):
                values = parsed
        except (TypeError, ValueError, json.JSONDecodeError):
            values = None

        if values is None:
            try:
                parsed = ast.literal_eval(text)
            except (SyntaxError, ValueError):
                return []

            if isinstance(parsed, (list, tuple, set)):
                values = parsed
            else:
                values = [parsed]

    result = []
    seen = set()
    for item in values:
        try:
            song_id = int(item)
        except (TypeError, ValueError):
            continue

        if song_id in seen:
            continue
        seen.add(song_id)
        result.append(song_id)
    return result


def merge_song_id_lists(raw_values):
    result = []
    seen = set()
    for raw_value in raw_values:
        for song_id in parse_song_id_list(raw_value):
            if song_id in seen:
                continue
            seen.add(song_id)
            result.append(song_id)
    return result


def parse_similar_song_ids(row_data, top_k):
    scored_song_ids = []
    for qualifier, raw_score in (row_data or {}).items():
        qualifier_text = decode_text(qualifier)
        if not qualifier_text.startswith("similar:"):
            continue

        try:
            song_id = int(qualifier_text.split(":", 1)[1])
            score = float(decode_text(raw_score))
        except (IndexError, TypeError, ValueError):
            continue

        scored_song_ids.append((song_id, score))

    scored_song_ids.sort(key=lambda item: item[1], reverse=True)
    return [song_id for song_id, _ in scored_song_ids[:top_k]]


def build_cache_mapping(song_ids):
    song_ids = parse_song_id_list(song_ids)
    size = len(song_ids)
    return {str(song_id): size - index for index, song_id in enumerate(song_ids)}


def _build_action_param(action, user_id, song_id, algo):
    return json.dumps(
        {
            "action": action,
            "userId": user_id,
            "songId": str(song_id),
            # Keep legacy consumers compatible while we migrate the protocol.
            "articleId": str(song_id),
            "algorithmCombine": algo,
        }
    )


def build_song_track(song_ids, temp):
    song_ids = parse_song_id_list(song_ids)
    exposure_ids = json.dumps(song_ids)
    track = {
        "param": json.dumps(
            {
                "action": "exposure",
                "userId": temp.user_id,
                "songId": exposure_ids,
                # Keep legacy consumers compatible while we migrate the protocol.
                "articleId": exposure_ids,
                "algorithmCombine": temp.algo,
            }
        ),
        "recommends": [],
        "timestamp": temp.time_stamp,
    }

    for song_id in song_ids:
        track["recommends"].append(
            {
                "song_id": song_id,
                "article_id": song_id,
                "param": {
                    "click": _build_action_param("click", temp.user_id, song_id, temp.algo),
                    "collect": _build_action_param("collect", temp.user_id, song_id, temp.algo),
                    "share": _build_action_param("share", temp.user_id, song_id, temp.algo),
                    "read": _build_action_param("read", temp.user_id, song_id, temp.algo),
                },
            }
        )

    return track


def normalize_style_identifier(style_value):
    text = decode_text(style_value).strip()
    return text
