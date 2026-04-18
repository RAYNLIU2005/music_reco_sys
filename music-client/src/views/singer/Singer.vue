<template>
  <div class="play-list-container">
    <div class="content-left">
      <yin-nav :styleList="singerStyle" :activeName="activeName" @click="handleChangeView"></yin-nav>
      <singer-list :playList="data" path="singer-detail"></singer-list>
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
      <yin-nav :styleList="recomendStyle" :activeName="activeName" @click="handleChangeView"></yin-nav>
      <recommend-singer :playList="recommendData" path="singer-detail" v-if="!needLoging"></recommend-singer>
      <div v-if="needLoging" class="loging-tip">请先登录</div>
    </div>
  </div>
</template>

<script lang="ts" setup>
import { ref, computed } from "vue";
import YinNav from "@/components/layouts/YinNav.vue";
import SingerList from "@/components/SingerList.vue";
import RecommendSinger from "@/components/RecommendSinger.vue";
import { singerStyle } from "@/enums";
import { HttpManager } from "@/api";
import mixin from "@/mixins/mixin";
import { useStore } from "vuex";

// data
const activeName = ref("全部");
const pageSize = ref(15); // 页数
const currentPage = ref(1); // 当前页
const allPlayList = ref([]);
const recommendData = ref([]); // 歌单
const { checkStatus } = mixin();
const needLoging = ref(false);
const recomendStyle = ref([{name: "歌手推荐",type: ""}]); // 歌手推荐
const store = useStore();

const userId = computed(() => store.getters.userId);
// computed
const data = computed(() => {
  return allPlayList.value.slice((currentPage.value - 1) * pageSize.value, currentPage.value * pageSize.value);
});

// 获取所有歌手
async function getAllSinger() {
  const result = (await HttpManager.getAllSinger()) as ResponseBody;
  currentPage.value = 1;
  allPlayList.value = result.data;
}
// 获取推荐歌手
async function getAllSingerRight() {
  const result = ((await HttpManager.getRecommendSingerList(userId.value,9)) as ResponseBody).data;
  recommendData.value = result;
}

getAllSinger();

if(!checkStatus()){
    needLoging.value = true;
} else {
    getAllSingerRight();
}
// 获取当前页
function handleCurrentChange(val) {
  currentPage.value = val;
}

function handleChangeView(item) {
  activeName.value = item.name;
  allPlayList.value = [];
  if (item.name === "全部") {
    getAllSinger();
  } else {
    getSingerSex(item.type);
  }
}

// 通过性别对歌手分类
async function getSingerSex(sex) {
  const result = (await HttpManager.getSingerOfSex(sex)) as ResponseBody;
  currentPage.value = 1;
  allPlayList.value = result.data;
}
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