# ---------- 选项屏（v2 · 实测文本高度动态排布） ----------
# 排布口径（虚拟画布高 1080，宽 1920–2520 / 6:9 竖屏 1080×1620）：
#   1. 先按按钮内容宽度实测每条文案换行后的渲染高度，再给按钮分配显式 ysize，
#      不再用固定 vbox spacing + 固定 ypos 假设单行高度；
#   2. 最大宽度 720（窄于「屏宽 - 两侧安全边距」），文案在内容宽内逐字换行，
#      多行展开不截断、不省略；纵向最小间距 14；
#   3. 选项块安全带由核心层 fw_choice_band() 实算（横屏落在对白框上方，竖屏
#      独占一席）；一屏放不下时进纵向 viewport 滚动（拖拽 / 滚轮均可），不做分页；
#   4. zorder 10：高于对白窗 / 工具栏（默认 1），低于 confirm(110) / notify(120)。

init python:

    def fv_choice_layout(items):
        """实测每条选项文案在限定宽度内换行后的渲染高度，返回布局表。

        安全带 / 边距 / 最大宽走核心层 fw_choice_band()，本函数只做文案实测高度。
        口径：字号 26、行间距 6、按钮 xpadding 24 / ypadding 10；
        内容宽 = 按钮宽 - 2*xpadding。
        """
        band = fw_choice_band()
        max_w = band["max_w"]
        text_size = 26
        line_spacing = 6
        xpad = 24
        ypad = 10
        gap = band["gap"]
        content_w = max_w - 2 * xpad

        rows = []
        total_h = 0
        for caption, action, kw in items:
            t = Text(
                caption,
                size=text_size,
                line_spacing=line_spacing,
                kerning=1.0,
                font=gui.text_font,
            )
            _tw, th = t.size(content_w, 4096)
            # 底板 Frame 14px 切片余量 + 4px 安全间隙，避免实测行高超出固定 ysize 侵入下行。
            btn_h = th + 2 * ypad + 4
            rows.append({
                "caption": caption,
                "action": action,
                "kw": kw,
                "btn_h": btn_h,
                "content_w": content_w,
            })
            total_h += btn_h

        band_top = band["band_top"]
        band_h = band["band_h"]
        need_h = total_h + gap * max(0, len(rows) - 1)
        return {
            "rows": rows,
            "max_w": max_w,
            "content_w": content_w,
            "band_top": band_top,
            "band_h": band_h,
            "gap": gap,
            "overflow": need_h > band_h,
            "total_h": total_h,
            "need_h": need_h,
        }


style fv_choice_btn is button:
    background Frame("gui/button/idle_background.png", 14, 14, 14, 14)
    hover_background Frame("gui/button/hover_background.png", 14, 14, 14, 14)
    selected_background Frame("gui/button/pressed_background.png", 14, 14, 14, 14)
    insensitive_background Frame("gui/button/pressed_background.png", 14, 14, 14, 14)
    xpadding 24
    ypadding 10

style fv_choice_btn_text is button_text:
    font gui.text_font
    size 26
    kerning 1.0
    line_spacing 6
    textalign 0.5
    xalign 0.5
    color FV_PAPER_INK
    hover_color FV_PAPER_HI
    selected_color FV_PAPER_HI
    insensitive_color "#8D7A68"


screen choice(items):
    zorder 10

    $ _cl = fv_choice_layout(items)
    $ store._cl_rows_log = (getattr(store, "_cl_rows_log", None) or []) + [[(r["caption"], r["btn_h"]) for r in _cl["rows"]]]
    $ store._cl_debug = {"max_w": _cl["max_w"], "content_w": _cl["content_w"], "band_top": _cl["band_top"], "band_h": _cl["band_h"], "gap": _cl["gap"], "overflow": _cl["overflow"], "total_h": _cl["total_h"], "need_h": _cl["need_h"], "rows": [{"caption": r["caption"], "btn_h": r["btn_h"]} for r in _cl["rows"]]}
    vbox:
        spacing _cl["gap"]
        xalign 0.5
        # 注：本工程 vbox 继承样式带垂直居中锚点，原先的 `ypos band_top` 会把
        # 选项盒整体推出可视区（裸背景帧）；改为顶对齐堆叠，按钮落在安全带上沿。
        yanchor 0.0

        for i, row in enumerate(_cl["rows"]):
            textbutton row["caption"]:
                action row["action"]
                style "fv_choice_btn"
                text_style "fv_choice_btn_text"
                xsize _cl["max_w"]
                text_size 26
                text_xalign 0.5
                at (store.fv_flat(0.0) if fv_qa_anim_bypass() else fv_row_in(fv_stagger(i))), fv_nudge(12)
