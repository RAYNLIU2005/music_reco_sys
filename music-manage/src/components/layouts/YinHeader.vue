import { resolveComponent as _resolveComponent, createVNode as _createVNode, withCtx as _withCtx, openBlock as _openBlock, createBlock as _createBlock, createCommentVNode as _createCommentVNode, createElementVNode as _createElementVNode, toDisplayString as _toDisplayString, createTextVNode as _createTextVNode, createElementBlock as _createElementBlock, pushScopeId as _pushScopeId, popScopeId as _popScopeId } from "vue"

const _withScopeId = n => (_pushScopeId("data-v-138cb493"),n=n(),_popScopeId(),n)
const _hoisted_1 = { class: "header" }
const _hoisted_2 = { class: "logo" }
const _hoisted_3 = { class: "header-right" }
const _hoisted_4 = { class: "header-user-con" }
const _hoisted_5 = { class: "user-avator" }
const _hoisted_6 = ["src"]
const _hoisted_7 = { class: "el-dropdown-link" }
const _hoisted_8 = /*#__PURE__*/ _withScopeId(() => /*#__PURE__*/_createElementVNode("i", { class: "el-icon-caret-bottom" }, null, -1))
const _hoisted_9 = /*#__PURE__*/_createTextVNode("退出登录")

export function render(_ctx: any,_cache: any,$props: any,$setup: any,$data: any,$options: any) {
  const _component_expand = _resolveComponent("expand")!
  const _component_el_icon = _resolveComponent("el-icon")!
  const _component_fold = _resolveComponent("fold")!
  const _component_el_dropdown_item = _resolveComponent("el-dropdown-item")!
  const _component_el_dropdown_menu = _resolveComponent("el-dropdown-menu")!
  const _component_el_dropdown = _resolveComponent("el-dropdown")!

  return (_openBlock(), _createElementBlock("div", _hoisted_1, [
    _createElementVNode("div", {
      class: "collapse-btn",
      onClick: _cache[0] || (_cache[0] = 
//@ts-ignore
(...args) => (_ctx.collapseChage && _ctx.collapseChage(...args)))
    }, [
      (!_ctx.collapse)
        ? (_openBlock(), _createBlock(_component_el_icon, { key: 0 }, {
            default: _withCtx(() => [
              _createVNode(_component_expand)
            ]),
            _: 1
          }))
        : (_openBlock(), _createBlock(_component_el_icon, { key: 1 }, {
            default: _withCtx(() => [
              _createVNode(_component_fold)
            ]),
            _: 1
          }))
    ]),
    _createElementVNode("div", _hoisted_2, _toDisplayString(_ctx.nusicName), 1),
    _createElementVNode("div", _hoisted_3, [
      _createElementVNode("div", _hoisted_4, [
        _createElementVNode("div", _hoisted_5, [
          _createElementVNode("img", {
            src: _ctx.attachImageUrl(_ctx.userPic)
          }, null, 8, _hoisted_6)
        ]),
        _createVNode(_component_el_dropdown, {
          class: "user-name",
          trigger: "click",
          onCommand: _ctx.handleCommand
        }, {
          dropdown: _withCtx(() => [
            _createVNode(_component_el_dropdown_menu, null, {
              default: _withCtx(() => [
                _createVNode(_component_el_dropdown_item, { command: "loginout" }, {
                  default: _withCtx(() => [
                    _hoisted_9
                  ]),
                  _: 1
                })
              ]),
              _: 1
            })
          ]),
          default: _withCtx(() => [
            _createElementVNode("span", _hoisted_7, [
              _createTextVNode(_toDisplayString(_ctx.username) + " ", 1),
              _hoisted_8
            ])
          ]),
          _: 1
        }, 8, ["onCommand"])
      ])
    ])
  ]))
}