#!/usr/bin/env bash


# 多个活动相似导入
# time=`date +"%Y-%m-%d" -d "-1day"`
# declare -A check
# check=([blade_user]=update_time  [lswl_group_activity]=update_time)
# declare -A merge
# merge=([blade_user]=id  [lswl_group_activity]=id)

# for k in ${!check[@]}
# do
#     sqoop import \
#         --connect jdbc:mysql://47.108.228.245:3388/qiqi_app?tinyInt1isBit=false \
#         --username logtail_slave \
#         --password "slave(>>&^&%)" \
#         --table $k \
#         --m 4 \
#         --target-dir /user/hive/warehouse/qiqi.db/$k \
#         --incremental lastmodified \
#         --check-column ${check[$k]} \
#         --merge-key ${merge[$k]} \
#         --last-value ${time}
# done



# 全量导入表 生产库
# sqoop import \
#     --connect jdbc:mysql://47.108.228.245:3388/qiqi_app?tinyInt1isBit=false \
#     --username logtail_slave \
#     --password "slave(>>&^&%)" \
#     --table blade_user \
#     --m 4 \
#     --hive-home /opt/hive-2.3.4 \
#     --hive-import \
#     --hive-drop-import-delims \
#     --hive-table qiqi.blade_user \
#     --hive-overwrite

# sqoop import \
#     --connect jdbc:mysql://47.108.228.245:3388/qiqi_app?tinyInt1isBit=false \
#     --username logtail_slave \
#     --password "slave(>>&^&%)" \
#     --table lswl_group_activity \
#     --m 4 \
#     --hive-home /opt/hive-2.3.4 \
#     --hive-import \
#     --hive-drop-import-delims \
#     --hive-table qiqi.lswl_group_activity \
#     --hive-overwrite

# 全量导入表 测试库
sqoop import \
    --connect jdbc:mysql://192.168.248.147:3306/tp_music?tinyInt1isBit=false \
    --username root \
    --password wzy562400. \
    --table consumer \
    --m 4 \
    --hive-home /opt/hive-2.3.4 \
    --hive-import \
    --hive-drop-import-delims \
    --hive-table music.consumer \
    --hive-overwrite

# sqoop import \
#     --connect jdbc:mysql://192.168.248.147:3306/tp_music?tinyInt1isBit=false \
#     --username root \
#     --password wzy562400. \
#     --table song \
#     --m 4 \
#     --hive-home /opt/hive-2.3.4 \
#     --hive-import \
#     --hive-drop-import-delims \
#     --hive-table music.song \
#     --hive-overwrite
