SET @singer_play_count_exists := (
  SELECT COUNT(*)
  FROM information_schema.COLUMNS
  WHERE TABLE_SCHEMA = DATABASE()
    AND TABLE_NAME = 'singer'
    AND COLUMN_NAME = 'play_count'
);
SET @song_play_count_exists := (
  SELECT COUNT(*)
  FROM information_schema.COLUMNS
  WHERE TABLE_SCHEMA = DATABASE()
    AND TABLE_NAME = 'song'
    AND COLUMN_NAME = 'play_count'
);

SET @singer_sql := IF(
  @singer_play_count_exists = 0,
  'ALTER TABLE singer ADD COLUMN play_count INT NULL DEFAULT 0 COMMENT ''播放次数''',
  'SELECT ''skip singer.play_count'''
);
PREPARE singer_stmt FROM @singer_sql;
EXECUTE singer_stmt;
DEALLOCATE PREPARE singer_stmt;

SET @song_sql := IF(
  @song_play_count_exists = 0,
  'ALTER TABLE song ADD COLUMN play_count INT NULL DEFAULT 0 COMMENT ''播放次数''',
  'SELECT ''skip song.play_count'''
);
PREPARE song_stmt FROM @song_sql;
EXECUTE song_stmt;
DEALLOCATE PREPARE song_stmt;
