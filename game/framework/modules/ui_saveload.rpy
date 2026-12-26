# ============================================================
#  VN3 • 存档 / 读档（对齐 VN2 ui2/30_saveload.rpy）
#  ------------------------------------------------------------
#  自动：单页 5 槽；手动：9 页 × 每页 6 槽（3 列 × 2 行）。
#  中文页名、中文空槽文案、中文日期格式；卡面读存档元数据回填章节。
# ============================================================

init offset = 1

style fv_card_button is button:
    xsize 470
    ysize 380
    # 096「双切·沙金」高级玻璃卡：与画廊同一套卡面（左右斜切角 + 细沙金边）。
    idle_background "fv_card_dark"
    hover_background "fv_card_dark_hover"
    selected_background "fv_card_dark"
    insensitive_background "fv_card_dark"

style fv_card_title is text:
    size 22
    color "#F3ECE0"
    text_align 0.0

style fv_card_sub is text:
    size 16
    color FV_DIM

style fv_card_meta is text:
    size 15
    color FV_FAINT

style fv_slot_delete_button is button:
    xsize 34
    ysize 34
    idle_background Solid("#221E1A")
    hover_background Solid(FV_GOLD)

style fv_slot_delete_button_text is button_text:
    size 18
    color FV_DIM
    hover_color FV_PAPER_HI
    xalign 0.5
    yalign 0.5

style fv_page_bar_button is button:
    background None
    hover_background None
    selected_background None
    insensitive_background None
    xpadding 12
    ypadding 6

style fv_page_bar_button_text is fv_text:
    size 18
    color FV_DIM
    hover_color FV_GOLD_SOFT
    selected_color FV_GOLD
    xalign 0.5
    yalign 0.5

style fv_page_label_text is fv_text:
    size 18
    color FV_DIM
    xalign 0.5
    yalign 0.5

define FV_SAVE_PER_PAGE = 6
define FV_SAVE_PAGE_COUNT = 9

# 防坑 #1：读档页签是纯屏幕内临时态，用 screen-local 变量隔离，
# 不落全局 store，避免 default 与 SetVariable / ToggleVariable 抢同名全局。


screen fv_save_slot(slot, is_load=False, delay=0.0):
    $ exist = FileLoadable(slot, slot=True)
    $ fn = FileTime(slot, format="%Y-%m-%d  %H:%M", slot=True)
    $ meta = FileJson(slot, slot=True) if exist else None
    $ ch_title = (meta.get("fv_chapter", "") if meta else "") or "——"
    $ ch_no = (meta.get("fv_chapter_no", 0) if meta else 0) or 0
    # 竖屏：2 列卡片 344×360、缩略 300×170；横屏保持 470×380 / 426×240 原样。
    $ _pp = fw_is_portrait()
    $ _card_w = 344 if _pp else 470
    $ _card_h = 360 if _pp else 380
    $ _thumb_w = 300 if _pp else 426
    $ _thumb_h = 170 if _pp else 240

    button:
        action (FileLoad(slot, slot=True, confirm=False) if is_load else
                Confirm("确认覆盖这个存档位？",
                        [Play("sound", "audio/ui/save.wav"),
                         FileSave(slot, slot=True)]))
        sensitive True
        style "fv_card_button"
        xsize _card_w
        ysize _card_h
        padding (26, 22, 22, 18)
        at fv_row_in(delay)

        vbox:
            spacing (6 if _pp else 8)

            if exist:
                fixed:
                    xysize (_thumb_w, _thumb_h)
                    if FileScreenshot(slot, slot=True):
                        add Transform(FileScreenshot(slot, slot=True), xysize=(_thumb_w, _thumb_h), fit="cover")
                    else:
                        add Solid("#221E1A") xysize (_thumb_w, _thumb_h)
                        text "无缩略图" xalign 0.5 yalign 0.5 color FV_FAINT
                    # 与画廊首帧缩略图同一条沙金描边，存档/读档不再裸图直贴。
                    add "images/ui/thumb_border_426x240.png" xysize (_thumb_w, _thumb_h)

                $ card_title = (("第 %02d 章　%s" % (ch_no, ch_title)) if ch_title
                                else ("第 %02d 章" % ch_no)) if ch_no else (ch_title or "未命名章节")
                text card_title:
                    style "fv_card_title"

                text fn:
                    style "fv_card_sub"

                text "[meta.get('fv_player', fv_get('default_player'))]　　[config.version]":
                    style "fv_card_meta"

            else:
                fixed:
                    xysize (_thumb_w, _thumb_h)
                    add Solid("#221E1A") xysize (_thumb_w, _thumb_h)
                    add "images/ui/thumb_border_426x240.png" xysize (_thumb_w, _thumb_h)
                text ("空存档位" if not is_load else "空存档位（无可读取）"):
                    xalign 0.5
                    yalign 0.5
                    size 20
                    color FV_FAINT
                $ empty_hint = "尚未写入" if not is_load else "——"
                text empty_hint:
                    style "fv_card_sub"
                    xalign 0.5


