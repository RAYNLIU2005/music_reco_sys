import logging
import os
import sys
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR))

from server import pool
from server import redis_client
from server.music_logic import merge_song_id_lists, parse_similar_song_ids
from server.utils import HBaseUtils

logger = logging.getLogger("recommend")


class ReadRecall(object):
    """Read recalled songs from HBase and Redis."""

    def __init__(self):
        self.client = redis_client
        self.hbu = HBaseUtils(pool)
        self.hot_num = 10

    def read_hbase_recall_data(self, table_name, key_format, column_format):
        recall_list = []
        try:
            data = self.hbu.get_table_cells(table_name, key_format, column_format)
            recall_list = merge_song_id_lists(data)
        except Exception as exc:
            logger.warning(
                "%s WARN read %s recall exception:%s",
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                table_name,
                exc,
            )
        return recall_list

    def read_redis_new_song(self, style_id):
        key = "ch:{}:new".format(style_id)
        try:
            res = self.client.zrevrange(key, 0, -1)
            logger.info(
                "%s INFO read style_id:%s new song:%s",
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                style_id,
                res,
            )
        except Exception as exc:
            res = []
            logger.info(
                "%s WARN read new song exception:%s",
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                exc,
            )

        return list(map(int, res))

    def read_redis_new_article(self, channel_id):
        return self.read_redis_new_song(channel_id)

    def read_redis_hot_song(self, style_id):
        logger.warning(
            "%s WARN read style %s redis hot song",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            style_id,
        )
        key = "ch:{}:hot".format(style_id)
        try:
            res = self.client.zrevrange(key, 0, -1)
        except Exception as exc:
            logger.warning(
                "%s WARN read hot song exception:%s",
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                exc,
            )
            res = []

        res = list(map(int, res))
        if len(res) > self.hot_num:
            res = res[: self.hot_num]
        return res

    def read_redis_hot_article(self, channel_id):
        return self.read_redis_hot_song(channel_id)

    def read_hbase_song_similar(self, table_name, key_format, song_num):
        try:
            row_data = self.hbu.get_table_row(table_name, key_format)
            res = parse_similar_song_ids(row_data, song_num)
        except Exception as exc:
            logger.error(
                "%s ERROR read similar song exception: %s",
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                exc,
            )
            res = []
        return res

    def read_hbase_article_similar(self, table_name, key_format, article_num):
        return self.read_hbase_song_similar(table_name, key_format, article_num)


if __name__ == "__main__":
    rr = ReadRecall()
