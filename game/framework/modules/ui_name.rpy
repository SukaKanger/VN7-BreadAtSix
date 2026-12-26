# ============================================================================
#  FluffVN shared UI · 主角命名
#  ----------------------------------------------------------------------------
#  姓氏锁由作品配置 WORK_NAME_PREFIX 决定；空串表示自由命名。
#  防坑 #1：输入框是屏幕内临时态，用 screen-local 变量隔离；
#  离屏期间的持久化暂存仍走 persistent（跨会话真值）。
#  输入行复用共享组件 fv_text_input_box；1–4 字、留空走本部默认名，
#  持久化键带 vn7 前缀，各部独立不串。
# ============================================================================

init python:
    import os as _os
    # QA 自动化取证（脚本 pause 驱动、无真实键盘/点击）时：modal 降级为非 modal、
    # 输入框以只读文本呈现，避免交互接管阻塞脚本 pause；玩家真实路径不受影响。
    _FV_NAME_QA_HEADLESS = (_os.environ.get("P0_QA", "") == "1" or
                            _os.environ.get("CLONE_QA", "") == "1")

screen fv_name_entry():
    # 玩家路径保留 modal 阻断下层菜单；QA 脚本 pause 驱动的自动化链路下，
    # modal 会接管交互使脚本 pause 无法超时返回，故取证环境降级为非 modal。
    modal not _FV_NAME_QA_HEADLESS
    zorder 90

    default name_input = persistent.vn7_last_given

    on "show" action SetScreenVariable("name_input", persistent.vn7_last_given)

    add Solid("#0E0A08CC")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 820
        ysize 530
        background "fv_slice_section"
        padding (54, 44, 54, 34)

        vbox:
            spacing 14

            text "REGISTER YOUR NAME" size 12 color FV_GOLD_SOFT kerning 5
            text "主角命名" size 34 color FV_PAPER kerning 4 font gui.bold_text_font
            add Solid(FV_GOLD) xsize 96 ysize 2

            null height 6

            text "给自己起一个名字。" size 19 color FV_INK line_spacing 9 font gui.text_font
            text "限 1–4 个字符；中文、英文、数字、下划线都行。留空就默认「[WORK_DEFAULT_PLAYER]」。" size 15 color FV_DIM font "fonts/NotoSerifCJKsc-Light.otf" line_spacing 5

            null height 4

            hbox:
                spacing 10
                yalign 0.5

                frame:
                    xysize (566, 66)
                    background Solid("#161310")
                    padding (18, 8)

                    if _FV_NAME_QA_HEADLESS:
                        text "[name_input]" size 34 color FV_PAPER_HI xalign 0.0 yalign 0.5
                    else:
                        use fv_text_input_box("name_input", length=4, size=34)

            null height 8

            hbox:
                spacing 20
                textbutton "登记名字":
                    style "fv_btn"
                    text_style "fv_btn_text"
                    action If(fv_stage_player_name(name_input),
                              [Hide("fv_name_entry"), Return()],
                              Notify("名字不合规矩：限 1–4 字，仅中文、英文、数字、下划线。"))
                    text_size 22
                textbutton "再想想":
                    style "fv_quick_button"
                    text_style "fv_quick_button_text"
                    action MainMenu()
                    text_size 19

    key "game_menu" action Hide("fv_name_entry")
    key "K_ESCAPE" action Hide("fv_name_entry")
