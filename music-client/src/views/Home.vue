<template>
  <div class="play-list-container">
    <div class="content-rank-item" v-if="!needLoging">
      <yin-nav :styleList="playStyle"></yin-nav>
      <play-single-list :playList="data" path="song-sheet-detail"></play-single-list>
    </div>
    <div class="content-rank-item" v-if="!needLoging">
      <yin-nav :styleList="singerStyle" ></yin-nav>
      <singer-rank-list :playList="recommendData" path="singer-detail"></singer-rank-list>
    </div>
    <div class="content-rank-item" v-if="!needLoging">
      <yin-nav :styleList="songStyle"></yin-nav>
      <song-list class="album-body" :songList="songData"></song-list>
    </div>
    <div v-if="needLoging" class="loging-tip">请先登录</div>
  </div>

</template>

<script lang="ts">
import { defineComponent, ref, computed, watch } from "vue";
import YinNav from "@/components/layouts/YinNav.vue";
import PlaySingleList from "@/components/PlaySingleList.vue";
import SingerRankList from "@/components/SingerRankList.vue";
import SongList from "@/components/SongList.vue";
import { HttpManager } from "@/api";
import mixin from "@/mixins/mixin";
import { useStore } from "vuex";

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
    const playStyle = ref([{name: "歌单",type: ""}]); // 歌单导航栏类别 
    const singerStyle = ref([{name: "歌手",type: ""}]); // 歌单推荐
    const songStyle = ref([{name: "歌曲",type: ""}]); // 歌单推荐
    const allPlayList = ref([]); // 歌单
    const allPlayListRight = ref([]); // 歌单
    const allPlayListSong = ref([]); // 歌曲
    const { checkStatus } = mixin();
    const needLoging = ref(false);
    const store = useStore();

    const userId = computed(() => store.getters.userId);

    const data = computed(() => allPlayList.value.slice((currentPage.value - 1) * pageSize.value, currentPage.value * pageSize.value));
    const recommendData = computed(() => allPlayListRight.value.slice((currentPage.value - 1) * pageSize.value, currentPage.value * pageSize.value));
    const songData = computed(() => allPlayListSong.value.slice((currentPageRight.value - 1) * pageSizeRight.value, currentPageRight.value * pageSizeRight.value));

    // 获取首页推荐歌单
    async function getSongList() {
      allPlayList.value = ((await HttpManager.getRecommendSongList(userId.value,10)) as ResponseBody).data;
      currentPage.value = 1;
    }
    // 获取首页推荐歌手
    async function getSongListRight() {
      allPlayListRight.value = ((await HttpManager.getRecommendSingerList(userId.value,10)) as ResponseBody).data;
      currentPageRight.value = 1;
    }
    // 获取推荐歌曲
    async function getRecommendSong() {
      allPlayListSong.value = ((await HttpManager.getRecommendSong(userId.value,20)) as ResponseBody).data;
      currentPageRight.value = 1;
    }

    watch(() => store.getters.token, (newValue, oldValue) => {

        if(newValue != oldValue) {
          if(!checkStatus()){
          needLoging.value = true;
        } else {
          getSongList();
          getSongListRight();
          getRecommendSong();
        }
        }
    
      }, {deep: true})

    try {
      if(!checkStatus()){
        needLoging.value = true;
      } else {
        getSongList();
        getSongListRight();
        getRecommendSong();
      }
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
      needLoging,
    };
  },
});
</script>
<style lang="scss" scoped>

.loging-tip {
  font-size: 24px;
  margin: 18% 45%;
  background-color: #eee;
  border-radius: 10%;
  box-shadow: 10px 10px 4px 3px rgba(0, 0, 0, 0.2);
}



</style>