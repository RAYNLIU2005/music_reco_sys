<template>
  <div class="play-list-container">
    <div class="content-left">
      <yin-nav :styleList="songStyle" :activeName="activeName" @click="handleChangeView"></yin-nav>
      <play-list :playList="data" path="song-sheet-detail"></play-list>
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
      <recommend-list :playList="recommendData" path="song-sheet-detail" v-if="!needLoging"></recommend-list>
      <div v-if="needLoging" class="loging-tip">请先登录</div>
    </div>
  </div>
</template>

<script lang="ts">
import { defineComponent, ref, computed } from "vue";
import YinNav from "@/components/layouts/YinNav.vue";
import PlayList from "@/components/PlayList.vue";
import RecommendList from "@/components/RecommendList.vue";
import { SONGLISTSTYLE } from "@/enums";
import { HttpManager } from "@/api";
import mixin from "@/mixins/mixin";
import { useStore } from "vuex";

export default defineComponent({
  components: {
    YinNav,
    PlayList,
    RecommendList,
  },
  setup() {
    const activeName = ref("全部");
    const pageSize = ref(15); // 页数
    const currentPage = ref(1); // 当前页
    const pageSizeRight = ref(9); // 页数
    const currentPageRight = ref(1); // 当前页
    const songStyle = ref(SONGLISTSTYLE); // 歌单导航栏类别 
    const recomendStyle = ref([{name: "歌单推荐",type: ""}]); // 歌单推荐
    const allPlayList = ref([]); // 歌单
    const recommendData = ref([]);
    const { checkStatus } = mixin();
    const needLoging = ref(false);

    const store = useStore();

    const userId = computed(() => store.getters.userId);
    const data = computed(() => allPlayList.value.slice((currentPage.value - 1) * pageSize.value, currentPage.value * pageSize.value));


    // 获取全部歌单
    async function getSongList() {
      allPlayList.value = ((await HttpManager.getSongList()) as ResponseBody).data;
      currentPage.value = 1;
    }
    // 获取推荐歌单
    async function getSongListRight() {
      const resultRecommend = ((await HttpManager.getRecommendSongList(userId.value,9)) as ResponseBody).data;
      recommendData.value = resultRecommend;
    }
    // 通过类别获取歌单
    async function getSongListOfStyle(style) {
      allPlayList.value = ((await HttpManager.getSongListOfStyle(style)) as ResponseBody).data;
      currentPage.value = 1;
    }

    try {
      getSongList();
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
          await getSongList();
        } else {
          await getSongListOfStyle(item.name);
        }
      } catch (error) {
        console.error(error);
      }
    }
    // 获取当前页
    function handleCurrentChange(val) {
      currentPage.value = val;
    }
    // 获取当前页
    function handleCurrentChangeRight(val) {
      currentPageRight.value = val;
    }
    return {
      activeName,
      songStyle,
      recomendStyle,
      pageSize,
      pageSizeRight,
      currentPage,
      currentPageRight,
      allPlayList,
      data,
      recommendData,
      handleChangeView,
      handleCurrentChange,
      handleCurrentChangeRight,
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