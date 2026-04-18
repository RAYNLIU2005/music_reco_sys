import sys
from pathlib import Path

from fastapi.testclient import TestClient


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RECO_ROOT = PROJECT_ROOT / "reco_sys"
if str(RECO_ROOT) not in sys.path:
    sys.path.insert(0, str(RECO_ROOT))

from api.recommendation_api import create_app


class FakeRedis:
    def __init__(self, values=None):
        self.values = values or {}

    def zrevrange(self, key, start, end):
        return self.values.get(key, [])[start : None if end == -1 else end + 1]


class FakeRecallStore:
    def __init__(self, values=None):
        self.values = values or {}

    def read_user_recall(self, user_id, style):
        return list(self.values.get((str(user_id), str(style)), []))


class FakeHBasePool:
    class FakeConnection:
        def __init__(self, values=None):
            self.values = values or {}

        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc, tb):
            return False

        def table(self, _name):
            return self

        def cells(self, _row_key, column):
            return list(self.values.get(column, []))

    def __init__(self, values=None):
        self.values = values or {}

    def connection(self):
        return FakeHBasePool.FakeConnection(self.values)


def test_recommend_api_merges_hot_keys_and_limits_size():
    app = create_app(
        redis_client=FakeRedis(
            {
                "ch:rock:hot": ["101", "102"],
                "ch:jazz:hot": ["102", "103"],
            }
        )
    )
    client = TestClient(app)

    response = client.get("/recommendations/songs", params={"user_id": "7", "size": 2})

    assert response.status_code == 200
    assert response.json() == {"user_id": "7", "song_ids": [101, 102], "source": "redis-hot"}


def test_recommend_api_returns_empty_when_no_hot_data():
    app = create_app(redis_client=FakeRedis({}))
    client = TestClient(app)

    response = client.get("/recommendations/songs", params={"user_id": "7", "size": 3})

    assert response.status_code == 200
    assert response.json() == {"user_id": "7", "song_ids": [], "source": "empty"}


def test_recommend_api_prefers_hbase_personalized_recall_over_hot_songs():
    app = create_app(
        redis_client=FakeRedis({"ch:rock:hot": ["101", "102"]}),
        recall_store=FakeRecallStore({("7", "rock"): [301, 302]}),
    )
    client = TestClient(app)

    response = client.get("/recommendations/songs", params={"user_id": "7", "style": "rock", "size": 2})

    assert response.status_code == 200
    assert response.json() == {"user_id": "7", "song_ids": [301, 302], "source": "hbase-online"}


def test_recommend_api_falls_back_to_hot_songs_when_hbase_recall_missing():
    app = create_app(
        redis_client=FakeRedis({"ch:rock:hot": ["101", "102"]}),
        recall_store=FakeRecallStore({}),
    )
    client = TestClient(app)

    response = client.get("/recommendations/songs", params={"user_id": "7", "style": "rock", "size": 2})

    assert response.status_code == 200
    assert response.json() == {"user_id": "7", "song_ids": [101, 102], "source": "redis-hot"}


def test_hbase_recall_store_accepts_legacy_style_id_columns():
    from api.recommendation_api import HBaseRecallStore

    store = HBaseRecallStore(
        FakeHBasePool(
            {
                b"online:2": [b"[401, 402]"],
            }
        )
    )

    assert store.read_user_recall("7", "rock") == [401, 402]
