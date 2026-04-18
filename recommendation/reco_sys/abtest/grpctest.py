import os
import sys
import time

import grpc

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR))

from abtest import user_reco_pb2
from abtest import user_reco_pb2_grpc
from setting.default import DefaultConfig


def test():
    song_dict = {}
    request = user_reco_pb2.UserRequest()
    request.user_id = "1115629498121846784"
    request.style_id = "rock"
    request.song_num = 10
    request.time_stamp = int(time.time() * 1000)

    with grpc.insecure_channel(DefaultConfig.RPC_SERVER) as rpc_cli:
        try:
            stub = user_reco_pb2_grpc.UserRecommendStub(rpc_cli)
            resp = stub.user_recommend(request)
        except Exception as exc:
            print(exc)
            song_dict["param"] = []
        else:
            song_dict["exposure_param"] = resp.exposure
            reco_song_param = []
            reco_list = []

            for song in resp.recommends:
                reco_song_param.append(
                    {
                        "song_id": song.song_id,
                        "params": {
                            "click": song.click,
                            "collect": song.collect,
                            "share": song.share,
                            "play": song.play,
                        },
                    }
                )
                reco_list.append(song.song_id)

            song_dict["param"] = reco_song_param
            print(reco_list, song_dict)


if __name__ == "__main__":
    test()
