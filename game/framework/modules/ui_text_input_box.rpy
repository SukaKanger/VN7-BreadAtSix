# ============================================================================
#  FluffVN shared framework · 通用文本输入框组件（角色命名 / 存档命名 / 搜索类复用）
#  ----------------------------------------------------------------------------
#  口径（与既有取名屏一致，不另发明交互）：
#   · 普通文本框，不做密码掩码、不渲染星号、不挂密码键盘类型；
#   · 不禁 IME：桌面走系统输入法候选窗与上屏，移动端弹 Ren'Py 触屏文本键盘；
#   · 方向键移光标、允许粘贴；单行；长度与字符白名单兜底留在提交侧
#     （本部 fv_valid_player_name / fv_stage_player_name）。
#  作品侧只传：屏幕变量名 var、最大长度 length、字号 size；前缀 / 后缀可选。
# ============================================================================

# ---------- 共享文本输入框组件 ----------
#  var: 屏幕内变量名（字符串）；length: 最大字符数；size: 字号。
screen fv_text_input_box(var, length=4, size=34, prefix="", suffix=""):

    input:
        value ScreenVariableInputValue(var)
        length length
        copypaste True
        arrowkeys True
        multiline False
        caret_blink True
        prefix prefix
        suffix suffix
        style "fv_input"
        color FV_PAPER_HI
        size size
        xalign 0.0
        yalign 0.5
        # 不设置 mask：保持明文上屏；mask 是唯一密码掩码入口，禁止打开。


style fv_input is input:
    xpadding 14
    ypadding 10

style fv_input_text is input_text:
    font "fonts/NotoSerifCJKsc-Regular.otf"
    color FV_PAPER_HI
    size 34
