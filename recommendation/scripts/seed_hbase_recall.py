import os

import happybase


def create_connection():
    connection = happybase.Connection(
        host=os.getenv("HBASE_HOST", "hbase"),
        port=int(os.getenv("HBASE_THRIFT_PORT", "9090")),
        protocol="compact",
        transport="framed",
        timeout=5000,
    )
    connection.open()
    return connection


def main():
    connection = create_connection()
    try:
        recall_table = connection.table("cb_recall")
        similar_table = connection.table("song_similar")
        history_table = connection.table("history_recall")

        recall_table.put(
            b"recall:user:7",
            {
                b"online:rock": b"[6, 18, 9]",
                b"online:2": b"[6, 18, 9]",
            },
        )
        similar_table.put(
            b"42",
            {
                b"similar:6": b"0.98",
                b"similar:18": b"0.95",
                b"similar:9": b"0.91",
            },
        )
        history_table.put(
            b"reco:his:7",
            {
                b"style:rock": b"[18]",
            },
        )
        print("seeded hbase personalized recall data")
    finally:
        connection.close()


if __name__ == "__main__":
    main()
