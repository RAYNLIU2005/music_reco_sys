import { openBlock as _openBlock, createElementBlock as _createElementBlock, createCommentVNode as _createCommentVNode } from "vue"

const _hoisted_1 = ["src"]

export function render(_ctx: any,_cache: any,$props: any,$setup: any,$data: any,$options: any) {
  return (_ctx.url)
    ? (_openBlock(), _createElementBlock("audio", {
        key: 0,
        controls: "controls",
        preload: "true",
        ref: _ctx.player,
        src: _ctx.attachImageUrl(_ctx.url),
        onCanplay: _cache[0] || (_cache[0] = 
//@ts-ignore
(...args) => (_ctx.startPlay && _ctx.startPlay(...args))),
        onEnded: _cache[1] || (_cache[1] = 
//@ts-ignore
(...args) => (_ctx.ended && _ctx.ended(...args)))
      }, null, 40, _hoisted_1))
    : _createCommentVNode("", true)
}