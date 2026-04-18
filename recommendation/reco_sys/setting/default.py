import os
from collections import namedtuple


def _get_env(name, default):
    value = os.getenv(name)
    if value is None or value == "":
        return default
    return value


def _get_int_env(name, default):
    try:
        return int(_get_env(name, default))
    except (TypeError, ValueError):
        return default


MUSIC_STYLE_CONFIG = {
    1: "pop",
    2: "rock",
    3: "jazz",
    4: "folk",
    5: "electronic",
    6: "hip-hop",
    7: "classical",
    8: "r-b",
}


class DefaultConfig(object):
    """Runtime configuration for the music recommendation services."""

    PYTHON_RUNTIME = _get_env("PYTHON_RUNTIME", "3.12")
    ONLINE_RUNTIME = _get_env("ONLINE_RUNTIME", "streaming")

    SPARK_ONLINE_CONFIG = (
        ("spark.app.name", _get_env("SPARK_ONLINE_APP_NAME", "musicOnlineUpdate")),
        ("spark.master", _get_env("SPARK_ONLINE_MASTER", "local[2]")),
        ("spark.streaming.stopGracefullyOnShutdown", "true"),
        ("spark.ui.enabled", _get_env("SPARK_UI_ENABLED", "false")),
        ("spark.sql.session.timeZone", _get_env("SPARK_SQL_TIMEZONE", "Asia/Shanghai")),
        ("spark.sql.shuffle.partitions", _get_env("SPARK_SQL_SHUFFLE_PARTITIONS", "2")),
    )
    SPARK_TRIGGER_INTERVAL = _get_env("SPARK_TRIGGER_INTERVAL", "60 seconds")
    SPARK_CHECKPOINT_DIR = _get_env("SPARK_CHECKPOINT_DIR", "/app/checkpoints")
    ONLINE_SIMILAR_TOP_K = _get_int_env("ONLINE_SIMILAR_TOP_K", 10)

    KAFKA_SERVER = _get_env("KAFKA_SERVER", "kafka:9092")
    ONLINE_HOT_TOPIC = _get_env("ONLINE_HOT_TOPIC", "click-trace")
    ONLINE_NEW_TOPIC = _get_env("ONLINE_NEW_TOPIC", "new-song")

    REDIS_HOST = _get_env("REDIS_HOST", "redis")
    REDIS_PORT = _get_int_env("REDIS_PORT", 6379)
    REDIS_PWD = _get_env("REDIS_PASSWORD", "")
    REDIS_RECO_DB = _get_int_env("REDIS_RECO_DB", 10)
    REDIS_CACHE_DB = _get_int_env("REDIS_CACHE_DB", 8)

    HBASE_HOST = _get_env("HBASE_HOST", "hbase")
    HBASE_THRIFT_PORT = _get_int_env("HBASE_THRIFT_PORT", 9090)

    RPC_SERVER = _get_env("RPC_SERVER", "0.0.0.0:9999")

    SPARK_GRPC_CONFIG = (
        ("spark.app.name", _get_env("SPARK_GRPC_APP_NAME", "musicGrpcSort")),
        ("spark.master", _get_env("SPARK_GRPC_MASTER", "local[2]")),
        ("spark.ui.enabled", _get_env("SPARK_UI_ENABLED", "false")),
    )


param = namedtuple(
    "RecommendAlgorithm",
    ["COMBINE", "RECALL", "SORT", "CHANNEL", "BYPASS"],
)

RAParam = param(
    COMBINE={
        "Algo-1": (1, [100, 101, 102, 103, 104], [200]),
        "Algo-2": (2, [100, 101, 102, 103, 104], [201]),
    },
    RECALL={
        100: ("cb_recall", "als"),
        101: ("cb_recall", "content"),
        102: ("cb_recall", "online"),
        103: "new_song",
        104: "popular_song",
        105: ("song_similar", "similar"),
    },
    SORT={
        200: "LR",
        201: "FTRL",
    },
    CHANNEL=len(MUSIC_STYLE_CONFIG),
    BYPASS=[
        {
            "Bucket": ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "a", "b", "c", "d"],
            "Strategy": "Algo-1",
        },
        {
            "BeginBucket": ["e", "f"],
            "Strategy": "Algo-2",
        },
    ],
)
