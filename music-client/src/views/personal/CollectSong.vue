<template>
  <div class="search-song">
    <song-list :songList="collectSongList" v-if="!needLoging"></song-list>
    <div v-if="needLoging" class="loging-tip">请先登录</div>
  </div>
</template>

<script lang="ts">
import { defineComponent, ref, computed, watch, onMounted, getCurrentInstance } from "vue";
import { useStore } from "vuex";
import SongList from "@/components/SongList.vue";
import { HttpManager } from "@/api";
import mixin from "@/mixins/mixin";

export default defineComponent({
  components: {
    SongList,
  },
  setup() {
    const { proxy } = getCurrentInstance();
    const store = useStore();

    const { checkStatus } = mixin();
    const needLoging = ref(false);

    const collectSongList = ref([]); // 收藏的歌曲
    const userId = computed(() => store.getters.userId);


    // 获取收藏的歌曲
    async function getCollection(userId) {
      collectSongList.value = []
      const result = (await HttpManager.getCollectionOfUser(userId)) as ResponseBody;
      const collectIDList = result.data || []; // 存放收藏的歌曲ID
      // 通过歌曲ID获取歌曲信息
      for (const item of collectIDList) {
        const result = (await HttpManager.getSongOfId(item.songId)) as ResponseBody;
        collectSongList.value.push(result.data[0]);
      }
    }

    onMounted(() => {
      if(!checkStatus()){
        needLoging.value = true;
      } else {
        getCollection(userId.value);
      }

    });


    return {
      collectSongList,
      needLoging,
    };
  },
});
</script>
<style lang="scss" scoped>

.loging-tip {
  font-size: 24px;
  margin: 18% 44%;
  background-color: #eee;
  border-radius: 10%;
  box-shadow: 10px 10px 4px 3px rgba(0, 0, 0, 0.2);
}


</style>
