# ============================================================
#  FluffVN 引擎 · 书法标题（流金大理石）
#  ------------------------------------------------------------
#  母版 ui/30_logo_gold.rpy 照搬，仅遮罩路径 / 画布尺寸改为作品配置：
#    · 金纹（流光）= 引擎资产 images/ui/gold_flow_762.png，七部共用，不换；
#    · 字形遮罩 = WORK_LOGO_MASK（作品配置指向本作品遮罩 PNG）；
#    · 画布宽高 = WORK_LOGO_W / WORK_LOGO_H（母版 762×270 等高宽适配）。
#  摆放锚点在主菜单屏：xalign 0.45 / ypos 0 / zoom 1.52，母版原值冻结，
#  作品接入期不允许改锚点与缩放。
#
#  蒙版规格：与金纹同画布等高等宽；遮罩为 Alpha 字形 PNG（透明底 + 不透明笔画）。
# ============================================================

init python:

    FV_LOGO_PERIOD = 762
    FV_LOGO_GOLD = "images/ui/gold_flow_762.png"

    def fv_logo_layout():
        """Logo 可见包围盒去透明边后的摆放几何（作品级参数位，不在屏内写死）。

        返回 crop（相对原 mask 画布的包围盒）、zoom、显示宽高、中心 x 与顶边距。
        放大规则对标 VN3《光蚀之处》实测占比（横屏 宽/屏宽≈0.56、高/屏高≈0.35），
        由核心层 fw_logo_target() 给比例；按 bbox 等比换算，宽高互相钳制，不拉伸。
        WORK_LOGO_MAX_H / WORK_LOGO_CENTER_X / WORK_LOGO_TOP_MARGIN 仍可作品级覆盖。
        """
        bbox = tuple(getattr(store, "WORK_LOGO_BBOX", None) or (0, 0, WORK_LOGO_W, WORK_LOGO_H))
        bx, by, bw, bh = bbox
        bw = float(bw) if bw > 0 else float(WORK_LOGO_W)
        bh = float(bh) if bh > 0 else float(WORK_LOGO_H)
        aspect = bw / bh

        m = fw_metrics()
        target = fw_logo_target()
        anc = fw_menu_anchors()

        if m["portrait"]:
            # 竖屏：以安全宽 × 目标宽占比定宽，高度受竖屏高上限钳制。
            dw = m["safe_w"] * target["w_ratio"]
            dh = dw / aspect
            h_cap = m["ch"] * target["h_max"]
            if dh > h_cap:
                dh = h_cap
                dw = dh * aspect
        else:
            # 横屏：以屏宽 × 目标宽占比定宽（对标 VN3 宽 0.561），高度受
            # 横屏高上限兜底；窄字形放宽高上限后宽度仍达标，宽字形不超高。
            dw = m["cw"] * target["w_target"]
            dh = dw / aspect
            h_cap = m["ch"] * target["h_max"]
            if dh > h_cap:
                dh = h_cap
                dw = dh * aspect
            w_cap = m["cw"] * target["w_max"]
            if dw > w_cap:
                dw = w_cap
                dh = dw / aspect

        # 注意：旧作品级 WORK_LOGO_MAX_H / WORK_LOGO_TOP_MARGIN 不再参与统一放大
        # 规则（避免把对标 VN3 的占比重新压回旧小尺寸）；作品级仅保留 BBOX 与
        # CENTER_X 两项覆盖。顶边距由核心层锚点按当前模式实算。
        zoom = dh / bh
        center_x = getattr(store, "WORK_LOGO_CENTER_X", None)
        if center_x is None:
            center_x = anc["logo_center_x"]
        top = anc["logo_top"]

        return {
            "crop": bbox,
            "zoom": zoom,
            "w": int(round(dw)),
            "h": int(round(dh)),
            "center_x": center_x,
            "top": int(round(top)),
            "ratio_w": dw / m["cw"],
            "ratio_h": dh / m["ch"],
        }

    def _fv_logo_reduce():
        rf = getattr(store, "fv_reduce", None)
        return bool(rf()) if callable(rf) else False

    def fv_title_breathe_guard():
        """标题呼吸：减少动态时回落静态 fv_flat，否则挂呼吸变换。"""
        if _fv_logo_reduce():
            return store.fv_flat
        return store.fv_title_breathe

    def fv_gold_flow_guard(which="a"):
        """金光流动：减少动态时回落静态 fv_static_zoom；本对图像当前未被任何屏挂载，
        工厂先就位，后续挂载时按开关分支。"""
        if _fv_logo_reduce():
            return store.fv_static_zoom
        return store.fv_gold_flow_a if which == "a" else store.fv_gold_flow_b


# 一层：暗金大理石，10 秒走一个周期（肉眼能看出在流）
transform fv_gold_flow_a:
    xoffset 0
    linear 10.0 xoffset -762
    repeat

# 二层：另一相位、更慢，叠出缓慢游走的高光
transform fv_gold_flow_b:
    xoffset -320
    linear 17.0 xoffset -1082
    repeat

# 遮罩 / 画布尺寸在图像构造时直接读作品配置定义（WORK_LOGO_MASK /
# WORK_LOGO_W / WORK_LOGO_H），不提前在 init python 里捕获，避免加载时序导致回退默认遮罩。
image fv_logo_gold_base = Transform(
    AlphaMask(At(FV_LOGO_GOLD, fv_gold_flow_a), WORK_LOGO_MASK),
    crop=(0, 0, WORK_LOGO_W, WORK_LOGO_H))

image fv_logo_gold_sheen = Transform(
    AlphaMask(At(FV_LOGO_GOLD, fv_gold_flow_b), WORK_LOGO_MASK),
    crop=(0, 0, WORK_LOGO_W, WORK_LOGO_H),
    alpha=0.30,
    blend="add")

image fv_title_logo = Fixed(
    "fv_logo_gold_base",
    "fv_logo_gold_sheen",
    xysize=(WORK_LOGO_W, WORK_LOGO_H))

# 呼吸：只动透明度，不动缩放，避免每帧重采样
transform fv_title_breathe:
    alpha 0.94
    linear 7.0 alpha 1.0
    linear 7.0 alpha 0.94
    repeat
