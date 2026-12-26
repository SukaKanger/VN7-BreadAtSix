# VN7 角色注册补丁（staging 生成；合并时并入作品配置/角色状态模块，可整体回滚）
# char_id 与显示名以总表为准；本文件不保留任何旧稿名。

define maijinghe = Character("麦景和", what_color="#FFFFFF")
define hezheng = Character("贺铮", what_color="#FFFFFF")
define changyu = Character("常昱", what_color="#FFFFFF")  # 虎（按 CG 图面；旧档猫系更正）
define baiyan = Character("白岩", what_color="#FFFFFF")
define huyuan = Character("胡远", what_color="#FFFFFF")
define shirui = Character("石锐", what_color="#FFFFFF")

# 名→tag 映射已并入作品配置 00_work_config.rpy 的 WORK_NAME_TO_TAG，
# 运行期由 ui_hud / ui_stage 经 fv_get("name_to_tag") 读取，本文件不再重复定义。
