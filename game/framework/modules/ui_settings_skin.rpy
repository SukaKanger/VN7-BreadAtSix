# ============================================================
#  VN3 • 设置页主题「096 双切·沙金」磨砂玻璃
#  ------------------------------------------------------------
#  设置页与菜单外壳共用；沙金描边奶油玻璃卡 + 磨砂玻璃按钮。
#  素材来源：RenPyUI_V3_200_20261122/096_双切_沙金 + skin096 玻璃件。
# ============================================================

init offset = 1

image fv_set_frame = Frame("images/ui/skin096/card_glass.png", 16, 16, 16, 16)
image fv_set_divider = Frame("gui/decor/divider_h.png", 40, 0, 40, 0)

style fv_paper_text is fv_text:
    font "fonts/NotoSerifCJKsc-Regular.otf"
    size 22
    color FV_INK
style fv_paper_small is fv_text:
    font "fonts/NotoSerifCJKsc-Regular.otf"
    size 18
    color FV_DIM
style fv_set_btn is fv_btn:
    background None
    hover_background Frame("images/ui/skin096/btn_glass_hover.png", 12, 12, 12, 12)
    selected_background None
    insensitive_background None
    xpadding 14
    ypadding 4
style fv_set_btn_text is fv_btn_text:
    size 19
    kerning 1.0
    color FV_INK
    hover_color FV_GOLD_SOFT
    selected_color FV_GOLD_SOFT
    insensitive_color FV_FAINT
    text_align 0.0
    xalign 0.0

style fv_set_bar is fv_bar:
    ysize 16
    left_bar Frame("gui/slider/hover_bar.png", 6, 0)
    right_bar Frame("gui/slider/idle_bar.png", 6, 0)
    thumb Transform("gui/slider/idle_thumb.png", zoom=0.55)
    hover_thumb Transform("gui/slider/hover_thumb.png", zoom=0.55)
    thumb_offset 7


# 菜单左上角的档案头：深褐切角卡，橙色页眉
screen fv_archive_header(title):
    frame:
        background "fv_set_frame"
        xpos 44
        ypos 24
        xsize 378
        ysize 96
        padding (26, 12, 22, 12)
        hbox:
            spacing 16
            xfill True
            vbox:
                spacing 2
                text "FURNACE ARCHIVE":
                    size 10
                    color FV_GOLD_SOFT
                    kerning 3.2
                text title:
                    size 34
                    color FV_PAPER
                    kerning 2.0
            text "07":
                size 28
                color FV_GOLD
                kerning 2.0
                yalign 0.5
                xalign 1.0
