import happybase
import redis
from pyspark.sql import SparkSession

from setting.default import DefaultConfig


def create_hbase_pool():
    return happybase.ConnectionPool(
        size=10,
        host=DefaultConfig.HBASE_HOST,
        port=DefaultConfig.HBASE_THRIFT_PORT,
        protocol="compact",
        transport="framed",
    )


def create_redis_client():
    redis_kwargs = {
        "host": DefaultConfig.REDIS_HOST,
        "port": DefaultConfig.REDIS_PORT,
        "db": DefaultConfig.REDIS_RECO_DB,
        "decode_responses": True,
    }
    if DefaultConfig.REDIS_PWD:
        redis_kwargs["password"] = DefaultConfig.REDIS_PWD
    return redis.StrictRedis(**redis_kwargs)


def build_spark_session():
    builder = SparkSession.builder
    for key, value in DefaultConfig.SPARK_ONLINE_CONFIG:
        builder = builder.config(key, value)
    return builder.getOrCreate()


def read_kafka_values(spark, topic):
    return (
        spark.readStream.format("kafka")
        .option("kafka.bootstrap.servers", DefaultConfig.KAFKA_SERVER)
        .option("subscribe", topic)
        .option("startingOffsets", "latest")
        .option("failOnDataLoss", "false")
        .load()
        .selectExpr("CAST(value AS STRING) AS value")
    )
