import json
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RECO_ROOT = PROJECT_ROOT / "reco_sys"
if str(RECO_ROOT) not in sys.path:
    sys.path.insert(0, str(RECO_ROOT))

from online.music_service import OnlineRecallService
from online.music_logic import (
    build_hot_song_updates,
    build_new_song_update,
    filter_recalled_song_ids,
    load_history_song_ids,
    make_history_style_column,
    make_online_recall_column,
    parse_song_action_message,
    top_similar_song_ids,
)


class FakeRedis:
    def __init__(self):
        self.zincrby_calls = []
        self.zadd_calls = []

    def zincrby(self, key, amount, value):
        self.zincrby_calls.append((key, amount, value))

    def zadd(self, key, mapping):
        self.zadd_calls.append((key, mapping))


class FakeTable:
    def __init__(self, row_data=None, cells_data=None):
        self.row_data = row_data or {}
        self.cells_data = cells_data or []
        self.put_calls = []

    def row(self, _row_key, columns=None):
        return self.row_data

    def cells(self, _row_key, _column):
        return self.cells_data

    def put(self, row_key, data):
        self.put_calls.append((row_key, data))


class FakeConnection:
    def __init__(self, tables):
        self.tables = tables

    def table(self, name):
        return self.tables[name]

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False

    def close(self):
        return None


class FakePool:
    def __init__(self, tables):
        self.tables = tables

    def connection(self):
        return FakeConnection(self.tables)


def test_parse_song_action_message_requires_music_fields():
    raw_message = json.dumps(
        {
            "style": "rock",
            "param": {
                "action": "click",
                "userId": "7",
                "songId": "42",
            },
        }
    )

    event = parse_song_action_message(raw_message)

    assert event.style == "rock"
    assert event.user_id == "7"
    assert event.song_id == "42"
    assert event.action == "click"
    assert (
        parse_song_action_message(
            json.dumps(
                {
                    "style": "rock",
                    "param": {
                        "action": "click",
                        "userId": "7",
                        "articleId": "42",
                    },
                }
            )
        )
        is None
    )


def test_build_hot_song_updates_keeps_only_positive_music_actions():
    raw_messages = [
        json.dumps(
            {
                "style": "rock",
                "param": {"action": "click", "userId": "1", "songId": "101"},
            }
        ),
        json.dumps(
            {
                "style": "rock",
                "param": {"action": "exposure", "userId": "1", "songId": "101"},
            }
        ),
        json.dumps(
            {
                "style": "jazz",
                "param": {"action": "share", "userId": "2", "songId": "202"},
            }
        ),
    ]

    updates = build_hot_song_updates(raw_messages)

    assert updates == [("rock", "101"), ("jazz", "202")]


def test_build_new_song_update_parses_style_and_song_id():
    assert build_new_song_update("folk,88") == ("folk", "88")
    assert build_new_song_update("bad-message") is None


def test_top_similar_song_ids_sorts_by_score_and_limits():
    similar_cells = {
        b"similar:11": b"0.95",
        b"similar:12": b"0.72",
        b"similar:10": b"0.31",
    }

    assert top_similar_song_ids(similar_cells, top_k=2) == [11, 12]


def test_history_loading_and_filtering_preserves_order():
    history_cells = [b"[12, 15]", "[15, 20]"]

    history = load_history_song_ids(history_cells)
    filtered = filter_recalled_song_ids([11, 12, 20, 30], history)

    assert history == [12, 15, 20]
    assert filtered == [11, 30]


def test_style_columns_use_music_style_strings():
    assert make_history_style_column("neo-soul") == b"style:neo-soul"
    assert make_online_recall_column("neo-soul") == b"online:neo-soul"


def test_online_recall_service_writes_hot_new_and_similar_song_updates():
    redis_client = FakeRedis()
    similar_table = FakeTable(
        row_data={
            b"similar:11": b"0.95",
            b"similar:12": b"0.72",
            b"similar:10": b"0.31",
        }
    )
    history_table = FakeTable(cells_data=[b"[12]"])
    recall_table = FakeTable()
    pool = FakePool(
        {
            "song_similar": similar_table,
            "history_recall": history_table,
            "cb_recall": recall_table,
        }
    )
    service = OnlineRecallService(
        redis_client=redis_client,
        hbase_pool=pool,
        top_k=3,
        now_provider=lambda: 123.0,
    )

    service.process_hot_song_messages(
        [
            json.dumps(
                {
                    "style": "rock",
                    "param": {"action": "click", "userId": "7", "songId": "42"},
                }
            )
        ]
    )
    service.process_new_song_messages(["rock,99"])
    service.process_similar_song_messages(
        [
            json.dumps(
                {
                    "style": "rock",
                    "param": {"action": "click", "userId": "7", "songId": "42"},
                }
            )
        ]
    )

    assert redis_client.zincrby_calls == [("ch:rock:hot", 1, "42")]
    assert redis_client.zadd_calls == [("ch:rock:new", {"99": 123.0})]
    assert recall_table.put_calls == [
        (b"recall:user:7", {b"online:rock": b"[11, 10]"})
    ]
