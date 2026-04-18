"""Minimal protobuf-compatible message stubs for the music gRPC service."""

from dataclasses import dataclass, field


class _Descriptor:
    def __init__(self, fields_by_name):
        self.fields_by_name = fields_by_name


class _RepeatedFieldDescriptor:
    def __init__(self, message_type):
        self.message_type = message_type


@dataclass
class UserRequest:
    user_id: str = ""
    style_id: str = ""
    song_num: int = 0
    time_stamp: int = 0


UserRequest.DESCRIPTOR = _Descriptor(
    {
        "user_id": object(),
        "style_id": object(),
        "song_num": object(),
        "time_stamp": object(),
    }
)


@dataclass
class Song:
    song_id: int = 0
    click: str = ""
    collect: str = ""
    share: str = ""
    play: str = ""


Song.DESCRIPTOR = _Descriptor(
    {
        "song_id": object(),
        "click": object(),
        "collect": object(),
        "share": object(),
        "play": object(),
    }
)


@dataclass
class Track:
    exposure: str = ""
    recommends: list = field(default_factory=list)
    time_stamp: int = 0


Track.DESCRIPTOR = _Descriptor(
    {
        "exposure": object(),
        "recommends": _RepeatedFieldDescriptor(Song.DESCRIPTOR),
        "time_stamp": object(),
    }
)
