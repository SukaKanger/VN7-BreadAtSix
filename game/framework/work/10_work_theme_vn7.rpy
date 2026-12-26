# ============================================================================
#  VN7《六点开炉》· 本部主题皮肤覆盖（Theme6 / vn7 切片）
#  ----------------------------------------------------------------------------
#  母版框架默认挂 VN3 096 沙金皮肤；本文件在模块层之后重新指向本部切片：
#    - 分区板 / 纸卡 / 存档格  → vn7 panel / save_slot 系列
#    - 功能按钮 fv_btn          → vn7 button_primary 四态
#    - 选项按钮 fv_choice_btn   → vn7 choice 四态
#    - 滑条 / 滚动条            → vn7 aux 系列
#  配色令牌仍读 00_work_config.rpy，不在此改色值。
# ============================================================================

init offset = 5


# ---------- 别名切片重定向（覆盖 ui_theme.rpy 的 096 底板） ----------

image fv_slice_section = Frame("images/ui/vn7/panel.png", 40, 40, 40, 40)
image fv_slice_paper   = Frame("images/ui/vn7/panel.png", 40, 40, 40, 40)

image fv_card_dark       = Frame("images/ui/vn7/save_slot.png",       34, 34, 34, 34)
image fv_card_dark_hover = Frame("images/ui/vn7/save_slot_hover.png", 34, 34, 34, 34)
image fv_card_dark_select = Frame("images/ui/vn7/save_slot.png",      34, 34, 34, 34)


# ---------- 功能按钮：主按钮四态 ----------

style fv_btn is button:
    background Frame("images/ui/vn7/button_primary.png", 30, 30, 30, 30)
    hover_background Frame("images/ui/vn7/button_primary_hover.png", 30, 30, 30, 30)
    selected_background Frame("images/ui/vn7/button_primary_pressed.png", 20, 12, 20, 12)
    insensitive_background Frame("images/ui/vn7/button_primary_disabled.png", 30, 30, 30, 30)
    xpadding 20
    ypadding 7

style fv_btn_text is button_text:
    font gui.text_font
    size 19
    kerning 1.0
    color FV_INK
    hover_color FV_GOLD_SOFT
    selected_color FV_GOLD_SOFT
    insensitive_color FV_FAINT


# ---------- 选项按钮：choice 四态 ----------

style fv_choice_btn is button:
    background Frame("images/ui/vn7/choice.png", 20, 20, 20, 20)
    hover_background Frame("images/ui/vn7/choice_hover.png", 20, 20, 20, 20)
    selected_background Frame("images/ui/vn7/choice_selected.png", 20, 20, 20, 20)
    insensitive_background Frame("images/ui/vn7/choice_disabled.png", 20, 20, 20, 20)
    xpadding 24
    ypadding 10

style fv_choice_btn_text is button_text:
    font gui.text_font
    size 26
    kerning 1.0
    line_spacing 6
    textalign 0.5
    xalign 0.5
    color FV_INK
    hover_color FV_GOLD_SOFT
    selected_color FV_GOLD_SOFT
    insensitive_color FV_FAINT


# ---------- 滑条 / 进度条：aux 切片 ----------

style fv_bar is bar:
    ysize 14
    left_bar Frame("images/ui/vn7/ui_aux/bar_fill.png", 4, 4)
    right_bar Frame("images/ui/vn7/ui_aux/bar_track.png", 4, 4)
    thumb Frame("images/ui/vn7/ui_aux/slider_thumb.png", 5, 5)
    thumb_offset 7

style game_menu_vscrollbar:
    xsize 12
    base_bar Solid(FV_PANEL_HI)
    thumb Frame("images/ui/vn7/ui_aux/scroll_thumb.png", 4, 4)

style vscrollbar:
    xsize 12
    base_bar Solid(FV_PANEL_HI)
    thumb Frame("images/ui/vn7/ui_aux/scroll_thumb.png", 4, 4)


# ---------- 设置页：面板 / 纸色文字 / 行内按钮 / 滑条 切本部切片 ----------

image fv_set_frame = Frame("images/ui/vn7/panel.png", 40, 40, 40, 40)

style fv_paper_text is fv_text:
    color FV_INK

style fv_paper_small is fv_text:
    color FV_DIM

style fv_set_btn is fv_btn:
    background None
    hover_background Frame("images/ui/vn7/button_ghost_hover.png", 24, 24, 24, 24)
    selected_background None
    insensitive_background None
    xpadding 14
    ypadding 4
style fv_set_btn_text is fv_btn_text:
    size 19
    kerning 1.0
    color FV_INK
    hover_color FV_GOLD_SOFT
    selected_color FV_GOLD
    insensitive_color FV_FAINT
    text_align 0.0
    xalign 0.0

style fv_set_bar is fv_bar:
    ysize 16
    left_bar Frame("images/ui/vn7/ui_aux/bar_fill.png", 4, 4)
    right_bar Frame("images/ui/vn7/ui_aux/bar_track.png", 4, 4)
    thumb Frame("images/ui/vn7/ui_aux/slider_thumb.png", 5, 5)
    thumb_offset 7


# ---------- 菜单外壳：返回钮 / 导航行 / 主菜单行 切本部切片 ----------

style return_button:
    background Frame("images/ui/vn7/panel.png", 40, 40, 40, 40)
    hover_background Frame("images/ui/vn7/panel.png", 40, 40, 40, 40)
    selected_background Frame("images/ui/vn7/panel.png", 40, 40, 40, 40)

style fv_nav_button is button:
    background Frame("images/ui/vn7/tab.png", 16, 16, 16, 16)
    hover_background Frame("images/ui/vn7/tab_hover.png", 16, 16, 16, 16)
    selected_background Frame("images/ui/vn7/tab_active.png", 16, 16, 16, 16)
    insensitive_background None
    xsize 262
    ysize 60
    left_padding 30
    right_padding 14

style fv_menu_button is button:
    background None
    hover_background Frame("images/ui/vn7/panel.png", 40, 40, 40, 40)
    selected_background Frame("images/ui/vn7/panel.png", 40, 40, 40, 40)
    insensitive_background None
    xsize 286
    ysize 66
    left_padding 8
    right_padding 4
    ypadding 0
