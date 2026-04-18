package com.example.yin.service;

import com.example.yin.domain.SongList;

import java.util.List;

public interface SongListService {

    boolean addSongList (SongList songList);

    boolean updateSongListMsg(SongList songList);

    boolean updateSongListImg(SongList songList);

    boolean deleteSongList(Integer id);

    List<SongList> allSongList();

    List<SongList> likeTitle(String title);

    List<SongList> likeStyle(String style);

    List<SongList> recommendSongList(int userId,int size);

    List<SongList> similarSongList(String style,int size);

    List<SongList> hotSongList(int size);
}
