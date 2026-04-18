import json
import sys
import types
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RECO_ROOT = PROJECT_ROOT / "reco_sys"
if str(RECO_ROOT) not in sys.path:
    sys.path.insert(0, str(RECO_ROOT))

if "happybase" not in sys.modules:
    fake_happybase = types.ModuleType("happybase")

    class FakeConnectionPool:
        def __init__(self, *args, **kwargs):
            self.args = args
            self.kwargs = kwargs

    fake_happybase.ConnectionPool = FakeConnectionPool
    sys.modules["happybase"] = fake_happybase

if "redis" not in sys.modules:
    fake_redis = types.ModuleType("redis")

    class FakeStrictRedis:
        def __init__(self, *args, **kwargs):
            self.args = args
            self.kwargs = kwargs

    fake_redis.StrictRedis = FakeStrictRedis
    sys.modules["redis"] = fake_redis

import server.redis_hbase_cache as redis_hbase_cache
import server.reco_cent as reco_cent_module
from server.music_logic import build_song_track, merge_song_id_lists, parse_similar_song_ids
from server.recall_server import ReadRecall
from server.reco_cent import RecoCenter


class Temp:
    def __init__(self, user_id="7", channel_id=18, article_num=2, time_stamp=555, algo="Algo-1"):
        self.user_id = user_id
        self.channel_id = channel_id
        self.article_num = article_num
        self.time_stamp = time_stamp
        self.algo = algo


class FakeRedis:
    def __init__(self, read_map=None):
        self.read_map = read_map or {}

    def zrevrange(self, key, start, end):
        return list(self.read_map.get(key, []))


class FakeCache:
    def __init__(self):
        self.data = {}
        self.zadd_calls = []
        self.zrem_calls = []
        self.delete_calls = []

    def zrevrange(self, key, start, end):
        values = self.data.get(key, [])
        if end == -1:
            return values[start:]
        return values[start : end + 1]

    def zrem(self, key, *values):
        self.zrem_calls.append((key, values))
        existing = self.data.get(key, [])
        self.data[key] = [value for value in existing if value not in values]

    def delete(self, key):
        self.delete_calls.append(key)
        self.data.pop(key, None)

    def zadd(self, key, mapping):
        self.zadd_calls.append((key, mapping))
        ordered = [member for member, _ in sorted(mapping.items(), key=lambda item: item[1], reverse=True)]
        self.data[key] = ordered


class FakeHBase:
    def __init__(self, row_map=None, cells_map=None):
        self.row_map = row_map or {}
        self.cells_map = cells_map or {}
        self.put_calls = []

    def get_table_row(self, table_name, key_format, column_format=None, include_timestamp=False):
        key = (table_name, key_format, column_format, include_timestamp)
        if key not in self.row_map:
            raise KeyError(key)
        return self.row_map[key]

    def get_table_cells(self, table_name, key_format, column_format=None, timestamp=None, include_timestamp=False):
        key = (table_name, key_format, column_format, timestamp, include_timestamp)
        return list(self.cells_map.get(key, []))

    def get_table_put(self, table_name, key_format, column_format, data, timestamp=None):
        self.put_calls.append((table_name, key_format, column_format, data, timestamp))


class FakeRecallService:
    def read_hbase_recall_data(self, _table_name, _key_format, column_format):
        column = column_format.decode("utf-8")
        data_map = {
            "als:18": [1, 2, 4],
            "content:18": [4, 5],
            "online:18": [6],
        }
        return data_map[column]

    def read_redis_new_song(self, _channel_id):
        return [3, 5]

    def read_redis_hot_song(self, _channel_id):
        return [5, 8]


def test_merge_song_id_lists_preserves_order_and_skips_invalid_values():
    raw_values = [b"[1, 2, 2]", "[3, 'bad', 1]", [4, 5], "not-a-list"]

    assert merge_song_id_lists(raw_values) == [1, 2, 3, 4, 5]


