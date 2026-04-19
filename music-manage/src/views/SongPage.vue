import { renderList as _renderList, Fragment as _Fragment, openBlock as _openBlock, createElementBlock as _createElementBlock, toDisplayString as _toDisplayString, createTextVNode as _createTextVNode, resolveComponent as _resolveComponent, withCtx as _withCtx, createBlock as _createBlock, createVNode as _createVNode, createElementVNode as _createElementVNode, pushScopeId as _pushScopeId, popScopeId as _popScopeId } from "vue"

const _withScopeId = n => (_pushScopeId("data-v-e4f49e14"),n=n(),_popScopeId(),n)
const _hoisted_1 = { class: "container" }
const _hoisted_2 = { class: "handle-box" }
const _hoisted_3 = /*#__PURE__*/_createTextVNode("批量删除")
const _hoisted_4 = /*#__PURE__*/_createTextVNode("添加歌曲")
const _hoisted_5 = { style: {"width":"80px","height":"80px","overflow":"hidden"} }
const _hoisted_6 = ["src"]
const _hoisted_7 = ["onClick"]
const _hoisted_8 = {
  class: "icon",
  "aria-hidden": "true"
}
const _hoisted_9 = ["xlink:href"]
const _hoisted_10 = { style: {"height":"100px","overflow":"scroll"} }
const _hoisted_11 = /*#__PURE__*/_createTextVNode("更新图片")
const _hoisted_12 = /*#__PURE__*/ _withScopeId(() => /*#__PURE__*/_createElementVNode("br", null, null, -1))
const _hoisted_13 = /*#__PURE__*/_createTextVNode("更新歌曲")
const _hoisted_14 = /*#__PURE__*/_createTextVNode("评论")
const _hoisted_15 = /*#__PURE__*/_createTextVNode("编辑")
const _hoisted_16 = /*#__PURE__*/_createTextVNode("删除")
const _hoisted_17 = /*#__PURE__*/ _withScopeId(() => /*#__PURE__*/_createElementVNode("input", {
  type: "file",
  name: "file"
}, null, -1))
const _hoisted_18 = { class: "dialog-footer" }
const _hoisted_19 = /*#__PURE__*/_createTextVNode("取 消")
const _hoisted_20 = /*#__PURE__*/_createTextVNode("确 定")
const _hoisted_21 = { class: "dialog-footer" }
const _hoisted_22 = /*#__PURE__*/_createTextVNode("取 消")
const _hoisted_23 = /*#__PURE__*/_createTextVNode("确 定")

