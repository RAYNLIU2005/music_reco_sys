<template>
  <div class="play-list-container">
    <div class="content-rank-item">
      <yin-nav :styleList="playStyle"></yin-nav>
      <play-single-list :playList="data" path="song-sheet-detail"></play-single-list>
    </div>
    <div class="content-rank-item">
      <yin-nav :styleList="singerStyle" ></yin-nav>
      <singer-rank-list :playList="recommendData" path="singer-detail"></singer-rank-list>
    </div>
    <div class="content-rank-item">
      <yin-nav :styleList="songStyle"></yin-nav>
      <song-list class="album-body" :songList="songData"></song-list>
    </div>
  </div>
</template>

<script lang="ts">
import { defineComponent, ref, computed } from "vue";
import YinNav from "@/components/layouts/YinNav.vue";
import PlaySingleList from "@/components/PlaySingleList.vue";
import SingerRankList from "@/components/SingerRankList.vue";
import SongList from "@/components/SongList.vue";
import { HttpManager } from "@/api";

export default defineComponent({
  components: {
    YinNav,
    PlaySingleList,
    SingerRankList,

    SongList,
  },
  setup() {
    const pageSize = ref(10); // 页数
    const currentPage = ref(1); // 当前页
    const pageSizeRight = ref(20); // 页数
    const currentPageRight = ref(1); // 当前页
    const playStyle = ref([{name: "歌单榜（TOP 10）",type: ""}]); // 歌单导航栏类别 
    const singerStyle = ref([{name: "歌手榜（TOP 10）",type: ""}]); // 歌单推荐
    const songStyle = ref([{name: "歌曲榜（TOP 20）",type: ""}]); // 歌单推荐
    const allPlayList = ref([]); // 歌单
    const allPlayListRight = ref([]); // 歌单
    const allPlayListSong = ref([]); // 歌曲
    const data = computed(() => allPlayList.value.slice((currentPage.value - 1) * pageSize.value, currentPage.value * pageSize.value));
    const recommendData = computed(() => allPlayListRight.value.slice((currentPage.value - 1) * pageSize.value, currentPage.value * pageSize.value));
    const songData = computed(() => allPlayListSong.value.slice((currentPageRight.value - 1) * pageSizeRight.value, currentPageRight.value * pageSizeRight.value));

    // 获取歌单排行
    async function getSongList() {
      allPlayList.value = ((await HttpManager.getRankSongList(10)) as ResponseBody).data;
      currentPage.value = 1;
    }
    // 获取歌手排行
    async function getSongListRight() {
      allPlayListRight.value = ((await HttpManager.getRankSingerList(10)) as ResponseBody).data;
      currentPageRight.value = 1;
    }
    // 获取歌曲排行
    async function getRecommendSong() {
      allPlayListSong.value = ((await HttpManager.getRankSong(20)) as ResponseBody).data;
      currentPageRight.value = 1;
    }

    try {
      getSongList();
      getSongListRight();
      getRecommendSong();
    } catch (error) {
      console.error(error);
    }

    return {
      playStyle,
      singerStyle,
      pageSize,
      pageSizeRight,
      currentPage,
      currentPageRight,
      allPlayList,
      allPlayListRight,
      data,
      songStyle,
      songData,
      recommendData,
    };
  },
});
</script>