def test_parse_similar_song_ids_uses_numeric_score_order():
    row_data = {
        b"similar:11": b"10.0",
        b"similar:12": b"9.5",
        b"similar:13": b"2.0",
        b"noise": b"99.0",
    }

    assert parse_similar_song_ids(row_data, 2) == [11, 12]


def test_build_song_track_keeps_music_fields_and_legacy_compatibility():
    track = build_song_track([42, 43], Temp())

    exposure = json.loads(track["param"])
    click = json.loads(track["recommends"][0]["param"]["click"])

    assert exposure["songId"] == "[42, 43]"
    assert exposure["articleId"] == "[42, 43]"
    assert track["recommends"][0]["song_id"] == 42
    assert track["recommends"][0]["article_id"] == 42
    assert click["songId"] == "42"
    assert click["articleId"] == "42"


def test_read_recall_uses_safe_song_parsing_for_hbase_and_redis():
    recall = ReadRecall()
    recall.hbu = FakeHBase(
        row_map={
            ("song_similar", b"42", None, False): {
                b"similar:11": b"10.0",
                b"similar:12": b"9.5",
                b"similar:13": b"2.0",
            }
        },
        cells_map={
            ("cb_recall", b"recall:user:7", b"als:18", None, False): [b"[1, 2]", "[2, 3]"]
        },
    )
    recall.client = FakeRedis(
        {
            "ch:18:new": ["101", "102"],
            "ch:18:hot": ["201", "202", "203"],
        }
    )

    assert recall.read_hbase_recall_data("cb_recall", b"recall:user:7", b"als:18") == [1, 2, 3]
    assert recall.read_hbase_song_similar("song_similar", b"42", 2) == [11, 12]
    assert recall.read_redis_new_song(18) == [101, 102]
    assert recall.read_redis_hot_song(18) == [201, 202, 203]


def test_get_cache_from_redis_hbase_preserves_rank_order_when_backfilling_cache(monkeypatch):
    fake_cache = FakeCache()
    fake_hbase = FakeHBase(
        row_map={
            ("wait_recommend", b"reco:7", b"channel:18", False): b"[21, 22, 23]"
        }
    )
    monkeypatch.setattr(redis_hbase_cache, "cache_client", fake_cache)

    result = redis_hbase_cache.get_cache_from_redis_hbase(Temp(), fake_hbase)

    assert result == [21, 22]
    assert fake_cache.zadd_calls == [("reco:7:18:art", {"21": 3, "22": 2, "23": 1})]
    assert fake_cache.data["reco:7:18:art"] == ["23"]
    assert fake_hbase.put_calls[0][:4] == (
        "wait_recommend",
        b"reco:7",
        b"channel:18",
        b"[]",
    )
    assert fake_hbase.put_calls[1][:4] == (
        "history_recommend",
        b"reco:his:7",
        b"channel:18",
        b"[21, 22]",
    )


def test_user_reco_list_filters_history_and_stores_wait_queue(monkeypatch):
    fake_hbase = FakeHBase(
        cells_map={
            ("history_recommend", b"reco:his:7", b"channel:18", None, False): [b"[2, 9]"],
            ("history_recommend", b"reco:his:7", b"channel:0", None, False): [b"[8]"],
        }
    )
    center = RecoCenter()
    center.hbu = fake_hbase
    center.recall_service = FakeRecallService()
    monkeypatch.setitem(reco_cent_module.sort_dict, "LR", lambda reco_set, _temp, _hbu: reco_set)

    result = center.user_reco_list(Temp())

    assert result == [1, 4]
    assert fake_hbase.put_calls[0] == (
        "wait_recommend",
        b"reco:7",
        b"channel:18",
        b"[5, 6, 3]",
        555,
    )
    assert fake_hbase.put_calls[1] == (
        "history_recommend",
        b"reco:his:7",
        b"channel:18",
        b"[1, 4]",
        555,
    )
