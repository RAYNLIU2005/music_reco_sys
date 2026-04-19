<template>
  <div class="play-list">
    <div class="play-title" v-if="title">{{ title }}</div>
    <ul class="play-body">
      <li class="card-frame" v-for="(item, index) in playList" :key="index" @click="goAblum(item)">
        <div class="card">
          <el-image class="card-img" fit="contain" :src="attachImageUrl(item.pic)" />
          <div class="mask">
            <yin-icon class="mask-icon" :icon="BOFANG"></yin-icon>
          </div>
        </div>
        <div>
          <p class="card-name">{{ item.name || item.title }}</p>
          <p class="card-auther">{{ item.createUserName }}</p>
        </div>
      </li>
    </ul>
  </div>
</template>

<script lang="ts">
import { defineComponent, getCurrentInstance, toRefs } from "vue";
import type { PropType } from "vue";
import YinIcon from "@/components/layouts/YinIcon.vue";
import mixin from "@/mixins/mixin";
import { Icon } from "@/enums";
import { HttpManager } from "@/api";
import type { PlayListItem } from "@/types/view-models";

export default defineComponent({
  components: {
    YinIcon,
  },
  props: {
    title: String,
    playList: {
      type: Array as PropType<PlayListItem[]>,
      default: () => [],
    },
    path: String,
  },
  setup(props) {
    const { proxy } = getCurrentInstance()!;
    const { routerManager } = mixin();

    const { path } = toRefs(props);

    function goAblum(item: PlayListItem) {
      proxy.$store.commit("setSongDetails", item);
      routerManager(path.value, { path: `/${path.value}/${item.id}` });
    }

    return {
      BOFANG: Icon.BOFANG,
      goAblum,
      attachImageUrl: HttpManager.attachImageUrl,
    };
  },
});
</script>

<style lang="scss" scoped>
@import "@/assets/css/var.scss";
@import "@/assets/css/global.scss";

.play-list {
  @include layout(center);
  width: 100%;

  .play-title {
    height: 60px;
    line-height: 60px;
    font-size: 28px;
    font-weight: 500;
    text-align: center;
    color: $color-black;
    box-sizing: border-box;
  }

  .play-body {
    @include layout(flex-start, stretch, row, wrap);
  }
}

.card-frame {
  display: flex;
  height: 80px;
  width: 100%;
  box-shadow: $box-shadow;
  box-sizing: border-box;
  .card {
    width: 60px;
    height: 60px;
    overflow: hidden;
    margin: 10px 20px 10px 10px;

    .card-img {
      width: 60px;
      height: 60px;
      border-radius: 99px;
    }
  }

  .card-name {
    width: 100%;
    margin: 0.8rem 0rem;
    text-overflow: ellipsis;
    font-size: 14px;
    color: #333;
  }

  .card-auther {
    width: 100%;
    overflow: hidden;
    text-overflow: ellipsis;
    display: -webkit-box;
    -webkit-box-orient: vertical;
    -webkit-line-clamp: 2;
    margin: 0rem 0rem;
    font-size: 12px;
    color: #666;
  }
}

@media screen and (min-width: $sm) {
  .card-frame {
    width: 100%;
    margin: 0.3rem 1.2%;
  }
}

@media screen and (max-width: $sm) {
  .card-frame {
    width: 100%;
    margin: 0.5rem 2%;
  }
}
</style>
