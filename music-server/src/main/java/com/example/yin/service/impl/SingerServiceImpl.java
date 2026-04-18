package com.example.yin.service.impl;

import com.example.yin.dao.SingerMapper;
import com.example.yin.domain.Consumer;
import com.example.yin.domain.Singer;
import com.example.yin.domain.SongList;
import com.example.yin.service.SingerService;
import org.apache.http.util.TextUtils;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.ArrayList;
import java.util.List;

@Service
public class SingerServiceImpl implements SingerService{

    @Autowired
    private SingerMapper singerMapper;

    @Autowired
    private ConsumerServiceImpl consumerService;

    @Override
    public boolean updateSingerMsg(Singer singer) {
        return singerMapper.updateSingerMsg(singer) > 0;
    }

    @Override
    public boolean updateSingerPic(Singer singer) {

        return singerMapper.updateSingerPic(singer) > 0;
    }

    @Override
    public boolean deleteSinger(Integer id) {
        return singerMapper.deleteSinger(id) > 0;
    }

    @Override
    public List<Singer> allSinger()
    {
        return singerMapper.allSinger();
    }

    @Override
    public boolean addSinger(Singer singer)  {

        return singerMapper.insertSelective(singer) > 0;
    }

    @Override
    public List<Singer> singerOfName(String name)

    {
        return singerMapper.singerOfName(name);
    }

    @Override
    public List<Singer> singerOfSex(Integer sex)

    {
        return singerMapper.singerOfSex(sex);
    }

    @Override
    public List<Singer> recommendSingerList(int userId, int size) {
        List<Singer> singerListList = new ArrayList<>();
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
                List<Singer> songLists = singerMapper.singerOfName('%' + style + '%');
                if (songLists.size() > 0) {
                    singerListList.add(songLists.get(0));
                    singerName.add(songLists.get(0).getName());
                }
            }

            List<Singer> singers = singerMapper.hotSingerList(size);

            for (int i = 0; i < singers.size(); i++) {
                if (singerListList.size() >= size) {
                    continue;
                }
                String singer = singers.get(i).getName();
                if (!singerName.contains(singer)) {
                    singerName.add(singer);
                    singerListList.add(singers.get(i));
                }
            }


        } else {
            singerListList = singerMapper.hotSingerList(size);
        }

        return singerListList;
    }

    @Override
    public List<Singer> hotSingerList(int size) {
        return singerMapper.hotSingerList(size);
    }
}
