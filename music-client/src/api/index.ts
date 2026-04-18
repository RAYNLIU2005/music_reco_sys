import { get, post, deletes } from "./request";

const DEFAULT_BACKEND_ORIGIN =
  process.env.NODE_ASSET_HOST ||
  process.env.NODE_HOST ||
  (typeof window !== "undefined" ? window.location.origin : "http://localhost:8888");

function normalizeOrigin(url: string) {
  return url.replace(/\/+$/, "");
}

function attachAssetUrl(url: string) {
  return `${normalizeOrigin(DEFAULT_BACKEND_ORIGIN)}/${url.replace(/^\/+/, "")}`;
}

const HttpManager = {
  attachImageUrl: (url) => (url ? attachAssetUrl(url) : attachAssetUrl("/img/songListPic/1.jpg")),
  signIn: (params) => post(`user/login/status`, params),
  SignUp: (params) => post(`user/add`, params),
  deleteUser: (id) => get(`user/delete?id=${id}`),
  updateUserMsg: (params) => post(`user/update`, params),
  updateUserPassword: (params) => post(`user/updatePassword`, params),
  updateTags: (params) => post(`user/updateTags`, params),
  getUserOfId: (id) => get(`user/detail?id=${id}`),
  uploadUrl: (userId) => `${normalizeOrigin(DEFAULT_BACKEND_ORIGIN)}/user/avatar/update?id=${userId}`,

  getSongList: () => get("songList"),
  getRecommendSongList: (userId, size) => get(`/recommend/songList?userId=${userId}&size=${size}`),
  getSimilarSongList: (style, size) => get(`/songList/similarSongList?style=${style}&size=${size}`),
  getRankSongList: (size) => get(`/songList/rankSongList?size=${size}`),
  getSongListOfStyle: (style) => get(`songList/style/detail?style=${style}`),
  getSongListOfLikeTitle: (keywords) => get(`songList/likeTitle/detail?title=${keywords}`),
  getListSongOfSongId: (songListId) => get(`listSong/detail?songListId=${songListId}`),

  getAllSinger: () => get("singer"),
  getSingerOfSex: (sex) => get(`singer/sex/detail?sex=${sex}`),
  getRecommendSingerList: (userId, size) => get(`/recommend/singerList?userId=${userId}&size=${size}`),
  getRankSingerList: (size) => get(`/singer/rankSinger?size=${size}`),

  getCollectionOfUser: (userId) => get(`collection/detail?userId=${userId}`),
  setCollection: (params) => post(`collection/add`, params),
  deleteCollection: (userId, songId) => deletes(`collection/delete?userId=${userId}&&songId=${songId}`),
  isCollection: (params) => post(`collection/status`, params),

  setRank: (params) => post(`rankList/add`, params),
  getRankOfSongListId: (songListId) => get(`rankList?songListId=${songListId}`),
  getUserRank: (consumerId, songListId) => get(`/rankList/user?consumerId=${consumerId}&songListId=${songListId}`),

  setComment: (params) => post(`comment/add`, params),
  deleteComment: (id) => get(`comment/delete?id=${id}`),
  setSupport: (params) => post(`comment/like`, params),
  getAllComment: (type, id) => {
    let url = "";
    if (type === 1) {
      url = `comment/songList/detail?songListId=${id}`;
    } else if (type === 0) {
      url = `comment/song/detail?songId=${id}`;
    }
    return get(url);
  },

  getSong: () => get("song"),
  getSongOfId: (id) => get(`song/detail?id=${id}`),
  getRecommendSong: (userId, size) => get(`/recommend/song?userId=${userId}&size=${size}`),
  getUserSongAction: (userId, style, songId) => get(`/song/playAction?userId=${userId}&style=${style}&songId=${songId}`),
  getRankSong: (size) => get(`/song/rankSong?size=${size}`),
  getSongOfStyle: (style) => get(`song/style/detail?style=${style}`),
  getSongOfSingerId: (id) => get(`song/singer/detail?singerId=${id}`),
  getSongOfSingerName: (keywords) => get(`song/singerName/detail?name=${keywords}`),
  downloadMusic: (url) => get(url, { responseType: "blob" }),
};

export { HttpManager };