export function render(_ctx: any,_cache: any,$props: any,$setup: any,$data: any,$options: any) {
  const _component_el_breadcrumb_item = _resolveComponent("el-breadcrumb-item")!
  const _component_el_breadcrumb = _resolveComponent("el-breadcrumb")!
  const _component_el_button = _resolveComponent("el-button")!
  const _component_el_input = _resolveComponent("el-input")!
  const _component_el_table_column = _resolveComponent("el-table-column")!
  const _component_el_upload = _resolveComponent("el-upload")!
  const _component_el_table = _resolveComponent("el-table")!
  const _component_el_pagination = _resolveComponent("el-pagination")!
  const _component_el_form_item = _resolveComponent("el-form-item")!
  const _component_el_form = _resolveComponent("el-form")!
  const _component_el_dialog = _resolveComponent("el-dialog")!
  const _component_yin_del_dialog = _resolveComponent("yin-del-dialog")!

  return (_openBlock(), _createElementBlock(_Fragment, null, [
    _createVNode(_component_el_breadcrumb, {
      class: "crumbs",
      separator: "/"
    }, {
      default: _withCtx(() => [
        (_openBlock(true), _createElementBlock(_Fragment, null, _renderList(_ctx.breadcrumbList, (item) => {
          return (_openBlock(), _createBlock(_component_el_breadcrumb_item, {
            key: item.name,
            to: { path: item.path, query: item.query }
          }, {
            default: _withCtx(() => [
              _createTextVNode(_toDisplayString(item.name), 1)
            ]),
            _: 2
          }, 1032, ["to"]))
        }), 128))
      ]),
      _: 1
    }),
    _createElementVNode("div", _hoisted_1, [
      _createElementVNode("div", _hoisted_2, [
        _createVNode(_component_el_button, { onClick: _ctx.deleteAll }, {
          default: _withCtx(() => [
            _hoisted_3
          ]),
          _: 1
        }, 8, ["onClick"]),
        _createVNode(_component_el_input, {
          modelValue: _ctx.searchWord,
          "onUpdate:modelValue": _cache[0] || (_cache[0] = ($event: any) => ((_ctx.searchWord) = $event)),
          placeholder: "筛选关键词"
        }, null, 8, ["modelValue"]),
        _createVNode(_component_el_button, {
          type: "primary",
          onClick: _cache[1] || (_cache[1] = ($event: any) => (_ctx.centerDialogVisible = true))
        }, {
          default: _withCtx(() => [
            _hoisted_4
          ]),
          _: 1
        })
      ]),
      _createVNode(_component_el_table, {
        height: "550px",
        border: "",
        size: "small",
        data: _ctx.data,
        onSelectionChange: _ctx.handleSelectionChange
      }, {
        default: _withCtx(() => [
          _createVNode(_component_el_table_column, {
            type: "selection",
            width: "40"
          }),
          _createVNode(_component_el_table_column, {
            label: "ID",
            prop: "id",
            width: "50",
            align: "center"
          }),
          _createVNode(_component_el_table_column, {
            label: "歌手图片",
            width: "110",
            align: "center"
          }, {
            default: _withCtx((scope) => [
              _createElementVNode("div", _hoisted_5, [
                _createElementVNode("img", {
                  src: _ctx.attachImageUrl(scope.row.pic),
                  style: {"width":"100%"}
                }, null, 8, _hoisted_6)
              ]),
              _createElementVNode("div", {
                class: "play",
                onClick: ($event: any) => (_ctx.setSongUrl(scope.row))
              }, [
                (_openBlock(), _createElementBlock("svg", _hoisted_8, [
                  _createElementVNode("use", {
                    "xlink:href": _ctx.toggle === scope.row.name ? _ctx.playIcon : _ctx.BOFANG
                  }, null, 8, _hoisted_9)
                ]))
              ], 8, _hoisted_7)
            ]),
            _: 1
          }),
          _createVNode(_component_el_table_column, {
            label: "歌名",
            prop: "name",
            width: "150"
          }),
          _createVNode(_component_el_table_column, {
            label: "专辑",
            prop: "introduction",
            width: "150"
          }),
          _createVNode(_component_el_table_column, {
            label: "歌词",
            align: "center"
          }, {
            default: _withCtx((scope) => [
              _createElementVNode("ul", _hoisted_10, [
                (_openBlock(true), _createElementBlock(_Fragment, null, _renderList(_ctx.parseLyric(scope.row.lyric), (item, index) => {
                  return (_openBlock(), _createElementBlock("li", { key: index }, _toDisplayString(item), 1))
                }), 128))
              ])
            ]),
            _: 1
          }),
          _createVNode(_component_el_table_column, {
            label: "资源更新",
            width: "120",
            align: "center"
          }, {
            default: _withCtx((scope) => [
              _createVNode(_component_el_upload, {
                action: _ctx.updateSongImg(scope.row.id),
                "show-file-list": false,
                "on-success": _ctx.handleImgSuccess,
                "before-upload": _ctx.beforeImgUpload
              }, {
                default: _withCtx(() => [
                  _createVNode(_component_el_button, null, {
                    default: _withCtx(() => [
                      _hoisted_11
                    ]),
                    _: 1
                  })
                ]),
                _: 2
              }, 1032, ["action", "on-success", "before-upload"]),
              _hoisted_12,
              _createVNode(_component_el_upload, {
                action: _ctx.updateSongUrl(scope.row.id),
                "show-file-list": false,
                "on-success": _ctx.handleSongSuccess,
                "before-upload": _ctx.beforeSongUpload
              }, {
                default: _withCtx(() => [
                  _createVNode(_component_el_button, null, {
                    default: _withCtx(() => [
                      _hoisted_13
                    ]),
                    _: 1
                  })
                ]),
                _: 2
              }, 1032, ["action", "on-success", "before-upload"])
            ]),
            _: 1
          }),
          _createVNode(_component_el_table_column, {
            label: "评论",
            width: "90",
            align: "center"
          }, {
            default: _withCtx((scope) => [
              _createVNode(_component_el_button, {
                onClick: ($event: any) => (_ctx.goCommentPage(scope.row.id))
              }, {
                default: _withCtx(() => [
                  _hoisted_14
                ]),
                _: 2
              }, 1032, ["onClick"])
            ]),
            _: 1
          }),
          _createVNode(_component_el_table_column, {
            label: "操作",
            width: "160",
            align: "center"
          }, {
            default: _withCtx((scope) => [
              _createVNode(_component_el_button, {
                onClick: ($event: any) => (_ctx.editRow(scope.row))
              }, {
                default: _withCtx(() => [
                  _hoisted_15
                ]),
                _: 2
              }, 1032, ["onClick"]),
              _createVNode(_component_el_button, {
                type: "danger",
                onClick: ($event: any) => (_ctx.deleteRow(scope.row.id))
              }, {
                default: _withCtx(() => [
                  _hoisted_16
                ]),
                _: 2
              }, 1032, ["onClick"])
            ]),
            _: 1
          })
        ]),
        _: 1
      }, 8, ["data", "onSelectionChange"]),
      _createVNode(_component_el_pagination, {
        class: "pagination",
        background: "",
        layout: "total, prev, pager, next",
        "current-page": _ctx.currentPage,
        "page-size": _ctx.pageSize,
        total: _ctx.tableData.length,
        onCurrentChange: _ctx.handleCurrentChange
      }, null, 8, ["current-page", "page-size", "total", "onCurrentChange"])
    ]),
    _createVNode(_component_el_dialog, {
      title: "添加歌曲",
      modelValue: _ctx.centerDialogVisible,
      "onUpdate:modelValue": _cache[6] || (_cache[6] = ($event: any) => ((_ctx.centerDialogVisible) = $event))
    }, {
      footer: _withCtx(() => [
        _createElementVNode("span", _hoisted_18, [
          _createVNode(_component_el_button, {
            onClick: _cache[5] || (_cache[5] = ($event: any) => (_ctx.centerDialogVisible = false))
          }, {
            default: _withCtx(() => [
              _hoisted_19
            ]),
            _: 1
          }),
          _createVNode(_component_el_button, {
            type: "primary",
            onClick: _ctx.addSong
          }, {
            default: _withCtx(() => [
              _hoisted_20
            ]),
            _: 1
          }, 8, ["onClick"])
        ])
      ]),
      default: _withCtx(() => [
        _createVNode(_component_el_form, {
          id: "add-song",
          "label-width": "120px",
          model: _ctx.registerForm
        }, {
          default: _withCtx(() => [
            _createVNode(_component_el_form_item, { label: "歌曲名" }, {
              default: _withCtx(() => [
                _createVNode(_component_el_input, {
                  type: "text",
                  name: "name",
                  modelValue: _ctx.registerForm.name,
                  "onUpdate:modelValue": _cache[2] || (_cache[2] = ($event: any) => ((_ctx.registerForm.name) = $event))
                }, null, 8, ["modelValue"])
              ]),
              _: 1
            }),
            _createVNode(_component_el_form_item, { label: "专辑" }, {
              default: _withCtx(() => [
                _createVNode(_component_el_input, {
                  type: "text",
                  name: "introduction",
                  modelValue: _ctx.registerForm.introduction,
                  "onUpdate:modelValue": _cache[3] || (_cache[3] = ($event: any) => ((_ctx.registerForm.introduction) = $event))
                }, null, 8, ["modelValue"])
              ]),
              _: 1
            }),
            _createVNode(_component_el_form_item, { label: "歌词" }, {
              default: _withCtx(() => [
                _createVNode(_component_el_input, {
                  type: "textarea",
                  name: "lyric",
                  modelValue: _ctx.registerForm.lyric,
                  "onUpdate:modelValue": _cache[4] || (_cache[4] = ($event: any) => ((_ctx.registerForm.lyric) = $event))
                }, null, 8, ["modelValue"])
              ]),
              _: 1
            }),
            _createVNode(_component_el_form_item, { label: "歌曲上传" }, {
              default: _withCtx(() => [
                _hoisted_17
              ]),
              _: 1
            })
          ]),
          _: 1
        }, 8, ["model"])
      ]),
      _: 1
    }, 8, ["modelValue"]),
    _createVNode(_component_el_dialog, {
      title: "编辑",
      modelValue: _ctx.editVisible,
      "onUpdate:modelValue": _cache[11] || (_cache[11] = ($event: any) => ((_ctx.editVisible) = $event))
    }, {
      footer: _withCtx(() => [
        _createElementVNode("span", _hoisted_21, [
          _createVNode(_component_el_button, {
            onClick: _cache[10] || (_cache[10] = ($event: any) => (_ctx.editVisible = false))
          }, {
            default: _withCtx(() => [
              _hoisted_22
            ]),
            _: 1
          }),
          _createVNode(_component_el_button, {
            type: "primary",
            onClick: _ctx.saveEdit
          }, {
            default: _withCtx(() => [
              _hoisted_23
            ]),
            _: 1
          }, 8, ["onClick"])
        ])
      ]),
      default: _withCtx(() => [
        _createVNode(_component_el_form, { model: _ctx.editForm }, {
          default: _withCtx(() => [
            _createVNode(_component_el_form_item, { label: "歌曲" }, {
              default: _withCtx(() => [
                _createVNode(_component_el_input, {
                  modelValue: _ctx.editForm.name,
                  "onUpdate:modelValue": _cache[7] || (_cache[7] = ($event: any) => ((_ctx.editForm.name) = $event))
                }, null, 8, ["modelValue"])
              ]),
              _: 1
            }),
            _createVNode(_component_el_form_item, { label: "简介" }, {
              default: _withCtx(() => [
                _createVNode(_component_el_input, {
                  modelValue: _ctx.editForm.introduction,
                  "onUpdate:modelValue": _cache[8] || (_cache[8] = ($event: any) => ((_ctx.editForm.introduction) = $event))
                }, null, 8, ["modelValue"])
              ]),
              _: 1
            }),
            _createVNode(_component_el_form_item, { label: "歌词" }, {
              default: _withCtx(() => [
                _createVNode(_component_el_input, {
                  type: "textarea",
                  modelValue: _ctx.editForm.lyric,
                  "onUpdate:modelValue": _cache[9] || (_cache[9] = ($event: any) => ((_ctx.editForm.lyric) = $event))
                }, null, 8, ["modelValue"])
              ]),
              _: 1
            })
          ]),
          _: 1
        }, 8, ["model"])
      ]),
      _: 1
    }, 8, ["modelValue"]),
    _createVNode(_component_yin_del_dialog, {
      delVisible: _ctx.delVisible,
      onConfirm: _ctx.confirm,
      onCancelRow: _cache[12] || (_cache[12] = ($event: any) => (_ctx.delVisible = $event))
    }, null, 8, ["delVisible", "onConfirm"])
  ], 64))
}