# ============================================================
#  VN7 CG 全屏查看器（P0，按 VN4 基准样板移植）
#  ------------------------------------------------------------
#  · 画廊已解锁卡片进入；未解锁 / blocked 卡片在画廊层即锁定，不可进入本屏。
#  · 右上三钮：动态 / 静态 / 隐藏GUI；默认静态。
#      - 动态：有对应 WebM(VP9) 资源才可点；缺资源置灰并提示「待补」，不报错。
#      - 隐藏GUI：只留 CG；画面任意处点击一次恢复三钮。
#      - Esc 或鼠标右键退出查看器。
#  · 画幅适配：
#      - 16:9（1920×1080）：2400×1080 源按 1920×1080 横向裁切，焦点逐张配置；
#      - 20:9（2400×1080）：全画幅不裁、不变形（contain）；
#      - 21:9（2520×1080）：cover 安全裁切。
#  焦点表在作品注册表 WORK_CG_FOCUS；left/center/right = 源图左裁 0/240/480 px。
#  三钮坐标在 init 期落成整数全局（本工程屏内内联位置表达式不落位，故不写在屏内）。
# ============================================================

init offset = 2

init python:

    def fv_cg_static_path(cid):
        return "images/cg/%s.webp" % cid

    def fv_cg_motion_path(cid):
        for ext in ("webm", "mp4"):
            p = "images/cg_motion/%s.%s" % (cid, ext)
            try:
                if renpy.loadable(p):
                    return p
            except Exception:
                pass
        return "images/cg_motion/%s.webm" % cid
    def fv_cg_has_motion(cid):
        for ext in ("webm", "mp4"):
            try:
                if renpy.loadable("images/cg_motion/%s.%s" % (cid, ext)):
                    return True
            except Exception:
                pass
        return False
    def fv_cg_focus_x(cid):
        """16:9 裁切左裁像素（源图 2400 宽 → 1920 宽，余量 480px）。"""
        table = getattr(store, "WORK_CG_FOCUS", {}) or {}
        entry = table.get(cid, ("center", ""))
        f = entry[0] if isinstance(entry, (tuple, list)) else entry
        if f == "left":
            return 0
        if f == "right":
            return 480
        if f == "center":
            return 240
        try:
            return min(480, max(0, int(f)))
        except Exception:
            return 240

    # 三钮宽高为固定整数；X/Y 在屏内运行时按当前虚拟画布实算
    # （FV_VIEW_W / FV_SAFE_MARGIN 由 fw_apply_aspect 随画幅刷新，
    #   init 期常量会冻结在 1920 画布 → 宽屏错位）。
    FV_CGBTN_H = 48
    FV_CGBTN_W1, FV_CGBTN_W2, FV_CGBTN_W3 = 180, 120, 140
    _cgb_gap = 12


screen fv_cg_viewer(cg, v_gui=True):

    default v_mode = "static"
    # v_gui 是入参（只读初值）；可切换的 GUI 态必须落到 default 变量上，
    # 否则 SetScreenVariable 改写入参不被优化后的屏幕识别，隐藏/恢复 GUI 不生效。
    default _v_gui = v_gui

    # 每次进入查看器复位：模式默认静态、GUI 态按入参；避免 Hide 后复用同屏时
    # 沿用上次的隐藏 GUI / 动态模式（default 仅首建初始化，重入不重跑）。
    on "show" action [SetScreenVariable("v_mode", "static"), SetScreenVariable("_v_gui", v_gui)]

    $ has_motion = fv_cg_has_motion(cg)
    $ tier = fw_canvas_tier()
    $ fx = fv_cg_focus_x(cg)
    $ _cgb_y = int(fw_margin_y())
    $ _cgb_x3 = int(FV_VIEW_W - FV_SAFE_MARGIN - FV_CGBTN_W3)
    $ _cgb_x2 = _cgb_x3 - _cgb_gap - FV_CGBTN_W2
    $ _cgb_x1 = _cgb_x2 - _cgb_gap - FV_CGBTN_W1

    # 压暗底，避免画廊残影透出
    add Solid("#000000")

    if v_mode == "motion" and has_motion:
        add cg + "_motion":
            xysize (FV_VIEW_W, FV_VIEW_H)
            fit "contain"
            xalign 0.5
            yalign 0.5
    elif tier == "16:9":
        # 2400×1080 源 → 1920×1080 裁切；fx 为左裁像素（0–480）。
        add Transform(fv_cg_static_path(cg),
                      crop=(fx, 0, 1920, 1080),
                      xysize=(FV_VIEW_W, FV_VIEW_H),
                      xalign=0.5, yalign=0.5)
    elif tier == "20:9":
        # 同画幅全画幅：不裁、不变形。
        add Transform(fv_cg_static_path(cg),
                      xysize=(FV_VIEW_W, FV_VIEW_H),
                      fit="contain",
                      xalign=0.5, yalign=0.5)
    else:
        # 21:9 及其余宽幅：cover 安全裁切。
        add Transform(fv_cg_static_path(cg),
                      xysize=(FV_VIEW_W, FV_VIEW_H),
                      fit="cover",
                      xalign=0.5, yalign=0.5)

    if _v_gui:

        button:
            style "fv_btn"
            xsize FV_CGBTN_W1
            ysize FV_CGBTN_H
            xpos _cgb_x1
            ypos _cgb_y
            sensitive has_motion
            action (SetScreenVariable("v_mode", "motion") if has_motion else Notify("动态 CG 待补"))
            text ("动态" if has_motion else "动态（待补）"):
                style "fv_btn_text"
                xalign 0.5
                yalign 0.5

        button:
            style "fv_btn"
            xsize FV_CGBTN_W2
            ysize FV_CGBTN_H
            xpos _cgb_x2
            ypos _cgb_y
            action SetScreenVariable("v_mode", "static")
            text "静态":
                style "fv_btn_text"
                xalign 0.5
                yalign 0.5

        button:
            style "fv_btn"
            xsize FV_CGBTN_W3
            ysize FV_CGBTN_H
            xpos _cgb_x3
            ypos _cgb_y
            action SetScreenVariable("_v_gui", False)
            text "隐藏GUI":
                style "fv_btn_text"
                xalign 0.5
                yalign 0.5

    else:

        # 隐藏 GUI 后：全屏点击层，点任意处恢复三钮。
        button:
            xfill True
            yfill True
            background None
            action SetScreenVariable("_v_gui", True)

    # Esc / 右键退出查看器。
    key "K_ESCAPE" action Hide("fv_cg_viewer")
    key "mouseup_3" action Hide("fv_cg_viewer")
