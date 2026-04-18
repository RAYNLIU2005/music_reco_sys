<template>
  <div class="search">
    <!-- <yin-nav :styleList="searchNavList" :activeName="activeName" @click="handleChangeView"></yin-nav> -->
    <component class="search-list" :is="currentView"></component>
  </div>
</template>

<script lang="ts">
import { defineComponent } from "vue";
import YinNav from "@/components/layouts/YinNav.vue";
import CollectSong from "./CollectSong.vue";
import CollectSongList from "./CollectSongList.vue";

export default defineComponent({
  components: {
    YinNav,
    CollectSong,
    CollectSongList,
  },
  data() {
    return {
      searchNavList: [
        {
          name: "歌曲",
          value: "CollectSong",
        },
        {
          name: "歌单",
          value: "CollectSongList",
        },
      ],
      activeName: "歌曲",
      currentView: "CollectSong",
    };
  },
  methods: {
    handleChangeView(item) {
      this.activeName = item.name;
      this.currentView = item.value;
    },
  },
});
</script>

<style lang="scss" scoped>
@import "@/assets/css/var.scss";
@import "@/assets/css/global.scss";

.search {
  margin: auto;
  width: 900px;
  
  .search-list {
    min-height: 480px;
  }
}
</style>
