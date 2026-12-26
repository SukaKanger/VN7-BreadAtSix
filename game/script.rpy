# ============================================================================
#  VN7《六点开炉》· 入口脚本
#  · 常规流程：主菜单 → 开始新游戏 → 第一章正文（start 标签）；
# ============================================================================

init python:
    import os
    config.keymap["self_voicing"] = []



default persistent.vn7_window_migrated_v1 = False


label before_main_menu:
    return


label splashscreen:

    $ preferences.self_voicing = False
    if not persistent.vn7_window_migrated_v1:
        $ persistent.vn7_window_migrated_v1 = True

    if not preferences.text_cps or preferences.text_cps > 80:
        $ preferences.text_cps = 28

    show screen prod_card
    with None
    $ renpy.pause(0.5, hard=True)
    hide screen prod_card

    show screen fv_splash
    with Dissolve(0.6)
    $ renpy.pause(0.5, hard=True)
    hide screen fv_splash

    call fv_preload_run


    return




# ---------- 第一章正文（接入期占位，后续由剧情稿替换） ----------



label start:

    # P0 三门槛：免责同意 → 取名 → 开局设置（共享组件 ui_p0_opening.rpy）。
    call fv_p0_opening

    $ fv_stage_reset()
    $ fv_unlock_chapter("ch01")

    # 正文入口：进入第一章。原开篇占位探针完整保留于 vn7_legacy_start（未删除，备查）。
    jump vn7_ch01


label vn7_legacy_start:

    # P0 三门槛：免责同意 → 取名 → 开局设置（共享组件 ui_p0_opening.rpy）。
    call fv_p0_opening

    scene bg vn7_老店堂 with Fade(0.4, 0.0, 0.4)
    $ fv_show("maijinghe", "neutral")
    maijinghe "六点的炉子刚生火，老店里飘起第一层面包的麦香。"
    "后门巷子里又有动静。先照看这一炉面，天黑前去探一趟。"
    maijinghe "今天先把眼前的事理顺——你想先从哪儿下手？"

    menu:
        "先去后厨看火":
            $ fv_branch = "oven"
            scene bg vn7_后厨烤炉区 with Dissolve(0.4)
            $ fv_show("maijinghe", "neutral")
            maijinghe "你绕进后厨，烤炉区的温度刚升上来，面坯正等着进炉。"
            "火候压住了，这一炉面包能准时出门。"
        "先去门前石阶":
            $ fv_branch = "step"
            scene bg vn7_门前石阶街面 with Dissolve(0.4)
            $ fv_show("maijinghe", "neutral")
            maijinghe "你推开店门，石阶街面还沾着夜露，巷口比平时安静。"
            "临街这一头先看过，再回头照看炉火。"

    "（第一章·开篇占位；正文接入期替换。）"
    return
