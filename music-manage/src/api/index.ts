import { get, post, deletes, getBaseURL } from "./request";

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
  getLoginStatus: (params) => post(`admin/login/status`, params),

  getAllUser: () => get(`user`),
  getUserOfId: (id) => get(`user/detail?id=${id}`),
  setUser: (params) => post(`user/add`, params),
  updateUserMsg: (params) => post(`user/update`, params),
  deleteUser: (id) => get(`user/delete?id=${id}`),

  getCollectionOfUser: (userId) => get(`collection/detail?userId=${userId}`),
  deleteCollection: (userId, songId) => deletes(`collection/delete?userId=${userId}&&songId=${songId}`),

  getCommentOfSongId: (songId) => get(`comment/song/detail?songId=${songId}`),
  getCommentOfSongListId: (songListId) => get(`comment/songList/detail?songListId=${songListId}`),
  deleteComment: (id) => get(`comment/delete?id=${id}`),

  getAllSinger: () => get(`singer`),
  setSinger: (params) => post(`singer/add`, params),
  updateSingerMsg: (params) => post(`singer/update`, params),
  deleteSinger: (id) => get(`singer/delete?id=${id}`),

  getAllSong: () => get(`song`),
  getSongOfSingerId: (id) => get(`song/singer/detail?singerId=${id}`),
  getSongOfId: (id) => get(`song/detail?id=${id}`),
  getSongOfSingerName: (id) => get(`song/singerName/detail?name=${id}`),
  updateSongMsg: (params) => post(`song/update`, params),
  updateSongUrl: (id) => `${getBaseURL()}/song/url/update?id=${id}`,
  updateSongImg: (id) => `${getBaseURL()}/song/img/update?id=${id}`,
  deleteSong: (id) => get(`song/delete?id=${id}`),

  setSongList: (params) => post(`songList/add`, params),
  getSongList: () => get(`songList`),
  updateSongListMsg: (params) => post(`songList/update`, params),
  deleteSongList: (id) => get(`songList/delete?id=${id}`),

  setListSong: (params) => post(`listSong/add`, params),
  getListSongOfSongId: (songListId) => get(`listSong/detail?songListId=${songListId}`),
  deleteListSong: (songId) => get(`listSong/delete?songId=${songId}`),
};

export { HttpManager };
