# ============================================================
#  FluffVN 引擎 · 关于
#  ------------------------------------------------------------
#  母版 ui/fv_about.rpy 照搬；仅顶部作品名（中 / 英）改读作品配置。
#  免责条目、作者说、发行社交链接、QQ 群号属作品文案层，接入新作时
#  由作品方替换，本模块版式与间距冻结不动。
# ============================================================

init offset = 1

define FV_ANNOUNCE = [
    ("虚构", "《__WORK_TITLE_ZH__》是虚构作品；店铺、兽人角色、账目、街坊与机构均为原创或虚构，与现实无关。"),
    ("内容", "全男兽人群像生活悬疑 AVG，涉及经营困境、账目纠纷、疾病与离屏的压力描写；无露骨性内容、无恋爱线，建议 16 岁以上。"),
    ("AI", "本作在部分素材制作过程中使用了 AI 辅助，经人工筛选、修型、调色与排版；手指、透视等细节偏差属制作条件所限。"),
    ("开源与二创", "原创代码与原创内容（剧情、设定、界面文案、原创美术、原创音频）采用 MIT License，Copyright (c) 2026 SukaKanger；第三方组件保留各自许可，逐项列明。欢迎二创、翻译、实况，保留版权声明即可。"),
    ("发行", "永久免费，无付费墙、无内购、无广告、无赞助解锁；请从 itch.io、GitHub 或作者本人渠道获取。"),
    ("数据", "无遥测回传；存档、工程与设置默认留在本机。"),
]

define FV_AUTHOR_NOTE = (
    "一个人做的免费群像悬疑 AVG：虚构、开源、没有内购。\n"
    "记什么比选什么更重要；想改的自己改。\n"
    "界面、引擎与剧本结构由人写；立绘、背景与 CG 使用 AI 生成，再经人工筛选、修型、调色与排版。\n"
    "这一版暴露的问题会在下一版修掉——作品迭代和引擎迭代是同一件事。"
)

define FV_ABOUT_LINKS = [
    ("VLink 聚合", "https://vlink.cc/sukakanger"),
    ("itch.io", WORK_URL_ITCH or WORK_URL_VLINK),
    ("GitHub", WORK_URL_GITHUB),
    ("FluffVN", "https://github.com/SukaKanger/FluffVN"),
]

init python:
    # 作品名占位回填（只换取值，不动文案结构）。
    FV_ANNOUNCE = [
        (lab, body.replace("__WORK_TITLE_ZH__", WORK_TITLE_ZH))
        for lab, body in FV_ANNOUNCE
    ]

style fv_about_heading is fv_text:
    size 23
    color FV_GOLD

style fv_about_link is button_text:
    font gui.text_font
    size 18
    kerning 1.2
    color FV_GOLD
    hover_color FV_PAPER_HI

style fv_about_link_button is button:
    background None
    hover_background None
    selected_background None
    insensitive_background None
    xpadding 0
    ypadding 0


