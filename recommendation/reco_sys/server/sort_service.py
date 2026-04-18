import logging
import os
from datetime import datetime

logger = logging.getLogger("recommend")

try:
    from server import SORT_SPARK
except Exception:
    SORT_SPARK = None

try:
    from pyspark.ml.classification import LogisticRegressionModel
    from pyspark.ml.linalg import DenseVector
    import numpy as np
    import pandas as pd

    SPARK_SORT_AVAILABLE = SORT_SPARK is not None
except Exception:
    LogisticRegressionModel = None
    DenseVector = None
    np = None
    pd = None
    SPARK_SORT_AVAILABLE = False

try:
    import tensorflow as tf
    from server.models.tensorflow_ftrl import LrWithFtrl

    TF_AVAILABLE = True
except Exception:
    tf = None
    LrWithFtrl = None
    TF_AVAILABLE = False


def lr_sort_service(reco_set, temp, hbu):
    """Sort recalled ids with an optional Spark LR model."""
    if not SPARK_SORT_AVAILABLE:
        logger.warning("spark lr sort unavailable, keep recall order for user_id:%s", temp.user_id)
        return reco_set

    model_path = os.getenv("LR_MODEL_PATH", "")
    if not model_path:
        logger.warning("LR_MODEL_PATH not configured, keep recall order for user_id:%s", temp.user_id)
        return reco_set

    try:
        user_feature = eval(
            hbu.get_table_row(
                "ctr_feature_user",
                "{}".format(temp.user_id).encode(),
                "channel:{}".format(temp.channel_id).encode(),
            )
        )
        logger.info(
            "%s INFO get user user_id:%s channel:%s profile data",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            temp.user_id,
            temp.channel_id,
        )
    except Exception:
        user_feature = []

    if not user_feature or not reco_set:
        return reco_set

    try:
        result = []
        for article_id in reco_set:
            try:
                article_feature = eval(
                    hbu.get_table_row(
                        "ctr_feature_article",
                        "{}".format(article_id).encode(),
                        "article:{}".format(article_id).encode(),
                    )
                )
            except Exception:
                article_feature = [0.0] * 111

            feature_values = []
            feature_values.extend([article_feature[0]])
            feature_values.extend(article_feature[11:])
            feature_values.extend(user_feature)
            feature_values.extend(article_feature[1:11])
            result.append([temp.user_id, article_id, DenseVector(feature_values)])

        df = pd.DataFrame(result, columns=["user_id", "article_id", "features"])
        test = SORT_SPARK.createDataFrame(df)
        model = LogisticRegressionModel.load(model_path)
        predict = model.transform(test)

        def vector_to_double(row):
            return float(row.article_id), float(row.probability[1])

        res = (
            predict.select(["article_id", "probability"])
            .rdd.map(vector_to_double)
            .toDF(["article_id", "probability"])
            .sort("probability", ascending=False)
        )
        article_list = [item.article_id for item in res.collect()]
        if len(article_list) > 200:
            article_list = article_list[:200]
        return list(map(int, article_list))
    except Exception as exc:
        logger.warning("spark lr sort failed for user_id:%s, use recall order: %s", temp.user_id, exc)
        return reco_set


def lrftrl_sort_service(reco_set, temp, hbu):
    """Sort recalled ids with TensorFlow FTRL if available."""
    if not TF_AVAILABLE or np is None or pd is None:
        logger.warning("tensorflow not available, fallback to LR sort")
        return lr_sort_service(reco_set, temp, hbu)

    try:
        user_feature = eval(
            hbu.get_table_row(
                "ctr_feature_user",
                "{}".format(temp.user_id).encode(),
                "channel:{}".format(temp.channel_id).encode(),
            )
        )
        logger.info(
            "%s INFO get user user_id:%s channel:%s profile data",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            temp.user_id,
            temp.channel_id,
        )
    except Exception:
        user_feature = []
        logger.info(
            "%s WARN get user user_id:%s channel:%s profile data failed",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            temp.user_id,
            temp.channel_id,
        )

    if not user_feature or not reco_set:
        return reco_set

    try:
        result = []
        for article_id in reco_set:
            try:
                article_feature = eval(
                    hbu.get_table_row(
                        "ctr_feature_article",
                        "{}".format(article_id).encode(),
                        "article:{}".format(article_id).encode(),
                    )
                )
            except Exception:
                article_feature = []

            if not article_feature:
                article_feature = [0.0] * 111

            feature_values = []
            feature_values.extend(user_feature)
            feature_values.extend(article_feature)
            result.append(feature_values)

        arr = np.array(result)
        lwf = LrWithFtrl()
        predictions = lwf.predict(tf.constant(arr))
        df = pd.DataFrame(
            np.concatenate((np.array(reco_set).reshape(len(reco_set), 1), predictions), axis=1),
            columns=["article_id", "prob"],
        )
        df_sort = df.sort_values(by=["prob"], ascending=True)
        if len(df_sort) > 100:
            reco_set = list(df_sort.iloc[:100, 0])
        reco_set = list(df_sort.iloc[:, 0])
        return reco_set
    except Exception as exc:
        logger.warning("tensorflow sort failed for user_id:%s, fallback to LR sort: %s", temp.user_id, exc)
        return lr_sort_service(reco_set, temp, hbu)
