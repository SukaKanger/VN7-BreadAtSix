# ============================================================
#  FluffVN 引擎 · 主题令牌层（唯一主题入口）
#  ------------------------------------------------------------
#  · 11 个颜色令牌的母版默认值 = VN3《光蚀之处》096「双切·沙金」；
#  · 每部作品只在 framework/work/00_work_config.rpy 的 WORK_PALETTE 覆盖；
#  · 界面模块只引用 FV_* 令牌名，禁止在各部工程本地写死色值。
#
#  冻结边界：本层只允许替换令牌值。
#  版式 / 点位 / 字号 / 字距 / 圆角 / 间距 / 按钮形态 / 动效参数
#  一律不在本层，不随令牌替换改动。
# ============================================================

init -100 python:

    FV_PALETTE_DEFAULT = {
        "FV_GOLD":      "#C49654",
        "FV_GOLD_SOFT": "#E0B876",
        "FV_GOLD_DIM":  "#8C6A3C",
        "FV_INK":       "#F4ECDC",
        "FV_DIM":       "#D0C0A6",
        "FV_FAINT":     "#9C8A70",
        "FV_PANEL":     "#1A1610",
        "FV_PANEL_HI":  "#282218",
        "FV_PAPER":     "#F4ECDC",
        "FV_PAPER_HI":  "#FCF6EA",
        "FV_PAPER_INK": "#2C241A",
    }

    # 先落母版默认令牌名（与母版 define 同名，模块引用零改动）。
    for _k, _v in FV_PALETTE_DEFAULT.items():
        globals()[_k] = _v


init python:

    # 作品覆盖钩子：WORK_PALETTE 由 framework/work/00_work_config.rpy 定义
    # （该文件晚于 core/modules 加载）。只收 11 个已知键，未知键忽略。
    import store as _store
    _wp = getattr(_store, "WORK_PALETTE", None)
    if isinstance(_wp, dict):
        for _k in FV_PALETTE_DEFAULT:
            if _k in _wp and isinstance(_wp[_k], str):
                setattr(_store, _k, _wp[_k])
