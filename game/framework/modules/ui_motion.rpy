# ============================================================
#  VN3 • 动效层（对齐 VN2 ui2/90_motion.rpy 标尺）
#  ------------------------------------------------------------
#  统一时长 / 缓动，避免每个界面各写一套：
#    入场：淡入 + 位移 / 微缩放（错峰用 delay 累加）
#    交互：hover 抬升 + 微缩放、行内右推、金条亮起
#  约束：只动 alpha / offset / zoom，不动布局属性（xysize / xalign），
#  所以不会把面板挤歪，也不引起滚动条。
#
#  标尺：
#    入场 0.36–0.40s ease / easeout；位移 ±100px 或行内 ±26px；
#    同组错峰 0.03–0.05s；hover 推 12px / 0.18s；按钮 hover 微缩放 1.03。
#  减少动画档位：统一降到 0.12s 纯淡入（由调用点选 flat 变换）。
# ============================================================

init offset = 1

define FV_M_FAST = 0.16
define FV_M_BASE = 0.36
define FV_M_SLOW = 0.54


init python:

    def _fv_motion_reduce():
        rf = getattr(store, "fv_reduce", None)
        return bool(rf()) if callable(rf) else False

    def fv_qa_anim_bypass():
        """QA 取证门禁：PERF_QA=1 时入场变换直接落终态（alpha 1 / 无位移），
        避免离屏 0.35s 抓拍时首帧 alpha=0、位移未推进导致裸背景帧。
        玩家路径不设 PERF_QA env，返回 False，入场动画逻辑不变。"""
        import os as _qa_os
        return _qa_os.environ.get("PERF_QA", "") == "1"

    def fv_enter(delay=0.0, kind="fade"):
        """入场变换收口：减少动态开关打开时回落 fv_flat 纯淡入；否则按档位返回
        滑动 / 托入 / 淡入变换。调用点只挂本函数，不再各自判开关。"""
        if _fv_motion_reduce():
            return store.fv_flat(delay)
        if kind == "left":
            return store.fv_slide_left(delay)
        if kind == "right":
            return store.fv_slide_right(delay)
        if kind == "row":
            return store.fv_row_in(delay)
        if kind == "rise":
            return store.fv_rise_in(delay)
        return store.fv_fade(delay)


# ---------- 入场 ----------

# 纯淡入（面板、标题、状态文字）
transform fv_fade(delay=0.0, dur=0.34):
    alpha 0.0
    pause delay
    linear dur alpha 1.0

# 从左侧滑入（菜单行、章节行、列表项）；起点推到屏外 dx=-100，不在屏边露半张
transform fv_slide_left(delay=0.0, dx=-100, dur=0.40):
    alpha 0.0
    xoffset dx
    pause delay
    parallel:
        ease dur alpha 1.0
    parallel:
        easeout dur xoffset 0

# 右组统计区从右外划入
transform fv_slide_right(delay=0.0, dx=100, dur=0.40):
    alpha 0.0
    xoffset dx
    pause delay
    parallel:
        ease dur alpha 1.0
    parallel:
        easeout dur xoffset 0

# 底部页码条 / 底栏从下方托入
transform fv_rise_in(delay=0.0, dy=100, dur=0.40):
    alpha 0.0
    yoffset dy
    pause delay
    parallel:
        ease dur alpha 1.0
    parallel:
        easeout dur yoffset 0

# 章节行从左外划入
transform fv_row_in(delay=0.0, dx=-100, dur=0.40):
    alpha 0.0
    xoffset dx
    pause delay
    parallel:
        ease dur alpha 1.0
    parallel:
        easeout dur xoffset 0

# 减少动画时的纯淡入兜底（0.12s）
transform fv_flat(delay=0.0):
    alpha 1.0
    zoom 1.0


# ---------- 交互 ----------

# hover 抬升 + 微缩放：卡片上浮并放大一点，移开落回
transform fv_lift(dy=-12, dur=0.18):
    on idle:
        easeout dur yoffset 0
        easeout dur zoom 1.0
    on hover:
        easeout dur yoffset dy
        easeout dur zoom 1.02
    on selected_idle:
        easeout dur yoffset -5
        easeout dur zoom 1.0
    on selected_hover:
        easeout dur yoffset dy
        easeout dur zoom 1.02

# 按钮按下回弹；hover 微缩放 1.03
transform fv_press:
    on idle:
        ease FV_M_FAST zoom 1.0
    on hover:
        ease FV_M_FAST zoom 1.03
    on selected_idle:
        ease FV_M_FAST zoom 1.0
    on insensitive:
        ease FV_M_FAST zoom 1.0

# 菜单行：hover 向右轻推 12px / 0.18s（配合左侧金条）
transform fv_nudge(dx=12):
    on idle:
        easeout 0.18 xoffset 0
    on hover:
        easeout 0.18 xoffset dx

# 标题 / 金线呼吸
transform fv_breathe(lo=0.55, hi=1.00, dur=1.8):
    alpha lo
    block:
        ease dur alpha hi
        ease dur alpha lo
        repeat
