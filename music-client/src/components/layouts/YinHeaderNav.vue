<template>
  <ul class="yin-header-nav">
    <li :class="{ active: item.name === activeName }" v-for="item in styleList" :key="item.path" @click="handleChangeView(item)">
      {{ item.name }}
    </li>
  </ul>
</template>

<script lang="ts">
import { defineComponent, getCurrentInstance } from "vue";
import type { PropType } from "vue";
import type { NavItem } from "@/types/view-models";

export default defineComponent({
  props: {
    styleList: {
      type: Array as PropType<NavItem[]>,
      default: () => [],
    },
    activeName: String,
  },
  emits: ["click"],
  setup() {
    const { proxy } = getCurrentInstance()!;

    function handleChangeView(item: NavItem) {
      proxy.$store.commit("setShowPaly", true);
      proxy.$emit("click", item.path ?? item.type, item.name);
    }
    return {
      handleChangeView,
    };
  },
});
</script>

<style lang="scss" scoped>
@import "@/assets/css/var.scss";

li {
  margin: $header-nav-margin;
  padding: $header-nav-padding;
  line-height: 3.3rem;
  color: $color-grey;
  border-bottom: none;
  cursor: pointer;
}

li.active {
  color: $color-black;
  font-weight: 600;
  border-bottom: 3px solid $color-red;
}
</style>
