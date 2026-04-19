import { defineComponent as _defineComponent } from 'vue'
import { unref as _unref, createVNode as _createVNode, resolveComponent as _resolveComponent, withCtx as _withCtx, createElementVNode as _createElementVNode, toDisplayString as _toDisplayString, Fragment as _Fragment, openBlock as _openBlock, createElementBlock as _createElementBlock, pushScopeId as _pushScopeId, popScopeId as _popScopeId } from "vue"

const _withScopeId = n => (_pushScopeId("data-v-b58d746e"),n=n(),_popScopeId(),n)
const _hoisted_1 = { class: "card-content" }
const _hoisted_2 = { class: "card-left" }
const _hoisted_3 = { class: "card-right" }
const _hoisted_4 = { class: "card-num" }
const _hoisted_5 = /*#__PURE__*/ _withScopeId(() => /*#__PURE__*/_createElementVNode("div", null, "用户总数", -1))
const _hoisted_6 = { class: "card-content" }
const _hoisted_7 = { class: "card-left" }
const _hoisted_8 = { class: "card-right" }
const _hoisted_9 = { class: "card-num" }
const _hoisted_10 = /*#__PURE__*/ _withScopeId(() => /*#__PURE__*/_createElementVNode("div", null, "歌曲总数", -1))
const _hoisted_11 = { class: "card-content" }
const _hoisted_12 = { class: "card-left" }
const _hoisted_13 = { class: "card-right" }
const _hoisted_14 = { class: "card-num" }
const _hoisted_15 = /*#__PURE__*/ _withScopeId(() => /*#__PURE__*/_createElementVNode("div", null, "歌手数量", -1))
const _hoisted_16 = { class: "card-content" }
const _hoisted_17 = { class: "card-left" }
const _hoisted_18 = { class: "card-right" }
const _hoisted_19 = { class: "card-num" }
const _hoisted_20 = /*#__PURE__*/ _withScopeId(() => /*#__PURE__*/_createElementVNode("div", null, "歌单数量", -1))
const _hoisted_21 = /*#__PURE__*/ _withScopeId(() => /*#__PURE__*/_createElementVNode("h3", null, "用户性别比例", -1))
const _hoisted_22 = /*#__PURE__*/ _withScopeId(() => /*#__PURE__*/_createElementVNode("h3", null, "歌曲类型", -1))
const _hoisted_23 = /*#__PURE__*/ _withScopeId(() => /*#__PURE__*/_createElementVNode("h3", null, "歌手性别比例", -1))
const _hoisted_24 = /*#__PURE__*/ _withScopeId(() => /*#__PURE__*/_createElementVNode("h3", null, "歌手国籍", -1))

import { ref, reactive } from "vue";
import * as echarts from "echarts";
import { Mic, Document, User, Headset } from "@element-plus/icons-vue";
import { HttpManager } from "@/api/index";

// const { proxy } = getCurrentInstance();

