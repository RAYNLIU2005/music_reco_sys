import { defineComponent as _defineComponent } from 'vue'
import { unref as _unref, createVNode as _createVNode, resolveComponent as _resolveComponent, withCtx as _withCtx, createElementVNode as _createElementVNode, openBlock as _openBlock, createElementBlock as _createElementBlock, pushScopeId as _pushScopeId, popScopeId as _popScopeId } from "vue"

const _withScopeId = n => (_pushScopeId("data-v-201f5429"),n=n(),_popScopeId(),n)
const _hoisted_1 = { class: "sidebar" }
const _hoisted_2 = /*#__PURE__*/ _withScopeId(() => /*#__PURE__*/_createElementVNode("span", null, "系统首页", -1))
const _hoisted_3 = /*#__PURE__*/ _withScopeId(() => /*#__PURE__*/_createElementVNode("span", null, "用户管理", -1))
const _hoisted_4 = /*#__PURE__*/ _withScopeId(() => /*#__PURE__*/_createElementVNode("span", null, "歌手管理", -1))
const _hoisted_5 = /*#__PURE__*/ _withScopeId(() => /*#__PURE__*/_createElementVNode("span", null, "歌单管理", -1))

import { ref } from "vue";
import { PieChart, Mic, Document, User } from "@element-plus/icons-vue";
import emitter from "@/utils/emitter";


export default /*#__PURE__*/_defineComponent({
  setup(__props) {

const collapse = ref(false);
emitter.on("collapse", (msg) => {
  collapse.value = msg as boolean;
});

return (_ctx: any,_cache: any) => {
  const _component_el_icon = _resolveComponent("el-icon")!
  const _component_el_menu_item = _resolveComponent("el-menu-item")!
  const _component_el_menu = _resolveComponent("el-menu")!

  return (_openBlock(), _createElementBlock("div", _hoisted_1, [
    _createVNode(_component_el_menu, {
      class: "sidebar-el-menu",
      "background-color": "#ffffff",
      "active-text-color": "#30a4fc",
      "default-active": "2",
      router: "",
      collapse: collapse.value
    }, {
      default: _withCtx(() => [
        _createVNode(_component_el_menu_item, { index: "info" }, {
          default: _withCtx(() => [
            _createVNode(_component_el_icon, null, {
              default: _withCtx(() => [
                _createVNode(_unref(PieChart))
              ]),
              _: 1
            }),
            _hoisted_2
          ]),
          _: 1
        }),
        _createVNode(_component_el_menu_item, { index: "consumer" }, {
          default: _withCtx(() => [
            _createVNode(_component_el_icon, null, {
              default: _withCtx(() => [
                _createVNode(_unref(User))
              ]),
              _: 1
            }),
            _hoisted_3
          ]),
          _: 1
        }),
        _createVNode(_component_el_menu_item, { index: "singer" }, {
          default: _withCtx(() => [
            _createVNode(_component_el_icon, null, {
              default: _withCtx(() => [
                _createVNode(_unref(Mic))
              ]),
              _: 1
            }),
            _hoisted_4
          ]),
          _: 1
        }),
        _createVNode(_component_el_menu_item, { index: "songList" }, {
          default: _withCtx(() => [
            _createVNode(_component_el_icon, null, {
              default: _withCtx(() => [
                _createVNode(_unref(Document))
              ]),
              _: 1
            }),
            _hoisted_5
          ]),
          _: 1
        })
      ]),
      _: 1
    }, 8, ["collapse"])
  ]))
}
}

})