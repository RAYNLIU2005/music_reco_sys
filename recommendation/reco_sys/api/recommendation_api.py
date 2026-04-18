from fastapi import FastAPI
from pydantic import BaseModel

from setting.default import MUSIC_STYLE_CONFIG


class SongRecommendationResponse(BaseModel):
    user_id: str
    song_ids: list[int]
    source: str


def _load_hot_song_ids(redis_client, size: int) -> list[int]:
    merged = []
    seen = set()
    for style in ("rock", "pop", "jazz", "folk", "electronic", "hip-hop", "classical", "r-b"):
        key = f"ch:{style}:hot"
        for raw_song_id in redis_client.zrevrange(key, 0, -1):
            try:
                song_id = int(raw_song_id)
            except (TypeError, ValueError):
                continue
            if song_id in seen:
                continue
            seen.add(song_id)
            merged.append(song_id)
            if len(merged) >= size:
                return merged
    return merged


def _normalize_style(style):
    if style is None:
        return None
    text = str(style).strip()
    return text or None


def _parse_song_id_list(raw_value):
    if isinstance(raw_value, (list, tuple, set)):
        values = raw_value
    else:
        text = str(raw_value.decode("utf-8") if isinstance(raw_value, bytes) else raw_value).strip()
        if not text:
            return []

        try:
            values = __import__("json").loads(text)
        except Exception:
            try:
                values = __import__("ast").literal_eval(text)
            except Exception:
                return []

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


def _merge_song_id_lists(raw_values):
    merged = []
    seen = set()
    for raw_value in raw_values or []:
        for song_id in _parse_song_id_list(raw_value):
            if song_id in seen:
                continue
            seen.add(song_id)
            merged.append(song_id)
    return merged


def _deduplicate_song_ids(song_ids):
    merged = []
    seen = set()
    for item in song_ids or []:
        try:
            song_id = int(item)
        except (TypeError, ValueError):
            continue
        if song_id in seen:
            continue
        seen.add(song_id)
        merged.append(song_id)
    return merged


class HBaseRecallStore:
    def __init__(self, hbase_pool):
        self.hbase_pool = hbase_pool

    def read_user_recall(self, user_id, style):
        normalized_style = _normalize_style(style)
        if not normalized_style:
            return []

        row_key = f"recall:user:{user_id}".encode("utf-8")
        candidate_columns = [f"online:{normalized_style}".encode("utf-8")]

        for style_id, style_name in MUSIC_STYLE_CONFIG.items():
            if style_name == normalized_style:
                candidate_columns.append(f"online:{style_id}".encode("utf-8"))
                break

        with self.hbase_pool.connection() as connection:
            table = connection.table("cb_recall")
            for column in candidate_columns:
                values = table.cells(row_key, column)
                merged = _merge_song_id_lists(values)
                if merged:
                    return merged

        return []


class HBaseRecallStoreStub:
    def __init__(self, recall_map=None):
        self.recall_map = recall_map or {}

    def read_user_recall(self, user_id, style):
        return list(self.recall_map.get((str(user_id), str(style)), []))


def create_app(redis_client=None, recall_store=None) -> FastAPI:
    app = FastAPI(title="music-recommendation-api", version="1.0.0")
    redis_instance = redis_client
    recall_store_instance = recall_store

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.get("/recommendations/songs", response_model=SongRecommendationResponse)
    def recommend_songs(user_id: str, style: str | None = None, size: int = 10):
        nonlocal redis_instance, recall_store_instance
        size = max(0, min(size, 100))

        style_value = _normalize_style(style)
        personalized_song_ids = []
        if style_value:
            if recall_store_instance is None:
                try:
                    from online.runtime import create_hbase_pool

                    recall_store_instance = HBaseRecallStore(create_hbase_pool())
                except Exception:
                    recall_store_instance = HBaseRecallStoreStub()

            if recall_store_instance is not None:
                personalized_song_ids = _deduplicate_song_ids(
                    recall_store_instance.read_user_recall(user_id, style_value)
                )[:size]
        if personalized_song_ids:
            return SongRecommendationResponse(user_id=user_id, song_ids=personalized_song_ids, source="hbase-online")

        if redis_instance is None:
            from online.runtime import create_redis_client

            redis_instance = create_redis_client()
        song_ids = _load_hot_song_ids(redis_instance, size)
        source = "redis-hot" if song_ids else "empty"
        return SongRecommendationResponse(user_id=user_id, song_ids=song_ids, source=source)

    return app


app = create_app()