screen about():

    tag menu

    $ m_gold = FV_GOLD
    $ m_sub = "#DCCDBC"
    $ m_faint = "#B39A85"
    $ ch_n, cg_n, end_n = fv_progress()

    use game_menu("关于", scroll="viewport"):

        vbox:
            spacing 16
            xsize 1220

            # ---------- 品牌（正式 Logo 已含中英文名，不再叠文字层） ----------
            hbox:
                spacing 16
                add WORK_LOGO_SRC xysize (WORK_LOGO_W // 3, WORK_LOGO_H // 3) fit "contain" yalign 0.5

            text "一间老铺，一炉早火，一本算不平的账。你要做的不是选对选项，而是看清谁在什么时候改了数目。":
                style "fv_text"
                size 21
                color "#D8D2C2"
                xmaximum 1180
                text_align 0.0
                xalign 0.0

            text "全男兽人群像悬疑 AVG　/　共同线　/　[FV_CHAPTER_TOTAL] 章　/　[FV_CG_TOTAL] CG　/　[FV_ENDING_TOTAL] 结局　/　永久免费　/　开源":
                style "fv_card_sub"
                color m_faint

            # ---------- 进度 ----------
            frame:
                background "fv_slice_section"
                xsize 1220
                padding (34, 22, 34, 24)

                hbox:
                    spacing 0

                    vbox:
                        spacing 5
                        xsize 250
                        text "正文章节" style "fv_card_sub" color m_faint
                        text "[ch_n] / [FV_CHAPTER_TOTAL]" size 30 color m_gold
                        text "已读章节" style "fv_card_sub" color m_faint

                    add Solid("#4A453A") xsize 1 ysize 78 yalign 0.5
                    null width 34

                    vbox:
                        spacing 5
                        xsize 250
                        text "CG 收集" style "fv_card_sub" color m_faint
                        text "[cg_n] / [FV_CG_TOTAL]" size 30 color m_gold
                        text "画廊解锁" style "fv_card_sub" color m_faint

                    add Solid("#4A453A") xsize 1 ysize 78 yalign 0.5
                    null width 34

                    vbox:
                        spacing 5
                        xsize 250
                        text "结局" style "fv_card_sub" color m_faint
                        text "[end_n] / [FV_ENDING_TOTAL]" size 30 color m_gold
                        text "含真结局与二周目" style "fv_card_sub" color m_faint

                    add Solid("#4A453A") xsize 1 ysize 78 yalign 0.5
                    null width 34

                    vbox:
                        spacing 5
                        xsize 250
                        text "当前版本" style "fv_card_sub" color m_faint
                        text "[config.version]" size 24 color "#E9DAB0"
                        text "内部 [FV_VERSION_INTERNAL]" style "fv_card_sub" color m_faint
                        text "FluffVN [FV_ENGINE_VERSION]" style "fv_card_sub" color m_faint

            # ---------- 免责声明 ----------
            frame:
                background "fv_slice_section"
                xsize 1220
                padding (34, 24, 34, 26)

                vbox:
                    spacing 10

                    hbox:
                        spacing 12
                        text "免责声明" style "fv_about_heading"
                        text "DISCLAIMER" style "fv_card_sub" size 13 color m_faint yalign 0.5 kerning 2

                    use fv_line(1150, 2)

                    for label, body in FV_ANNOUNCE:
                        hbox:
                            spacing 18
                            xsize 1150
                            text label:
                                style "fv_card_sub"
                                size 15
                                color FV_GOLD_DIM
                                min_width 106
                                xmaximum 106
                            text body:
                                style "fv_text"
                                size 17
                                color "#D8D2C2"
                                xmaximum 1000
                                line_spacing 5

                    textbutton "阅读《使用条款与免责声明》全文":
                        style "fv_quick_button"
                        action Show("fv_disclaimer_view")
                        text_style "fv_about_link"

            # ---------- 作者说 ----------
            frame:
                background "fv_slice_section"
                xsize 1220
                padding (34, 24, 34, 26)

                vbox:
                    spacing 12

                    hbox:
                        spacing 12
                        text "作者说" style "fv_about_heading"
                        text "FROM THE AUTHOR" style "fv_card_sub" size 13 color m_faint yalign 0.5 kerning 2

                    use fv_line(1150, 2)

                    text FV_AUTHOR_NOTE:
                        style "fv_text"
                        size 18
                        color "#D8D2C2"
                        xmaximum 1110
                        line_spacing 6
                        text_align 0.0
                        xalign 0.0

                    text "—— SukaKanger":
                        style "fv_card_sub"
                        size 16
                        color FV_GOLD_DIM
                        xalign 1.0

            # ---------- 发行与社交 ----------
            frame:
                background "fv_slice_section"
                xsize 1220
                padding (34, 22, 34, 24)

                vbox:
                    spacing 12

                    hbox:
                        spacing 12
                        text "发行与社交" style "fv_about_heading"
                        text "RELEASE & SOCIAL" style "fv_card_sub" size 13 color m_faint yalign 0.5 kerning 2

                    use fv_line(1150, 2)

                    text "下载与版本说明以 itch.io 发行页为准；其余入口是更新、源码与二创的出口。":
                        style "fv_text"
                        size 16
                        color m_faint
                        xmaximum 1110
                        text_align 0.0
                        xalign 0.0

                    hbox:
                        spacing 10
                        for label, url in FV_ABOUT_LINKS:
                            textbutton label:
                                style "fv_about_link_button"
                                text_style "fv_about_link"
                                action Function(renpy.open_url, url)

                    hbox:
                        spacing 14
                        text "玩家交流群" style "fv_card_sub" size 16 color FV_GOLD_DIM yalign 0.5
                        text "QQ 1134240122" style "fv_text" size 21 color m_gold yalign 0.5
                        text "报版本号，方便定位 bug" style "fv_card_sub" color m_faint yalign 0.5

            # ---------- 操作 / 许可 ----------
            frame:
                background "fv_slice_section"
                xsize 1220
                padding (34, 22, 34, 24)

                hbox:
                    spacing 20

                    vbox:
                        spacing 5
                        xsize 580
                        text "操作" style "fv_text" size 18 color FV_GOLD_DIM
                        text "左键 / 空格　推进　　右键　隐藏界面" style "fv_card_sub"
                        text "滚轮上滚　回溯　　Ctrl　快进已读" style "fv_card_sub"
                        text "Esc　系统菜单　　N　观察笔记" style "fv_card_sub"
                        text "F11 / Alt+Enter　全屏切换" style "fv_card_sub"

                    add Solid("#4A453A") xsize 1 ysize 96 yalign 0.5

                    vbox:
                        spacing 5
                        xsize 520
                        text "版本与许可" style "fv_text" size 18 color FV_GOLD_DIM
                        text "版本 [config.version]　FluffVN [FV_ENGINE_VERSION]" style "fv_card_sub"
                        text "原创代码与原创内容 MIT License　Copyright (c) 2026 SukaKanger" style "fv_card_sub"
                        text "运行时 Ren'Py 8.5.3：MIT / 部分 LGPL，条款见随包 renpy/LICENSE.txt" style "fv_card_sub"
                        text "第三方组件（Ren'Py、字体、CC0 音乐等）保留各自许可，见随包 LICENSE-ASSETS.txt 与 THIRD_PARTY_NOTICES.md" style "fv_card_sub"
                        text "AI 图像随作品开放二创；别冒充官方原版，别拿本体售卖。" style "fv_card_sub" color m_faint

            null height 8
