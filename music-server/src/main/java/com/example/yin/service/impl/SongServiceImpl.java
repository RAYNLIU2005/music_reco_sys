package com.example.yin.service.impl;

import com.alibaba.fastjson.JSON;
import com.alibaba.fastjson.JSONArray;
import com.alibaba.fastjson.JSONObject;
import com.example.yin.dao.SongMapper;
import com.example.yin.domain.Consumer;
import com.example.yin.domain.Singer;
import com.example.yin.domain.Song;
import com.example.yin.service.SongService;
import org.apache.hadoop.conf.Configuration;
import org.apache.hadoop.hbase.Cell;
import org.apache.hadoop.hbase.HBaseConfiguration;
import org.apache.hadoop.hbase.TableName;
import org.apache.hadoop.hbase.client.*;
import org.apache.http.util.TextUtils;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.redis.core.RedisTemplate;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.stereotype.Service;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Calendar;
import java.util.List;

@Service
public class SongServiceImpl implements SongService {

    @Autowired
    private SongMapper songMapper;

    @Autowired
    private ConsumerServiceImpl consumerService;


    @Override
    public List<Song> allSong()
    {
        return songMapper.allSong();
    }

    @Override
    public boolean addSong(Song song)
    {

        return songMapper.insertSelective(song) > 0?true:false;
    }

    @Override
    public boolean updateSongMsg(Song song) {
        return songMapper.updateSongMsg(song) >0 ?true:false;
    }

    @Override
    public boolean updateSongUrl(Song song) {

        return songMapper.updateSongUrl(song) >0 ?true:false;
    }

    @Override
    public boolean updateSongPic(Song song) {

        return songMapper.updateSongPic(song) >0 ?true:false;
    }

    @Override
    public boolean deleteSong(Integer id) {
        return songMapper.deleteSong(id) >0 ?true:false;
    }

    @Override
    public List<Song> songOfSingerId(Integer singerId) {
        // 给歌手增加点击量
        songMapper.updateLPlayNum(singerId);

        return songMapper.songOfSingerId(singerId);
    }

    @Override
    public List<Song> songOfId(Integer id)

    {
        return songMapper.songOfId(id);
    }

    @Override
    public List<Song> songOfSingerName(String name)

    {
        return songMapper.songOfSingerName(name);
    }

    @Override
    public List<Song> likeStyle(String style) {
        return songMapper.likeStyle(style);
    }

    @Override
    public List<Song> songRecommend(List<String> ids) {
        return songMapper.songRecommend(ids);
    }


    @Override
    public List<Song> recommendSong(int userId, int size) {
        List<Song> songList = new ArrayList<>();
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
                List<Song> songLists = songMapper.songOfSingerName('%' + style + '%');
                if (songLists.size() > 0) {
                    songList.add(songLists.get(0));
                    singerName.add(songLists.get(0).getName());
                }
            }

            List<Song> singers = songMapper.hotSong(size);

            for (int i = 0; i < singers.size(); i++) {
                if (songList.size() >= size) {
                    continue;
                }
                String singer = singers.get(i).getName();
                if (!singerName.contains(singer)) {
                    singerName.add(singer);
                    songList.add(singers.get(i));
                }
            }

        } else {
            songList = songMapper.hotSong(size);
        }

        return songList;
    }

    @Override
    public boolean playAction(int userId, String style, int songId) {
        // 发一条kafka消息
        sendKafka(userId, style,songId);
        return true;
    }

    @Autowired
    private KafkaTemplate<String, String> kafkaTemplate;
    public void sendKafka(Integer userId,String style,Integer songId) {

        Calendar calendar = Calendar.getInstance();
        SimpleDateFormat formatter = new SimpleDateFormat("dd-MM-yyyy HH:mm:ss");

        JSONObject objectParam = new JSONObject();
        objectParam.put("action","click");
        objectParam.put("userId",String.valueOf(userId));
        objectParam.put("songId",String.valueOf(songId));
        objectParam.put("algorithmCombine","C2");

        JSONObject object = new JSONObject();
        object.put("actionTime",formatter.format(calendar.getTime()));
        object.put("readTime",formatter.format(calendar.getTime()));
        object.put("style",style);
        object.put("param",objectParam);

        kafkaTemplate.send("click-trace", 0, "key", object.toJSONString());
    }

    @Override
    public List<Song> hotSong(int size) {
        return songMapper.hotSong(size);
    }


}
