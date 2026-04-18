import logging
import os

import happybase
import redis

from setting.default import DefaultConfig

logger = logging.getLogger("recommend")

pool = happybase.ConnectionPool(
    size=10,
    host=DefaultConfig.HBASE_HOST,
    port=DefaultConfig.HBASE_THRIFT_PORT,
    protocol="compact",
    transport="framed",
)

redis_kwargs = {
    "host": DefaultConfig.REDIS_HOST,
    "port": DefaultConfig.REDIS_PORT,
    "decode_responses": True,
}
if DefaultConfig.REDIS_PWD:
    redis_kwargs["password"] = DefaultConfig.REDIS_PWD

redis_client = redis.StrictRedis(db=DefaultConfig.REDIS_RECO_DB, **redis_kwargs)
cache_client = redis.StrictRedis(db=DefaultConfig.REDIS_CACHE_DB, **redis_kwargs)

SORT_SPARK = None
if os.getenv("ENABLE_SPARK_SORT", "0").lower() in ("1", "true", "yes"):
    try:
        from pyspark import SparkConf
        from pyspark.sql import SparkSession

        conf = SparkConf()
        conf.setAll(DefaultConfig.SPARK_GRPC_CONFIG)
        SORT_SPARK = SparkSession.builder.config(conf=conf).getOrCreate()
    except Exception as exc:
        logger.warning("spark sort session init skipped: %s", exc)
