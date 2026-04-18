import hashlib
import os
import sys
import time
from concurrent import futures

import grpc

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR))

from abtest import user_reco_pb2
from abtest import user_reco_pb2_grpc
from server.reco_cent import RecoCenter, add_song_track
from setting.default import DefaultConfig, RAParam


def feed_recommend(user_id, style_id, song_num, time_stamp):
    """Route a music recommendation request to the recommendation center."""

    class Temp(object):
        user_id = ""
        channel_id = ""
        style_id = ""
        article_num = 0
        time_stamp = 0
        algo = ""

    tp = Temp()
    tp.user_id = user_id
    tp.channel_id = style_id
    tp.style_id = style_id
    tp.article_num = song_num
    tp.time_stamp = time_stamp

    if tp.user_id == "":
        tp.algo = ""
        return add_song_track([], tp)

    bucket = hashlib.md5(tp.user_id.encode()).hexdigest()[:1]
    if bucket in RAParam.BYPASS[0]["Bucket"]:
        tp.algo = RAParam.BYPASS[0]["Strategy"]
    else:
        tp.algo = RAParam.BYPASS[1]["Strategy"]

    return RecoCenter().feed_recommend_logic(tp)


class UserRecommendServicer(user_reco_pb2_grpc.UserRecommendServicer):
    """gRPC music recommendation service."""

    def user_recommend(self, request, context):
        track = feed_recommend(
            request.user_id,
            request.style_id,
            request.song_num,
            request.time_stamp,
        )

        recommends = []
        for item in track["recommends"]:
            recommends.append(
                user_reco_pb2.Song(
                    song_id=item["song_id"],
                    click=item["param"]["click"],
                    collect=item["param"]["collect"],
                    share=item["param"]["share"],
                    play=item["param"]["read"],
                )
            )

        return user_reco_pb2.Track(
            exposure=track["param"],
            recommends=recommends,
            time_stamp=track["timestamp"],
        )


def serve():
    import setting.logging as lg

    lg.create_logger()
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    user_reco_pb2_grpc.add_UserRecommendServicer_to_server(UserRecommendServicer(), server)
    server.add_insecure_port(DefaultConfig.RPC_SERVER)
    server.start()

    one_day_in_seconds = 60 * 60 * 24
    try:
        while True:
            time.sleep(one_day_in_seconds)
    except KeyboardInterrupt:
        server.stop(0)


if __name__ == "__main__":
    serve()
