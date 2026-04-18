package com.example.yin.service;

import com.example.yin.domain.Singer;
import com.example.yin.domain.SongList;

import java.util.List;

public interface SingerService {

    boolean addSinger (Singer singer);

    boolean updateSingerMsg(Singer singer);

    boolean updateSingerPic(Singer singer);

    boolean deleteSinger(Integer id);

    List<Singer> allSinger();

    List<Singer> singerOfName(String name);

    List<Singer> singerOfSex(Integer sex);
    List<Singer> recommendSingerList(int userId,int size);
    List<Singer> hotSingerList(int size);
}
