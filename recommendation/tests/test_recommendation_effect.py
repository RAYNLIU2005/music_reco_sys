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
        items = self.values.get(key, [])
        return items[start : None if end == -1 else end + 1]


class FakeRecallStore:
    def __init__(self, values=None):
        self.values = values or {}

    def read_user_recall(self, user_id, style):
        return list(self.values.get((str(user_id), str(style)), []))


def test_recommendations_change_with_user_profile():
    app = create_app(
        redis_client=FakeRedis({"ch:rock:hot": ["101", "102"]}),
        recall_store=FakeRecallStore(
            {
                ("7", "rock"): [6, 18, 9],
                ("8", "rock"): [301, 302, 303],
            }
        ),
    )
    client = TestClient(app)

    user7 = client.get("/recommendations/songs", params={"user_id": "7", "style": "rock", "size": 3})
    user8 = client.get("/recommendations/songs", params={"user_id": "8", "style": "rock", "size": 3})

    assert user7.status_code == 200
    assert user8.status_code == 200
    assert user7.json()["song_ids"] == [6, 18, 9]
    assert user8.json()["song_ids"] == [301, 302, 303]
    assert user7.json()["source"] == "hbase-online"
    assert user8.json()["source"] == "hbase-online"
    assert user7.json()["song_ids"] != user8.json()["song_ids"]


def test_recommendations_keep_rank_order_and_respect_size():
    app = create_app(
        redis_client=FakeRedis({"ch:rock:hot": ["101", "102"]}),
        recall_store=FakeRecallStore({("7", "rock"): [6, 18, 9]}),
    )
    client = TestClient(app)

    response = client.get("/recommendations/songs", params={"user_id": "7", "style": "rock", "size": 2})

    assert response.status_code == 200
    assert response.json() == {"user_id": "7", "song_ids": [6, 18], "source": "hbase-online"}


def test_recommendations_deduplicate_repeated_items():
    app = create_app(
        redis_client=FakeRedis({"ch:rock:hot": ["101", "102"]}),
        recall_store=FakeRecallStore({("7", "rock"): [6, 6, 18, 9, 18]}),
    )
    client = TestClient(app)

    response = client.get("/recommendations/songs", params={"user_id": "7", "style": "rock", "size": 10})

    assert response.status_code == 200
    assert response.json()["song_ids"] == [6, 18, 9]
    assert response.json()["source"] == "hbase-online"


def test_recommendations_fall_back_when_personalized_data_is_missing():
    app = create_app(
        redis_client=FakeRedis({"ch:rock:hot": ["101", "102", "103"]}),
        recall_store=FakeRecallStore({}),
    )
    client = TestClient(app)

    response = client.get("/recommendations/songs", params={"user_id": "7", "style": "rock", "size": 2})

    assert response.status_code == 200
    assert response.json() == {"user_id": "7", "song_ids": [101, 102], "source": "redis-hot"}
