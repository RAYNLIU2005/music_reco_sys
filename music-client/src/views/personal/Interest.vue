<template>
  <div class="interest">
    <div class="tip">{{title}}</div>
    <el-checkbox-group v-model="checkedTags" :min="0" :max="6">
      <el-checkbox class="box-item" v-for="tag in tags" :key="tag" :label="tag" border>{{
        tag.name
      }}</el-checkbox>
    </el-checkbox-group>
    <div class="bottom">
      <div class="bottom-item" @click="goSkip()">跳过</div>
      <div class="bottom-item" @click="goNext()">下一步</div>
    </div>
  </div>
</template>

<script lang="ts">
import { defineComponent, reactive, getCurrentInstance, onMounted,ref,computed } from "vue";
import { useStore } from "vuex";
import mixin from "@/mixins/mixin";
import { HttpManager } from "@/api";
import { NavName, RouterName, SignInRules } from "@/enums";
import { SONGLISTSTYLE } from "@/enums";

export default defineComponent({
  components: {

  },
  setup() {
    const store = useStore();
    const { proxy } = getCurrentInstance();
    const { routerManager, changeIndex } = mixin();

    const userTags = ref('')
    const checkedTags = ref([])
    const tags = ref([])
    const type = ref(0)
    const title = ref('选择喜爱的歌手')
    const songStyle = ref(SONGLISTSTYLE); 
    const userId = computed(() => store.getters.userId);

    // 登录用户名密码
    const registerForm = reactive({
      username: "",
      password: "",
    });

    async function goSkip() {
      if(userTags.value == '' || userTags.value == null) {
        changeIndex(NavName.Home);
        routerManager(RouterName.Home, { path: RouterName.Home });
        proxy.$store.commit("setShowPaly", true);
        proxy.$store.commit("setShowNav", true);
      } else {
        const params = new URLSearchParams();
        params.append("id", userId.value);
        params.append("tags", userTags.value);
        (await HttpManager.updateTags(params)) as ResponseBody;

        changeIndex(NavName.Home);
        routerManager(RouterName.Home, { path: RouterName.Home });
        proxy.$store.commit("setShowPaly", true);
        proxy.$store.commit("setShowNav", true);
      }

    }
    async function goNext() {
      // 给用户设置标签
      userTags.value = '';
      for (let item of checkedTags.value) {
          userTags.value += item.name+',';
      }
      if(type.value == 0) {
        type.value = 1;
        title.value = '选择喜爱的音乐类型'
        tags.value = songStyle.value;
      } else {
        const params = new URLSearchParams();
        params.append("id", userId.value);
        params.append("tags", userTags.value);
        (await HttpManager.updateTags(params)) as ResponseBody;

        changeIndex(NavName.Home);
        routerManager(RouterName.Home, { path: RouterName.Home });
        proxy.$store.commit("setShowPaly", true);
        proxy.$store.commit("setShowNav", true);
      }
    }

    try {
      getAllSinger();
    } catch (error) {
      console.error(error);
    }

    // 获取所有的歌手
    async function getAllSinger() {
      tags.value = ((await HttpManager.getAllSinger()) as ResponseBody).data;
    }


    return {
      registerForm,
      SignInRules,
      checkedTags,
      tags,
      goSkip,
      goNext,
      title,
    };
  },
});
</script>

<style lang="scss">
@import "@/assets/css/sign.scss";
.interest{
    margin: 0 20% 390px 18%;
}
.tip{
  margin: 1rem 15%;
}
.bottom{
  display: flex;
  margin: 2rem 8%;
}
.box-item{
  margin: 0.8rem 0.5rem;
  width: auto;
}
.bottom-item {
    box-shadow: $box-shadow;
    box-sizing: border-box;
    margin: 2rem 2rem;
    width: 100px;
    text-align: center;
    padding: 4px;
}
</style>
