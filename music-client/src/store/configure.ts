export default {
  state: {
    token: false, // 用户是否登录
    showAside: false, // 是否显示侧边栏
    searchWord: "", // 搜索关键词
    activeNavName: "", // 导航栏名称
    showPlay: true, // 是否显示播放组件
    showNav: true, // 是否显示顶部导航
    chooseTags: false, // 是否选择过标签
  },
  getters: {
    token: (state) => state.token,
    activeNavName: (state) => state.activeNavName,
    showAside: (state) => state.showAside,
    searchWord: (state) => state.searchWord,
    showPlay: (state) => state.showPlay,
    showNav: (state) => state.showNav,
    chooseTags: (state) => state.chooseTags,
  },
  mutations: {
    setToken: (state, token) => {
      state.token = token;
    },
    setActiveNavName: (state, activeNavName) => {
      state.activeNavName = activeNavName;
    },
    setShowAside: (state, showAside) => {
      state.showAside = showAside;
    },
    setSearchWord: (state, searchWord) => {
      state.searchWord = searchWord;
    },
    setShowPaly: (state, showPlay) => {
      state.showPlay = showPlay;
    },
    setShowNav: (state, showNav) => {
      state.showNav = showNav;
    },
    setChooseTags: (state, chooseTags) => {
      state.chooseTags = chooseTags;
    },
  },
};
