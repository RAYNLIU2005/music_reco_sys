#!/usr/bin/env bash

export JAVA_HOME=/opt/jdk-1.8.0.301
export HADOOP_HOME=/opt/hadoop-2.9.1
export PATH=$PATH:$JAVA_HOME/bin:$HADOOP_HOME/bin

/opt/flume-1.11.0/bin/flume-ng agent -c /opt/flume-1.11.0/conf -f /opt/flume-1.11.0/conf/collect_click.conf -Dflume.root.logger=INFO,console -name a1