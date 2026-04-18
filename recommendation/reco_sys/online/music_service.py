import logging
import time

from .music_logic import (
    build_hot_song_updates,
    build_new_song_update,
    encode_song_id_list,
    filter_recalled_song_ids,
    is_positive_song_action,
    load_history_song_ids,
    make_history_row_key,
    make_history_style_column,
    make_hot_song_key,
    make_new_song_key,
    make_online_recall_column,
    make_recall_row_key,
    parse_song_action_message,
    top_similar_song_ids,
)


logger = logging.getLogger("online")


class OnlineRecallService:
    def __init__(self, redis_client, hbase_pool, top_k=10, now_provider=None):
        self.redis_client = redis_client
        self.hbase_pool = hbase_pool
        self.top_k = top_k
        self.now_provider = now_provider or time.time

    def process_hot_song_messages(self, raw_messages):
        updates = build_hot_song_updates(raw_messages)
        for style, song_id in updates:
            self.redis_client.zincrby(make_hot_song_key(style), 1, song_id)
            logger.info("store style:%s add hot song:%s", style, song_id)
        return len(updates)

    def process_new_song_messages(self, raw_messages):
        processed = 0
        for raw_message in raw_messages:
            parsed = build_new_song_update(raw_message)
            if not parsed:
                continue

            style, song_id = parsed
            self.redis_client.zadd(make_new_song_key(style), {song_id: self.now_provider()})
            logger.info("store style:%s add new song:%s", style, song_id)
            processed += 1

        return processed

    def process_similar_song_messages(self, raw_messages):
        processed = 0
        for raw_message in raw_messages:
            event = parse_song_action_message(raw_message)
            if not event or not is_positive_song_action(event.action):
                continue

            self._store_similar_song_recall(event)
            processed += 1

        return processed

    def _store_similar_song_recall(self, event):
        with self.hbase_pool.connection() as connection:
            similar_table = connection.table("song_similar")
            history_table = connection.table("history_recall")
            recall_table = connection.table("cb_recall")

            similar_cells = similar_table.row(event.song_id.encode("utf-8"), columns=[b"similar"])
            candidate_song_ids = top_similar_song_ids(similar_cells, self.top_k)
            if not candidate_song_ids:
                return

            history_cells = history_table.cells(
                make_history_row_key(event.user_id),
                make_history_style_column(event.style),
            )
            history_song_ids = load_history_song_ids(history_cells)
            filtered_song_ids = filter_recalled_song_ids(candidate_song_ids, history_song_ids)
            if not filtered_song_ids:
                return

            recall_table.put(
                make_recall_row_key(event.user_id),
                {make_online_recall_column(event.style): encode_song_id_list(filtered_song_ids)},
            )
            logger.info("store user:%s style:%s online recall:%s", event.user_id, event.style, filtered_song_ids)
