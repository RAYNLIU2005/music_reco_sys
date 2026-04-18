#!/usr/bin/env bash

export JAVA_HOME=/opt/jdk-1.8.0.301
export PATH=$PATH:$JAVA_HOME/bin

/opt/kafka_2.11-2.1.0/bin/zookeeper-server-start.sh -daemon /opt/kafka_2.11-2.1.0/config/zookeeper.properties

/opt/kafka_2.11-2.1.0/bin/kafka-server-start.sh /opt/kafka_2.11-2.1.0/config/server.properties

/opt/kafka_2.11-2.1.0/bin/kafka-topics.sh --zookeeper ubuntu-master:2181 --create --replication-factor 1 --topic click-trace --partitions 1

/opt/kafka_2.11-2.1.0/bin/kafka-topics.sh --zookeeper ubuntu-master:2181 --create --replication-factor 1 --topic new-article --partitions 1
