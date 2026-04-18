# Music Recommendation Project

This project is the music-domain refactor of the original article recommendation
system. The remaining active business flow is:

1. User music actions enter Kafka topics such as `click-trace` and `new-song`.
2. The online updater writes hot-song, new-song, and similar-song recall data.
3. The recommendation center merges recall sources, filters history, optionally
   sorts, and returns song recommendations.
4. The gRPC routing layer exposes the music recommendation response contract.

## Runtime baseline

- Python `3.12`
- PySpark `4.1.1`
- Redis client `7.4.0`
- gRPC `1.80.0`
- Protobuf `6.33.6`
- HappyBase `1.3.0`

## Local verification

```bash
docker compose build
docker compose run --rm abtest
docker compose run --rm online
```

## Notes

- The repository still contains historical offline notebooks and legacy scripts,
  but the active runtime path is now focused on music recommendation only.
- `scheduler.update` is intentionally kept as a lightweight music-domain entry
  module so imports stay healthy while offline jobs are rebuilt.
