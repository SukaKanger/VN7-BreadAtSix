# ============================================================
#  FluffVN shared UI · 主菜单场景层（布局锚点 / 背景分层 / 共享背景屏）
#  ------------------------------------------------------------
#  本模块只承载可复用的场景骨架，作品侧差异全部走 WORK_* 钩子与本部 FV_* 令牌：
#    · 布局锚点：按当前虚拟画布（1920×1080 / 2400×1080）实算，不写死像素；
#    · 背景：分层渐变可复用；同时兼容“单一整张主菜单图”老用法；
#    · 配色只读本部落牌令牌，模块内不写死任何作品色值。
#
#  净室口径：布局思路取自母版主菜单“左列导航垂直居中 + 右下落款”的锚点关系，
#  数值为本层按安全区重算，不搬母版数值表。
# ============================================================

init offset = 1

init python:

    # ---------- 布局锚点实算 ----------

    def fv_menu_layout():
        """按当前画布实算主菜单各区块锚点（px，整数）。

        真值已上移到核心层 fw_menu_anchors()（竖屏堆叠 / 横屏不回归单一真值）；
        本函数保留旧键名映射，供旧调用点与 QA 读取。
        """
        a = fw_menu_anchors()
        m = fw_metrics()
        return {
            "view_w": a["view_w"],
            "view_h": a["view_h"],
            "margin": a["margin"],
            "safe_w": a["safe_w"],
            "col_x": a["nav_x"],
            "col_y": a["nav_y"],
            "col_w": a["nav_w"],
            "btn_h": a["btn_h"],
            "btn_gap": a["btn_gap"],
            "quiet_x": a["quiet_x"],
            "quiet_y": a["quiet_y"],
            "card_x": a["card_x"],
            "card_y": a["card_y"],
            "card_w": a["card_w"],
            "logo_top": a["logo_top"],
            "logo_center_x": a["logo_center_x"],
            "logo_max_h": round(m["ch"] * 0.40),
            "logo_max_w": a["safe_w"],
            "logo_target_ratio": 0.56,
            "text_right": a["margin"] + 58,
            "text_bottom": 58,
            "portrait": a["portrait"],
        }


    # ---------- 背景：单图 / 分层渐变 分流 ----------

    def _fv_hex_rgba(c):
        c = str(c).lstrip("#")
        if len(c) == 6:
            c += "FF"
        return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4, 6))

    def _fv_rgba_hex(t):
        return "#%02X%02X%02X%02X" % tuple(
            max(0, min(255, round(v))) for v in t)

    def _fv_rgba(color, alpha):
        """把令牌色 + 0~1 透明度烘焙成 8 位 hex（Solid 不收位置参数 alpha）。"""
        c = _fv_hex_rgba(color)
        return _fv_rgba_hex((c[0], c[1], c[2], round(alpha * 255)))

    def fv_menu_bg_target(day=False):
        """决定主菜单背景走哪条路。

        返回 (mode, target)：
          mode ∈ "image" / "gradient"；target 为图路径或标签（image 路用）。
        钩子：
          WORK_MENU_BG_MODE = "auto"（默认）/ "image" / "gradient"
          WORK_BG_MENU_DAY / WORK_BG_MENU_NIGHT（既有作品配置）
        """
        mode = getattr(store, "WORK_MENU_BG_MODE", "auto") or "auto"
        target = fv_get("bg_menu_day" if day else "bg_menu_night")

        if mode == "gradient":
            return ("gradient", target)
        if mode == "image":
            return ("image", target)

        # auto：标签形式（"bg xxx"）视为已入库图；直线路径做 loadable 探测，
        # 探测不到就回退渐变，缺图不崩。
        if isinstance(target, str) and target:
            if target.startswith("bg ") or renpy.loadable(target):
                return ("image", target)
        return ("gradient", target)

    def fv_menu_gradient_bands(day=False):
        """分层渐变带：自上而下 48 条水平带，颜色线性插值，带间 1px 重叠盖发丝缝。

        钩子（可选）：
          WORK_MENU_GRADIENT_TOP / WORK_MENU_GRADIENT_BOTTOM  顶 / 底色
          WORK_MENU_GRADIENT_GLOW                              顶部辉光色
        缺省从本部令牌层取 PANEL / PANEL_HI / GOLD_DIM，作品只换色不换结构。
        """
        top_c = getattr(store, "WORK_MENU_GRADIENT_TOP", None) or FV_PANEL
        bot_c = getattr(store, "WORK_MENU_GRADIENT_BOTTOM", None) or FV_PANEL_HI
        top = _fv_hex_rgba(top_c)
        bot = _fv_hex_rgba(bot_c)
        bands = 48
        H = int(FV_VIEW_H)
        bh = H // bands
        out = []
        for i in range(bands):
            t = i / float(bands - 1) if bands > 1 else 0.0
            rgba = tuple(top[j] + (bot[j] - top[j]) * t for j in range(4))
            y0 = i * bh
            y1 = H if i == bands - 1 else (i + 1) * bh + 1
            out.append((y0, y1, _fv_rgba_hex(rgba)))
        return out

    def fv_menu_glow_strips():
        """顶部辉光：48 条等高水平带，alpha 由 0.12 线性收到 0；
        细分到每级透明度差 <1/255，边界不露台阶硬线。"""
        glow_c = getattr(store, "WORK_MENU_GRADIENT_GLOW", None) or FV_GOLD_DIM
        gc = _fv_hex_rgba(glow_c)
        H = int(FV_VIEW_H)
        strips = 48
        glow_h = int(H * 0.55)
        out = []
        for i in range(strips):
            t = i / float(strips - 1) if strips > 1 else 0.0
            alpha = 0.12 * (1.0 - t)
            y0 = i * glow_h // strips
            y1 = glow_h if i == strips - 1 else (i + 1) * glow_h // strips
            out.append((y0, y1, _fv_rgba_hex((gc[0], gc[1], gc[2], round(alpha * 255)))))
        return out


