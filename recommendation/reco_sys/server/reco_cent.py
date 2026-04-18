import logging
import os
import sys
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR))

from setting.default import RAParam
from server import pool
from server import recall_server
from server.music_logic import build_song_track, merge_song_id_lists, normalize_style_identifier, parse_song_id_list
from server.redis_hbase_cache import get_cache_from_redis_hbase
from server.sort_service import lr_sort_service, lrftrl_sort_service
from server.utils import HBaseUtils

sort_dict = {
    "LR": lr_sort_service,
    "FTRL": lrftrl_sort_service,
}

logger = logging.getLogger("recommend")


def add_song_track(res, temp):
    return build_song_track(res, temp)


add_track = add_song_track


class RecoCenter(object):
    """Recommendation center for music feed results."""

    def __init__(self):
        self.hbu = HBaseUtils(pool)
        self.recall_service = recall_server.ReadRecall()

    def feed_recommend_logic(self, temp):
        style_key = normalize_style_identifier(getattr(temp, "style_id", temp.channel_id))
        try:
            last_stamp = self.hbu.get_table_row(
                "history_recommend",
                "reco:his:{}".format(temp.user_id).encode(),
                "channel:{}".format(style_key).encode(),
                include_timestamp=True,
            )[1]
            logger.info(
                "%s INFO get user_id:%s channel:%s history last_stamp",
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                temp.user_id,
                style_key,
            )
        except Exception as exc:
            logger.warning(
                "%s WARN read history recommend exception:%s",
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                exc,
            )
            last_stamp = 0

        if last_stamp < temp.time_stamp:
            res = get_cache_from_redis_hbase(temp, self.hbu)
            if not res:
                logger.info(
                    "%s INFO redis is null get user_id:%s channel:%s recall/sort data",
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    temp.user_id,
                    style_key,
                )
                res = self.user_reco_list(temp)

            temp.time_stamp = int(last_stamp)
            return add_song_track(res, temp)

        logger.info(
            "%s INFO read user_id:%s channel:%s history recommend data",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            temp.user_id,
            temp.channel_id,
        )
        try:
            row = self.hbu.get_table_cells(
                "history_recommend",
                "reco:his:{}".format(temp.user_id).encode(),
                "channel:{}".format(style_key).encode(),
                timestamp=temp.time_stamp + 1,
                include_timestamp=True,
            )
        except Exception as exc:
            logger.warning(
                "%s WARN read history recommend exception:%s",
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                exc,
            )
            row = []

        if not row:
            temp.time_stamp = 0
            res = []
        elif len(row) == 1 and row[0][1] == temp.time_stamp:
            res = parse_song_id_list(row[0][0])
            temp.time_stamp = 0
        else:
            res = parse_song_id_list(row[0][0])
            temp.time_stamp = int(row[1][1]) if len(row) >= 2 else 0

        track = add_song_track(res, temp)
        track["param"] = ""
        return track

    def user_reco_list(self, temp):
        reco_set = []
        for recall_num in RAParam.COMBINE[temp.algo][1]:
            if recall_num == 103:
                recalled_song_ids = self.recall_service.read_redis_new_song(getattr(temp, "style_id", temp.channel_id))
            elif recall_num == 104:
                recalled_song_ids = self.recall_service.read_redis_hot_song(getattr(temp, "style_id", temp.channel_id))
            else:
                recalled_song_ids = self.recall_service.read_hbase_recall_data(
                    RAParam.RECALL[recall_num][0],
                    "recall:user:{}".format(temp.user_id).encode(),
                    "{}:{}".format(RAParam.RECALL[recall_num][1], getattr(temp, "style_id", temp.channel_id)).encode(),
                )

            reco_set = merge_song_id_lists([reco_set, recalled_song_ids])

        history_list = []
        for style_id in (getattr(temp, "style_id", temp.channel_id), 0):
            try:
                data = self.hbu.get_table_cells(
                    "history_recommend",
                    "reco:his:{}".format(temp.user_id).encode(),
                    "channel:{}".format(style_id).encode(),
                )
                history_list = merge_song_id_lists([history_list, *data])
                logger.info(
                    "%s INFO filter user_id:%s channel:%s history data",
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    temp.user_id,
                    style_id,
                )
            except Exception as exc:
                logger.warning(
                    "%s WARN filter history song exception:%s",
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    exc,
                )

        history_set = set(history_list)
        reco_set = [song_id for song_id in reco_set if song_id not in history_set]

        if reco_set:
            sort_num = RAParam.COMBINE[temp.algo][2][0]
            reco_set = sort_dict[RAParam.SORT[sort_num]](reco_set, temp, self.hbu)

        if not reco_set:
            return reco_set

        if len(reco_set) <= temp.article_num:
            res = reco_set
        else:
            res = reco_set[: temp.article_num]
            logger.info(
                "%s INFO put user_id:%s channel:%s wait data",
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                temp.user_id,
                temp.channel_id,
            )
            self.hbu.get_table_put(
                "wait_recommend",
                "reco:{}".format(temp.user_id).encode(),
                "channel:{}".format(getattr(temp, "style_id", temp.channel_id)).encode(),
                str(reco_set[temp.article_num :]).encode(),
                timestamp=temp.time_stamp,
            )

        self.hbu.get_table_put(
            "history_recommend",
            "reco:his:{}".format(temp.user_id).encode(),
            "channel:{}".format(getattr(temp, "style_id", temp.channel_id)).encode(),
            str(res).encode(),
            timestamp=temp.time_stamp,
        )
        logger.info(
            "%s INFO store recall/sorted user_id:%s channel:%s history_recommend data",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            temp.user_id,
            temp.channel_id,
        )
        return res
