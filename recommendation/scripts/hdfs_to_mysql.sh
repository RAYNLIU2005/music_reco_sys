#!/usr/bin/env bash

  # sqoop export \
  #  --connect jdbc:mysql://ubuntu-master:3306/toutiao \
  #  --username root \
  #  --password wzy562400. \
  #  --table news_channel \
  #  --export-dir /user/hive/warehouse/toutiao.db/news_channel \
  #  -m 1 \
  #  --verbose \
  #  --input-fields-terminated-by ','

  # sqoop export \
  #  --connect jdbc:mysql://ubuntu-master:3306/toutiao \
  #  --username root \
  #  --password wzy562400. \
  #  --table user_basic \
  #  --export-dir /user/hive/warehouse/toutiao.db/user_basic \
  #  -m 1 \
  #  --verbose \
  #  --input-fields-terminated-by ','

  sqoop export \
   --connect jdbc:mysql://192.168.248.147:3306/toutiao \
   --username root \
   --password wzy562400. \
   --table article_data \
   --export-dir /user/hive/warehouse/article.db/article_data \
   -m 1 \
   --verbose \
   --input-fields-terminated-by ','