# ---------- 背景分层屏（主菜单 use 本屏） ----------

screen fv_menu_background(day=False):

    $ _bg_mode, _bg_target = fv_menu_bg_target(day)
    $ _bm = fw_metrics()
    $ _bw, _bh = int(round(_bm["cw"])), int(round(_bm["ch"]))

    if _bg_mode == "image":
        # 老用法：单一整张主菜单图，cover 铺满当前画布 + 统一压暗层。
        add Transform(_bg_target, xysize=(_bw, _bh), fit="cover",
                      xalign=0.5, yalign=0.5)
        add Solid("#00000040", xysize=(_bw, _bh))
        if renpy.loadable("images/ui/vignette.png"):
            add Transform("images/ui/vignette.png", xysize=(_bw, _bh),
                          fit="fill") alpha 0.30
    else:
        # 分层渐变：48 条水平带 + 渐隐顶部辉光；不依赖任何作品图片。
        for _y0, _y1, _c in fv_menu_gradient_bands(day):
            add Solid(_c, xysize=(_bw, _y1 - _y0)) ypos _y0
        for _y0, _y1, _c in fv_menu_glow_strips():
            add Solid(_c, xysize=(_bw, _y1 - _y0)) ypos _y0
        if renpy.loadable("images/ui/vignette.png"):
            add Transform("images/ui/vignette.png", xysize=(_bw, _bh),
                          fit="fill") alpha 0.35


# ---------- 主菜单整幅背景栈（主菜单 / 菜单外壳 / 首启须知共用同一套，2026-12-18） ----------
screen fv_menu_backdrop(day=False):
        use fv_menu_background(day)

        if day:
            add Transform("images/ui/vignette.png", xysize=(FV_VIEW_W, FV_VIEW_H), fit="fill") alpha 0.30
            add Solid("#2B1B1233", xysize=(FV_VIEW_W, FV_VIEW_H))

            add Transform("images/ui/scrim_left.png", xysize=(int(FV_VIEW_W * 0.52), FV_VIEW_H), fit="fill") alpha 0.62
            add Transform("images/ui/scrim_left.png", xysize=(int(FV_VIEW_W * 0.52), FV_VIEW_H), fit="fill", xzoom=-1.0, xalign=1.0) alpha 0.62
        else:
            if persistent.reduce_motion:
                add Transform("images/ui/light_warm.png", alpha=0.46, blend="add") xpos 0.075 ypos 0.665 zoom 0.34 at fv_static_lamp
            else:
                add Transform("images/ui/light_warm.png", alpha=0.46, blend="add") xpos 0.075 ypos 0.665 zoom 0.34 at fv_lamp_flicker
            add Transform("images/ui/vignette.png", xysize=(FV_VIEW_W, FV_VIEW_H), fit="fill")
            if not persistent.reduce_motion:
                add Solid("#000000") at fv_blackout

            add Transform("images/ui/scrim_left.png", xysize=(int(FV_VIEW_W * 0.44), FV_VIEW_H), fit="fill") alpha 0.50
            add Transform("images/ui/scrim_left.png", xysize=(int(FV_VIEW_W * 0.44), FV_VIEW_H), fit="fill", xzoom=-1.0, xalign=1.0) alpha 0.50

        # 底色冷暖呼吸：每隔一段时间缓慢升温再退回，不闪不跳。
        if not persistent.reduce_motion:
            add Solid("#C08A4A") at fv_bg_tone_cycle
