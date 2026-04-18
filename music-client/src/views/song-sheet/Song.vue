<template>
  <div class="play-list-container">
    <div class="content-left">
      <yin-nav :styleList="songStyle" :activeName="activeName" @click="handleChangeView"></yin-nav>
      <song-list class="album-body" :songList="data"></song-list>
      <el-pagination
        class="pagination"
        background
        layout="prev, pager, next"
        :current-page="currentPage"
        :page-size="pageSize"
        :total="allPlayList.length"
        @current-change="handleCurrentChange"
      >
      </el-pagination>
    </div>
    <div class="content-right">
      <yin-nav :styleList="recomendStyle" ></yin-nav>
      <song-list class="album-body" :songList="recommendData" v-if="!needLoging"></song-list>
      <div v-if="needLoging" class="loging-tip">请先登录</div>
    </div>
  </div>
</template>

<script lang="ts">
import { defineComponent, ref, computed } from "vue";
import YinNav from "@/components/layouts/YinNav.vue";
import SongList from "@/components/SongList.vue";
import { SONGSTYLE } from "@/enums";
import { HttpManager } from "@/api";
import mixin from "@/mixins/mixin";
import { useStore } from "vuex";

export default defineComponent({
  components: {
    YinNav,
    SongList,
  },
  setup() {
    const activeName = ref("全部");
    const pageSize = ref(15); // 页数
    const currentPage = ref(1); // 当前页
    const songStyle = ref(SONGSTYLE); // 歌单导航栏类别 
    const recomendStyle = ref([{name: "歌曲推荐",type: ""}]); // 歌单推荐
    const allPlayList = ref([]); // 歌单
    const recommendData = ref([]); // 歌单
    const { checkStatus } = mixin();
    const needLoging = ref(false);
    const store = useStore();

    const userId = computed(() => store.getters.userId);
    const data = computed(() => allPlayList.value.slice((currentPage.value - 1) * pageSize.value, currentPage.value * pageSize.value));
    // const recommendData = computed(() => allPlayListRight.value.slice((currentPageRight.value - 1) * pageSizeRight.value, currentPageRight.value * pageSizeRight.value));

    // 获取全部歌曲
    async function getSong() {

      allPlayList.value = ((await HttpManager.getSong()) as ResponseBody).data;
      currentPage.value = 1;
    }
    // 获取推荐歌曲
    async function getSongListRight() {
      const resultRecommend = ((await HttpManager.getRecommendSong(userId.value,15)) as ResponseBody).data;
      recommendData.value = resultRecommend;
    }
    // 通过类别获取歌单
    async function getSongOfStyle(style) {
      allPlayList.value = ((await HttpManager.getSongOfStyle(style)) as ResponseBody).data;
      currentPage.value = 1;
    }

    try {
      getSong();
      if(!checkStatus()){
        needLoging.value = true;
      } else {
        getSongListRight();
      }
    } catch (error) {
      console.error(error);
    }

    // 获取歌单
    async function handleChangeView(item) {
      activeName.value = item.name;
      allPlayList.value = [];
      try {
        if (item.name === "全部") {
          await getSong();
        } else {
          await getSongOfStyle(item.name);
        }
      } catch (error) {
        console.error(error);
      }
    }
    // 获取当前页
    function handleCurrentChange(val) {
      currentPage.value = val;
    }

    return {
      activeName,
      songStyle,
      recomendStyle,
      pageSize,
      currentPage,
      allPlayList,
      data,
      recommendData,
      handleChangeView,
      handleCurrentChange,
      needLoging,
    };
  },
});
</script>
<style lang="scss" scoped>

.loging-tip {
  font-size: 24px;
  margin: 40% 40%;
  background-color: #eee;
  border-radius: 10%;
  box-shadow: 10px 10px 4px 3px rgba(0, 0, 0, 0.2);
}



</style>