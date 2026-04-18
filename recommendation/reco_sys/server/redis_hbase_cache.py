import logging
from datetime import datetime

from server import cache_client
from server.music_logic import build_cache_mapping, parse_song_id_list

logger = logging.getLogger("recommend")


def get_cache_from_redis_hbase(temp, hbu):
    """
    Read cached song recommendations from Redis first, then HBase wait queue.
    """

    style_key = getattr(temp, "style_id", temp.channel_id)
    key = "reco:{}:{}:art".format(temp.user_id, style_key)
    res = cache_client.zrevrange(key, 0, temp.article_num - 1)

    if res:
        cache_client.zrem(key, *res)
    else:
        cache_client.delete(key)
        try:
            hbase_cache = parse_song_id_list(
                hbu.get_table_row(
                    "wait_recommend",
                    "reco:{}".format(temp.user_id).encode(),
                    "channel:{}".format(style_key).encode(),
                )
            )
        except Exception as exc:
            logger.warning(
                "%s WARN read user_id:%s wait_recommend exception:%s not exist",
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                temp.user_id,
                exc,
            )
            hbase_cache = []

        if not hbase_cache:
            return hbase_cache

        if len(hbase_cache) > 100:
            logger.info(
                "%s INFO reduce user_id:%s channel:%s wait_recommend data",
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                temp.user_id,
                style_key,
            )
            cache_redis = hbase_cache[:100]
            cache_client.zadd(key, build_cache_mapping(cache_redis))
            hbu.get_table_put(
                "wait_recommend",
                "reco:{}".format(temp.user_id).encode(),
                "channel:{}".format(style_key).encode(),
                str(hbase_cache[100:]).encode(),
            )
        else:
            logger.info(
                "%s INFO delete user_id:%s channel:%s wait_recommend data",
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                temp.user_id,
                style_key,
            )
            hbu.get_table_put(
                "wait_recommend",
                "reco:{}".format(temp.user_id).encode(),
                "channel:{}".format(style_key).encode(),
                str([]).encode(),
            )
            cache_client.zadd(key, build_cache_mapping(hbase_cache))

        res = cache_client.zrevrange(key, 0, temp.article_num - 1)
        if res:
            cache_client.zrem(key, *res)

    res = list(map(int, res))
    logger.info(
        "%s INFO get cache data and store user_id:%s channel:%s cache history data",
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        temp.user_id,
        style_key,
    )

    hbu.get_table_put(
        "history_recommend",
        "reco:his:{}".format(temp.user_id).encode(),
        "channel:{}".format(style_key).encode(),
        str(res).encode(),
        timestamp=temp.time_stamp,
    )

    return res
