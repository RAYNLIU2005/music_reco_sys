package com.example.yin.service.impl;

import com.example.yin.dao.SongListMapper;
import com.example.yin.domain.Consumer;
import com.example.yin.domain.Singer;
import com.example.yin.domain.SongList;
import com.example.yin.service.SongListService;
import org.apache.http.util.TextUtils;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.ArrayList;
import java.util.List;

@Service
public class SongListServiceImpl implements SongListService {

    @Autowired
    private SongListMapper songListMapper;

    @Autowired
    private ConsumerServiceImpl consumerService;

    @Override
    public boolean updateSongListMsg(SongList songList) {
        return songListMapper.updateSongListMsg(songList) >0 ?true:false;
    }

    @Override
    public boolean deleteSongList(Integer id) {
        return songListMapper.deleteSongList(id) >0 ?true:false;
    }

    @Override
    public List<SongList> allSongList()
    {
        return songListMapper.allSongList();
    }

    @Override
    public List<SongList> likeTitle(String title)
    {
        return songListMapper.likeTitle(title);
    }

    @Override
    public List<SongList> likeStyle(String style)
    {
        return songListMapper.likeStyle(style);
    }

    @Override
    public List<SongList> recommendSongList(int userId,int size) {
        List<SongList> songListList = new ArrayList<>();
        // 查看用户是否设置过兴趣标签
        String tags = "";
        List<Consumer> consumers = consumerService.userOfId(userId);

        if (consumers.size() > 0) {
            tags = consumers.get(0).getTags();
        }
        if (!TextUtils.isEmpty(tags)) {
            List<String> singerName = new ArrayList<>();
            String[] split = tags.split(",");
            for (int i = 0; i < split.length; i++) {
                String style = split[i];
                List<SongList> songLists = songListMapper.likeStyle('%' + style + '%');
                if (songLists.size() > 0) {
                    songListList.add(songLists.get(0));
                    singerName.add(songLists.get(0).getTitle());
                }
            }

            List<SongList> singers = songListMapper.hotSongList(size);

            for (int i = 0; i < singers.size(); i++) {
                if (songListList.size() >= size) {
                    continue;
                }
                String singer = singers.get(i).getTitle();
                if (!singerName.contains(singer)) {
                    singerName.add(singer);
                    songListList.add(singers.get(i));
                }
            }

        } else {
            songListList = songListMapper.hotSongList(size);
        }

        return songListList;
    }

    @Override
    public List<SongList> similarSongList(String tags, int size) {
        List<SongList> songListList = new ArrayList<>();

        if (!TextUtils.isEmpty(tags)) {
            List<String> singerName = new ArrayList<>();
            String[] split = tags.split(",");
            for (int i = 0; i < split.length; i++) {
                String style = split[i];
                List<SongList> songLists = songListMapper.likeStyle('%' + style + '%');

                for (int j = 0; j < songLists.size(); j++) {
                    if (songListList.size() >= size) {
                        continue;
                    }
                    String singer = songLists.get(j).getTitle();
                    if (!singerName.contains(singer)) {
                        singerName.add(singer);
                        songListList.add(songLists.get(j));
                    }
                }
            }

            List<SongList> singers = songListMapper.hotSongList(size);

            for (int i = 0; i < singers.size(); i++) {
                if (songListList.size() >= size) {
                    continue;
                }
                String singer = singers.get(i).getTitle();
                if (!singerName.contains(singer)) {
                    singerName.add(singer);
                    songListList.add(singers.get(i));
                }
            }

        } else {
            songListList = songListMapper.hotSongList(size);
        }

        return songListList;
    }

    @Override
    public List<SongList> hotSongList(int size) {
        return songListMapper.hotSongList(size);
    }

    @Override
    public boolean addSongList(SongList songList)
    {
        return songListMapper.insertSelective(songList) > 0?true:false;
    }

    @Override
    public boolean updateSongListImg(SongList songList) {

        return songListMapper.updateSongListImg(songList) >0 ?true:false;
    }
}
