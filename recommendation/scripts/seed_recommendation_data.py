import os

import redis


DEFAULT_SEED = {
    "ch:rock:hot": ["6", "18", "9"],
    "ch:pop:hot": ["7", "12", "3"],
    "ch:folk:hot": ["14", "13", "4"],
    "ch:electronic:hot": ["8", "15", "2"],
}


def main():
    client = redis.StrictRedis(
        host=os.getenv("REDIS_HOST", "redis"),
        port=int(os.getenv("REDIS_PORT", "6379")),
        db=int(os.getenv("REDIS_RECO_DB", "10")),
        decode_responses=True,
    )

    for key, song_ids in DEFAULT_SEED.items():
        for rank, song_id in enumerate(reversed(song_ids), start=1):
            client.zadd(key, {song_id: rank})

    print("seeded recommendation hot-song data")


if __name__ == "__main__":
    main()
