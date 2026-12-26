# ============================================================
#  FluffVN 宽幅适配模块  ·  fluffvn_wide_aspect.rpy（兼容薄壳）
#  ------------------------------------------------------------
#  2026-12-04 连续比例自适应改造：
#  旧本文件内的档位表 / 三策略度量 / 背景分支全部上移到框架核心
#  core/10_ui_adaptive.rpy，由核心单一真源提供。本文件不再保留任何
#  独立几何逻辑，避免两套度量漂移。
#
#  对外接口（调用点无需改动，仍由核心层实现）：
#    fw_canvas() / fw_canvas_tier() / fw_metrics() / fw_safe_rect()
#    fw_margin_x() / fw_margin_y() / fw_slot() / fw_slot_at()
#    fw_sprite_height() / fw_sprite_zoom() / fw_show_sprite()
#    fw_dialogue_width() / fw_dialogue_height() / fw_dialogue_top()
#    fw_button_spacing() / fw_is_portrait() / fw_mode() / fw_text_scale()
#    fw_bg_at_list() / fw_bg_what() / fw_bg_crop_rect() / fw_cover_crop()
#
#  存档兼容：不新增进入存档的 store 变量；运行时度量缓存在 renpy.session。
#  本文件保留仅为旧引用路径兜底；新代码一律直接调用核心层同名函数。
# ============================================================

init offset = 1

# 几何与度量真值见 core/10_ui_adaptive.rpy；此处不重复定义，杜绝 lint 重复定义
# 与双份实现漂移。遗留的 fw_bg_fit() 取值在核心层返回 "cover"。