export default /*#__PURE__*/_defineComponent({
  setup(__props) {

// import { ref, reactive, getCurrentInstance } from "vue";
const userCount = ref(0);
const songCount = ref(0);
const singerCount = ref(0);
const songListCount = ref(0);
const userSex = reactive({
  series: [
    {
      type: "pie",
      data: [
        {
          value: 0,
          name: "男",
        },
        {
          value: 0,
          name: "女",
        },
      ],
    },
  ],
});
const songStyle = reactive({
  xAxis: {
    type: "category",
    data: ["华语", "粤语", "欧美", "日韩", "BGM", "轻音乐", "乐器"],
  },
  yAxis: {
    type: "value",
  },
  series: [
    {
      data: [0, 0, 0, 0, 0, 0, 0],
      type: "bar",
      barWidth: "20%",
    },
  ],
});
const singerSex = reactive({
  series: [
    {
      type: "pie",
      data: [
        {
          value: 0,
          name: "男",
        },
        {
          value: 0,
          name: "女",
        },
      ],
    },
  ],
});
const country = reactive({
  xAxis: {
    type: "category",
    data: [
      "中国",
      "韩国",
      "意大利",
      "新加坡",
      "美国",
      // "马来西亚",
      "西班牙",
      "日本",
    ],
  },
  yAxis: {
    type: "value",
  },
  series: [
    {
      data: [0, 0, 0, 0, 0, 0, 0, 0],
      type: "bar",
      barWidth: "20%",
    },
  ],
});

function setSex(sex, arr) {
  let value = 0;
  const name = sex === 0 ? "男" : "女";
  for (let item of arr) {
    if (sex === item.sex) {
      value++;
    }
  }
  return { value, name };
}
HttpManager.getAllUser().then((res) => {
  const result = res as ResponseBody;
  userCount.value = result.data.length;
  userSex.series[0].data.push(setSex(0, result.data));
  userSex.series[0].data.push(setSex(1, result.data));

  // const userSexChart = echarts.init(proxy.$refs.userSex);
  const userSexChart = echarts.init(document.getElementById("userSex"));
  userSexChart.setOption(userSex);
});

HttpManager.getAllSong().then((res) => {
  songCount.value = (res as ResponseBody).data.length;
});
HttpManager.getSongList().then((res) => {
  const result = res as ResponseBody;
  songListCount.value = result.data.length;
  for (let item of result.data) {
    for (let i = 0; i < songStyle.xAxis.data.length; i++) {
      if (item.style.includes(songStyle.xAxis.data[i])) {
        songStyle.series[0].data[i]++;
      }
    }
  }
  // const songStyleChart = echarts.init(proxy.$refs.songStyle);
  const songStyleChart = echarts.init(document.getElementById("songStyle"));
  songStyleChart.setOption(songStyle);
});

HttpManager.getAllSinger().then((res) => {
  const result = res as ResponseBody;
  singerCount.value = result.data.length;
  singerSex.series[0].data.push(setSex(0, result.data));
  singerSex.series[0].data.push(setSex(1, result.data));
  const singerSexChart = echarts.init(document.getElementById("singerSex"));
  singerSexChart.setOption(singerSex);

  for (let item of result.data) {
    for (let i = 0; i < country.xAxis.data.length; i++) {
      if (item.location.includes(country.xAxis.data[i])) {
        country.series[0].data[i]++;
      }
    }
  }
  const countryChart = echarts.init(document.getElementById("country"));
  countryChart.setOption(country);
});

return (_ctx: any,_cache: any) => {
  const _component_el_icon = _resolveComponent("el-icon")!
  const _component_el_card = _resolveComponent("el-card")!
  const _component_el_col = _resolveComponent("el-col")!
  const _component_el_row = _resolveComponent("el-row")!

  return (_openBlock(), _createElementBlock(_Fragment, null, [
    _createVNode(_component_el_row, { gutter: 20 }, {
      default: _withCtx(() => [
        _createVNode(_component_el_col, { span: 6 }, {
          default: _withCtx(() => [
            _createVNode(_component_el_card, {
              shadow: "hover",
              "body-style": { padding: '0px' }
            }, {
              default: _withCtx(() => [
                _createElementVNode("div", _hoisted_1, [
                  _createElementVNode("div", _hoisted_2, [
                    _createVNode(_component_el_icon, null, {
                      default: _withCtx(() => [
                        _createVNode(_unref(User))
                      ]),
                      _: 1
                    })
                  ]),
                  _createElementVNode("div", _hoisted_3, [
                    _createElementVNode("div", _hoisted_4, _toDisplayString(userCount.value), 1),
                    _hoisted_5
                  ])
                ])
              ]),
              _: 1
            })
          ]),
          _: 1
        }),
        _createVNode(_component_el_col, { span: 6 }, {
          default: _withCtx(() => [
            _createVNode(_component_el_card, {
              shadow: "hover",
              "body-style": { padding: '0px' }
            }, {
              default: _withCtx(() => [
                _createElementVNode("div", _hoisted_6, [
                  _createElementVNode("div", _hoisted_7, [
                    _createVNode(_component_el_icon, null, {
                      default: _withCtx(() => [
                        _createVNode(_unref(Headset))
                      ]),
                      _: 1
                    })
                  ]),
                  _createElementVNode("div", _hoisted_8, [
                    _createElementVNode("div", _hoisted_9, _toDisplayString(songCount.value), 1),
                    _hoisted_10
                  ])
                ])
              ]),
              _: 1
            })
          ]),
          _: 1
        }),
        _createVNode(_component_el_col, { span: 6 }, {
          default: _withCtx(() => [
            _createVNode(_component_el_card, {
              shadow: "hover",
              "body-style": { padding: '0px' }
            }, {
              default: _withCtx(() => [
                _createElementVNode("div", _hoisted_11, [
                  _createElementVNode("div", _hoisted_12, [
                    _createVNode(_component_el_icon, null, {
                      default: _withCtx(() => [
                        _createVNode(_unref(Mic))
                      ]),
                      _: 1
                    })
                  ]),
                  _createElementVNode("div", _hoisted_13, [
                    _createElementVNode("div", _hoisted_14, _toDisplayString(singerCount.value), 1),
                    _hoisted_15
                  ])
                ])
              ]),
              _: 1
            })
          ]),
          _: 1
        }),
        _createVNode(_component_el_col, { span: 6 }, {
          default: _withCtx(() => [
            _createVNode(_component_el_card, {
              shadow: "hover",
              "body-style": { padding: '0px' }
            }, {
              default: _withCtx(() => [
                _createElementVNode("div", _hoisted_16, [
                  _createElementVNode("div", _hoisted_17, [
                    _createVNode(_component_el_icon, null, {
                      default: _withCtx(() => [
                        _createVNode(_unref(Document))
                      ]),
                      _: 1
                    })
                  ]),
                  _createElementVNode("div", _hoisted_18, [
                    _createElementVNode("div", _hoisted_19, _toDisplayString(songListCount.value), 1),
                    _hoisted_20
                  ])
                ])
              ]),
              _: 1
            })
          ]),
          _: 1
        })
      ]),
      _: 1
    }),
    _createVNode(_component_el_row, { gutter: 20 }, {
      default: _withCtx(() => [
        _createVNode(_component_el_col, { span: 12 }, {
          default: _withCtx(() => [
            _hoisted_21,
            _createVNode(_component_el_card, {
              class: "cav-info",
              shadow: "hover",
              "body-style": { padding: '0px' },
              id: "userSex"
            })
          ]),
          _: 1
        }),
        _createVNode(_component_el_col, { span: 12 }, {
          default: _withCtx(() => [
            _hoisted_22,
            _createVNode(_component_el_card, {
              class: "cav-info",
              shadow: "hover",
              "body-style": { padding: '0px' },
              id: "songStyle"
            })
          ]),
          _: 1
        })
      ]),
      _: 1
    }),
    _createVNode(_component_el_row, { gutter: 20 }, {
      default: _withCtx(() => [
        _createVNode(_component_el_col, { span: 12 }, {
          default: _withCtx(() => [
            _hoisted_23,
            _createVNode(_component_el_card, {
              class: "cav-info",
              shadow: "hover",
              "body-style": { padding: '0px' },
              id: "singerSex"
            })
          ]),
          _: 1
        }),
        _createVNode(_component_el_col, { span: 12 }, {
          default: _withCtx(() => [
            _hoisted_24,
            _createVNode(_component_el_card, {
              class: "cav-info",
              shadow: "hover",
              "body-style": { padding: '0px' },
              id: "country"
            })
          ]),
          _: 1
        })
      ]),
      _: 1
    })
  ], 64))
}
}

})