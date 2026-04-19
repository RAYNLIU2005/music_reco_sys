<template>
  <yin-login-logo></yin-login-logo>
  <div class="sign">
    <div class="sign-head">
      <span>鐢ㄦ埛娉ㄥ唽</span>
    </div>
    <el-form ref="signUpForm" label-width="70px" status-icon :model="registerForm" :rules="SignUpRules">
      <el-form-item prop="username" label="鐢ㄦ埛鍚?">
        <el-input v-model="registerForm.username" placeholder="鐢ㄦ埛鍚?"></el-input>
      </el-form-item>
      <el-form-item prop="password" label="瀵嗙爜">
        <el-input type="password" placeholder="瀵嗙爜" v-model="registerForm.password"></el-input>
      </el-form-item>
      <el-form-item prop="sex" label="鎬у埆">
        <el-radio-group v-model="registerForm.sex">
          <el-radio :label="0">濂? </el-radio>
          <el-radio :label="1">鐢? </el-radio>
          <el-radio :label="2">淇濆瘑</el-radio>
        </el-radio-group>
      </el-form-item>
      <el-form-item prop="phoneNum" label="鎵嬫満">
        <el-input placeholder="鎵嬫満" v-model="registerForm.phoneNum"></el-input>
      </el-form-item>
      <el-form-item prop="email" label="閭">
        <el-input v-model="registerForm.email" placeholder="閭"></el-input>
      </el-form-item>
      <el-form-item prop="birth" label="鐢熸棩">
        <el-date-picker type="date" placeholder="閫夋嫨鏃ユ湡" v-model="registerForm.birth" style="width: 100%"></el-date-picker>
      </el-form-item>
      <el-form-item prop="introduction" label="绛惧悕">
        <el-input type="textarea" placeholder="绛惧悕" v-model="registerForm.introduction"></el-input>
      </el-form-item>
      <el-form-item prop="location" label="鍦板尯">
        <el-select v-model="registerForm.location" placeholder="鍦板尯" style="width: 100%">
          <el-option v-for="item in AREA" :key="item.value" :label="item.label" :value="item.value"></el-option>
        </el-select>
      </el-form-item>
      <el-form-item class="sign-btn">
        <el-button @click="goBack()">鐧诲綍</el-button>
        <el-button type="primary" @click="handleSignUp">纭畾</el-button>
      </el-form-item>
    </el-form>
  </div>
</template>

<script lang="ts">
import { defineComponent, reactive, getCurrentInstance } from "vue";
import mixin from "@/mixins/mixin";
import YinLoginLogo from "@/components/layouts/YinLoginLogo.vue";
import { HttpManager } from "@/api";
import { getBirth } from "@/utils";
import { AREA, RouterName, NavName, SignUpRules } from "@/enums";

export default defineComponent({
  components: {
    YinLoginLogo,
  },
  setup() {
    const { proxy } = getCurrentInstance()!;
    const { routerManager, changeIndex, goBack } = mixin();

    const registerForm = reactive({
      username: "",
      password: "",
      sex: "",
      phoneNum: "",
      email: "",
      birth: new Date(),
      introduction: "",
      location: "",
    });

    async function handleSignUp() {
      let canRun = true;
      (proxy.$refs["signUpForm"] as any).validate((valid: boolean) => {
        if (!valid) return (canRun = false);
      });
      if (!canRun) return;

      const params = new URLSearchParams();
      params.append("username", registerForm.username);
      params.append("password", registerForm.password);
      params.append("sex", registerForm.sex);
      params.append("phone_num", registerForm.phoneNum);
      params.append("email", registerForm.email);
      params.append("birth", getBirth(registerForm.birth));
      params.append("introduction", registerForm.introduction);
      params.append("location", registerForm.location);

      try {
        const result = (await HttpManager.SignUp(params)) as ResponseBody;
        (proxy as any).$message({
          message: result.message,
          type: result.type,
        });

        if (result.success) {
          changeIndex(NavName.SignIn);
          routerManager(RouterName.SignIn, { path: RouterName.SignIn });
        }
      } catch (error) {
        console.error(error);
      }
    }

    return {
      SignUpRules,
      AREA,
      registerForm,
      handleSignUp,
      goBack,
    };
  },
});
</script>

<style lang="scss" scoped>
@import "@/assets/css/sign.scss";
</style>
