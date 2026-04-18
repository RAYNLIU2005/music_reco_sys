package com.example.yin.service;

import com.example.yin.domain.Singer;
import com.example.yin.domain.Song;
import com.example.yin.domain.SongList;

import java.util.List;

public interface SongService {

    boolean addSong (Song song);

    boolean updateSongMsg(Song song);

    boolean updateSongUrl(Song song);

    boolean updateSongPic(Song song);

    boolean deleteSong(Integer id);

    List<Song> allSong();

    List<Song> songOfSingerId(Integer singerId);

    List<Song> songOfId(Integer id);

    List<Song> songOfSingerName(String name);

    List<Song> likeStyle(String style);
    List<Song> songRecommend(List<String> ids);


    List<Song> recommendSong(int userId, int size);
    boolean playAction(int userId, String style, int songId);
    List<Song> hotSong(int size);
}
