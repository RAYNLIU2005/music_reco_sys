import importlib
import sys
import types
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RECO_ROOT = PROJECT_ROOT / "reco_sys"
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
if str(RECO_ROOT) not in sys.path:
    sys.path.insert(0, str(RECO_ROOT))

if "happybase" not in sys.modules:
    fake_happybase = types.ModuleType("happybase")

    class FakeConnectionPool:
        def __init__(self, *args, **kwargs):
            self.args = args
            self.kwargs = kwargs

    fake_happybase.ConnectionPool = FakeConnectionPool
    fake_happybase.Connection = FakeConnectionPool
    sys.modules["happybase"] = fake_happybase

if "redis" not in sys.modules:
    fake_redis = types.ModuleType("redis")

    class FakeStrictRedis:
        def __init__(self, *args, **kwargs):
            self.args = args
            self.kwargs = kwargs

    fake_redis.StrictRedis = FakeStrictRedis
    sys.modules["redis"] = fake_redis

if "grpc" not in sys.modules:
    fake_grpc = types.ModuleType("grpc")
    fake_grpc.unary_unary_rpc_method_handler = lambda *args, **kwargs: ("handler", args, kwargs)
    fake_grpc.method_handlers_generic_handler = lambda *args, **kwargs: ("generic", args, kwargs)
    fake_grpc.server = lambda *args, **kwargs: None

    class StatusCode:
        UNIMPLEMENTED = "UNIMPLEMENTED"

    fake_grpc.StatusCode = StatusCode
    sys.modules["grpc"] = fake_grpc

from setting.default import DefaultConfig, MUSIC_STYLE_CONFIG, RAParam


def test_music_styles_and_recall_config_use_style_based_music_domain():
    assert MUSIC_STYLE_CONFIG
    assert "rock" in MUSIC_STYLE_CONFIG.values()
    assert RAParam.RECALL[103] == "new_song"
    assert RAParam.RECALL[104] == "popular_song"
    assert RAParam.CHANNEL == len(MUSIC_STYLE_CONFIG)


def test_default_runtime_targets_music_topics_and_modern_components():
    assert DefaultConfig.ONLINE_HOT_TOPIC == "click-trace"
    assert DefaultConfig.ONLINE_NEW_TOPIC == "new-song"
    assert DefaultConfig.ONLINE_RUNTIME == "streaming"
    assert DefaultConfig.PYTHON_RUNTIME.startswith("3.12")


def test_proto_exposes_music_messages():
    import abtest.user_reco_pb2 as pb2

    request_message = getattr(pb2, "UserRequest", None)
    song_message = getattr(pb2, "Song", None)

    assert request_message is not None
    assert song_message is not None

    user_fields = request_message.DESCRIPTOR.fields_by_name
    song_fields = song_message.DESCRIPTOR.fields_by_name
    track_fields = pb2.Track.DESCRIPTOR.fields_by_name

    assert "style_id" in user_fields
    assert "song_num" in user_fields
    assert "song_id" in song_fields
    assert "song_id" in track_fields["recommends"].message_type.fields_by_name


def test_scheduler_imports_music_jobs_without_article_dependencies():
    scheduler_update = importlib.import_module("scheduler.update")

    assert hasattr(scheduler_update, "update_song_profile")
    assert hasattr(scheduler_update, "update_user_profile")
    assert hasattr(scheduler_update, "update_recall")
    assert hasattr(scheduler_update, "update_ctr_feature")
