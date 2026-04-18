import os
import sys
import time

import happybase


TABLES = {
    "cb_recall": {
        "als": {"max_versions": 10},
        "content": {"max_versions": 10},
        "online": {"max_versions": 10},
    },
    "history_recall": {
        "channel": {"max_versions": 50},
        "style": {"max_versions": 50},
    },
    "history_recommend": {
        "channel": {"max_versions": 50},
    },
    "wait_recommend": {
        "channel": {"max_versions": 10},
    },
    "song_similar": {
        "similar": {"max_versions": 10},
    },
    "ctr_feature_user": {
        "channel": {"max_versions": 10},
    },
    "ctr_feature_article": {
        "article": {"max_versions": 10},
    },
}


def create_connection():
    return happybase.Connection(
        host=os.getenv("HBASE_HOST", "hbase"),
        port=int(os.getenv("HBASE_THRIFT_PORT", "9090")),
        protocol="compact",
        transport="framed",
        timeout=5000,
    )


def main():
    retries = int(os.getenv("HBASE_INIT_RETRIES", "60"))
    interval = int(os.getenv("HBASE_INIT_INTERVAL", "5"))

    for attempt in range(1, retries + 1):
        try:
            connection = create_connection()
            connection.open()

            existing_tables = {
                name.decode("utf-8") if isinstance(name, bytes) else name
                for name in connection.tables()
            }

            for table_name, families in TABLES.items():
                if table_name in existing_tables:
                    print("table already exists:", table_name)
                    continue
                connection.create_table(table_name, families)
                print("created table:", table_name)

            connection.close()
            print("hbase init completed")
            return
        except Exception as exc:
            print("hbase init attempt {}/{} failed: {}".format(attempt, retries, exc))
            time.sleep(interval)

    print("hbase init failed after {} attempts".format(retries))
    sys.exit(1)


if __name__ == "__main__":
    main()