screen fv_slot_page_bar(is_auto):
    hbox:
        spacing 8
        xalign 0.5

        textbutton "上一页":
            style "fv_page_bar_button"
            text_style "fv_page_bar_button_text"
            action FilePagePrevious()
            sensitive not is_auto

        if is_auto:
            text "自动存档":
                style "fv_page_label_text"
                xalign 0.5
                yalign 0.5
        else:
            for p in range(1, FV_SAVE_PAGE_COUNT + 1):
                textbutton "%d" % p:
                    style "fv_page_bar_button"
                    text_style "fv_page_bar_button_text"
                    selected FilePageName() == str(p)
                    action FilePage(p)

        textbutton "下一页":
            style "fv_page_bar_button"
            text_style "fv_page_bar_button_text"
            action FilePageNext()
            sensitive not is_auto


screen fv_slot_grid(is_load=False, is_auto=False):
    # 自动页 5 槽；手动页 6 槽。横屏 3 列 × 2 行；竖屏 2 列 × 3 行。
    $ per_page = 5 if is_auto else FV_SAVE_PER_PAGE
    $ _pp = fw_is_portrait()

    if _pp:
        grid 2 3:
            xalign 0.5
            spacing 18

            for i in range(per_page):
                $ slot = ("auto-%d" % (i + 1)) if is_auto else ("%s-%d" % (FilePageName(), i + 1))
                use fv_save_slot(slot, is_load=is_load, delay=fv_stagger(i))
    else:
        grid 3 2:
            xalign 0.5
            spacing 18

            for i in range(per_page):
                $ slot = ("auto-%d" % (i + 1)) if is_auto else ("%s-%d" % (FilePageName(), i + 1))
                use fv_save_slot(slot, is_load=is_load, delay=fv_stagger(i))


screen save():

    tag menu

    $ _pp_w = FV_SAFE_W if fw_is_portrait() else 1430

    use game_menu(_("存档"), scroll="viewport"):

        vbox:
            spacing 16
            xalign 0.5
            xsize _pp_w

            use fv_slot_page_bar(False)
            use fv_slot_grid(is_load=False, is_auto=False)


screen load():

    tag menu

    default load_tab = "manual"

    $ _pp_w = FV_SAFE_W if fw_is_portrait() else 1430

    use game_menu(_("读取"), scroll="viewport"):

        vbox:
            spacing 12
            xalign 0.5
            xsize _pp_w

            hbox:
                spacing 6
                xalign 0.5

                textbutton "手动存档":
                    style "fv_page_bar_button"
                    text_style "fv_page_bar_button_text"
                    selected load_tab == "manual"
                    action SetScreenVariable("load_tab", "manual")

                textbutton "自动存档":
                    style "fv_page_bar_button"
                    text_style "fv_page_bar_button_text"
                    selected load_tab == "auto"
                    action SetScreenVariable("load_tab", "auto")

            if load_tab == "auto":
                use fv_slot_page_bar(True)
                use fv_slot_grid(is_load=True, is_auto=True)
            else:
                use fv_slot_page_bar(False)
                use fv_slot_grid(is_load=True, is_auto=False)

