<template>
  <el-container>
    <el-header>
      <yin-header v-if="showNav"></yin-header>
    </el-header>
    <el-main>
      <router-view />
      <yin-current-play></yin-current-play>
      <yin-play-bar v-if="showPlay"></yin-play-bar>
      <yin-scroll-top v-if="showPlay"></yin-scroll-top>
      <yin-audio></yin-audio>
    </el-main>
  </el-container>
</template>

<script lang="ts" setup>
import { getCurrentInstance,watch,ref } from "vue";
import YinHeader from "@/components/layouts/YinHeader.vue";
import YinCurrentPlay from "@/components/layouts/YinCurrentPlay.vue";
import YinPlayBar from "@/components/layouts/YinPlayBar.vue";
import YinScrollTop from "@/components/layouts/YinScrollTop.vue";
import YinAudio from "@/components/layouts/YinAudio.vue";

const { proxy } = getCurrentInstance();
import { useStore } from "vuex";
const store = useStore();
const showPlay = ref(false);
const showNav = ref(true);


watch(() => store.getters.showPlay, (newValue, oldValue) => {
      showPlay.value = newValue;
      }, {deep: true});

watch(() => store.getters.showNav, (newValue, oldValue) => {
      showNav.value = newValue;
      }, {deep: true});

if (sessionStorage.getItem("dataStore")) {
  proxy.$store.replaceState(Object.assign({}, proxy.$store.state, JSON.parse(sessionStorage.getItem("dataStore"))));
}

window.addEventListener("beforeunload", () => {
  sessionStorage.setItem("dataStore", JSON.stringify(proxy.$store.state));
});
</script>

<style lang="scss" scoped>
@import "@/assets/css/var.scss";
@import "@/assets/css/global.scss";

.el-container {
  min-height: calc(100% - 60px);
}
.el-header {
  padding: 0;
}
.el-main {
  padding-left: 0;
  padding-right: 0;
}
</style>
