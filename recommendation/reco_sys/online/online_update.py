import logging
import os
import sys
import time

from pyspark.sql import functions as F

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import setting.logging as lg
from online.music_service import OnlineRecallService
from online.runtime import build_spark_session, create_hbase_pool, create_redis_client, read_kafka_values
from setting.default import DefaultConfig


logger = logging.getLogger("online")


def _collect_batch_values(batch_df):
    return [
        row.value
        for row in batch_df.select("value").where(F.col("value").isNotNull()).collect()
    ]


def _run_batch(batch_df, batch_id, query_name, handler):
    values = _collect_batch_values(batch_df)
    if not values:
        return

    processed = handler(values)
    logger.info("%s processed %s records in batch %s", query_name, processed, batch_id)


def _checkpoint_dir(query_name):
    return os.path.join(DefaultConfig.SPARK_CHECKPOINT_DIR, query_name)


def _start_query(stream_df, query_name, handler):
    return (
        stream_df.writeStream.queryName(query_name)
        .outputMode("append")
        .option("checkpointLocation", _checkpoint_dir(query_name))
        .trigger(processingTime=DefaultConfig.SPARK_TRIGGER_INTERVAL)
        .foreachBatch(lambda batch_df, batch_id: _run_batch(batch_df, batch_id, query_name, handler))
        .start()
    )


def main():
    lg.create_logger()

    spark = build_spark_session()
    service = OnlineRecallService(
        redis_client=create_redis_client(),
        hbase_pool=create_hbase_pool(),
        top_k=DefaultConfig.ONLINE_SIMILAR_TOP_K,
    )

    queries = [
        _start_query(
            read_kafka_values(spark, DefaultConfig.ONLINE_HOT_TOPIC),
            "music-hot-songs",
            service.process_hot_song_messages,
        ),
        _start_query(
            read_kafka_values(spark, DefaultConfig.ONLINE_NEW_TOPIC),
            "music-new-songs",
            service.process_new_song_messages,
        ),
        _start_query(
            read_kafka_values(spark, DefaultConfig.ONLINE_HOT_TOPIC),
            "music-similar-recall",
            service.process_similar_song_messages,
        ),
    ]

    try:
        while True:
            for query in queries:
                if query.isActive:
                    continue

                exception = query.exception()
                if exception:
                    raise RuntimeError(str(exception))

            time.sleep(5)
    except KeyboardInterrupt:
        logger.info("stopping music online recommendation queries")
    finally:
        for query in queries:
            if query.isActive:
                query.stop()
        spark.stop()


if __name__ == "__main__":
    main()
