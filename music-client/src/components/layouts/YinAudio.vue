<template>
  <audio
    ref="audioRef"
    :src="attachImageUrl(songUrl)"
    controls
    preload="auto"
    @canplay="handleCanPlay"
    @timeupdate="handleTimeUpdate"
    @ended="handleEnded"
  />
</template>

<script setup lang="ts">
import { computed, ref, watch } from "vue";
import { useStore } from "vuex";
import { HttpManager } from "@/api";

const store = useStore();
const audioRef = ref<HTMLAudioElement | null>(null);
const attachImageUrl = HttpManager.attachImageUrl;

const token = computed(() => store.getters.token);
const songUrl = computed(() => String(store.getters.songUrl ?? ""));
const isPlay = computed(() => Boolean(store.getters.isPlay));
const volume = computed(() => Number(store.getters.volume ?? 0));
const changeTime = computed(() => Number(store.getters.changeTime ?? 0));
const autoNext = computed(() => Boolean(store.getters.autoNext));

watch(isPlay, (playing) => {
  if (!audioRef.value) return;
  if (playing) {
    void audioRef.value.play();
  } else {
    audioRef.value.pause();
  }
});

watch(changeTime, (time) => {
  if (audioRef.value) audioRef.value.currentTime = time;
});

watch(volume, (value) => {
  if (audioRef.value) audioRef.value.volume = value;
});

watch(token, () => {
  audioRef.value?.pause();
});

function handleCanPlay() {
  if (!audioRef.value) return;
  store.commit("setDuration", audioRef.value.duration);
  void audioRef.value.play();
  store.commit("setIsPlay", true);
}

function handleTimeUpdate() {
  if (audioRef.value) store.commit("setCurTime", audioRef.value.currentTime);
}

function handleEnded() {
  store.commit("setIsPlay", false);
  store.commit("setCurTime", 0);
  store.commit("setAutoNext", !autoNext.value);
}
</script>

<style scoped>
audio {
  display: none;
}
</style>
