# ============================================================================
#  FluffVN shared UI · 核心状态层
#  ----------------------------------------------------------------------------
#  跨章进度、界面偏好、字号档位与存档元数据的单一真值。
#  母版 = VN3《光蚀之处》core/00_state.rpy；作品差异项全部走 00_flavor.rpy。
#  规则：
#   1) 跨章状态一律 default 声明（存档兼容）
#   2) 字号三档：小 26 / 标准 30 / 大 34，默认标准，落 persistent
#   3) 存档：自动 5 槽，手动 9 页 × 6 槽
#  防坑 #1：屏幕内临时态用 screen-local 变量；本文件只放跨屏 / 持久化真值，
#           不与 ToggleVariable / SetVariable 抢同名全局。
# ============================================================================

define fv_linmo = Character("[fv_player]", what_color="#5A3A28")

init -6 python:

    # 字号三档（小 / 标准 / 大），对白与人名字号实时读这里。
    FV_TEXT_SCALES = [
        ("小", 26),
        ("标准", 30),
        ("大", 34),
    ]

    # 占位默认值；具体计数 / 主角名在 init python 阶段按作品配置回填。
    FV_DEFAULT_VALUES = {
        "fv_chapter_id":    "ch01",
        "fv_chapter_no":   0,
        "fv_chapter_title": "",
    }


# ---------- 跨章状态（default，存档兼容） ----------

default fv_chapter_id    = "ch01"
default fv_chapter_no    = 0
default fv_chapter_title = ""
default fv_player        = fv_get("default_player")
default fv_name_input    = ""
default fv_notice_shown  = False


# ---------- 界面偏好（落 persistent；键名带内部前缀，避免各部撞车） ----------

default persistent.vn7_ambience   = "auto"      # auto / day / night
default persistent.vn7_chapters   = set()
default persistent.vn7_cg         = set()
default persistent.vn7_endings   = set()
default persistent.vn7_text_scale = 1           # 0 小 / 1 标准 / 2 大
default persistent.notice_ack     = False
default persistent.notice_hide    = False
default persistent.notice_menu_closed = False
default persistent.vn7_pending_given = ""
default persistent.vn7_last_given = ""
default persistent.reduce_motion = False

# 逐字打字音开关：默认关闭；播放逻辑见 modules/ui_type_sound.rpy 自注册回调。
default persistent.fv_type_sound_enabled = False


init python:

    import datetime
    import re

    # ---- 作品计数 / 命名（init 0 读取 WORK_* define，缺省回退母版口径）----
    FV_CHAPTER_TOTAL = fv_get("chapter_total")
    FV_CG_TOTAL      = fv_get("cg_total")
    FV_ENDING_TOTAL  = fv_get("ending_total")
    FV_CG_IDS        = ["cg%02d" % i for i in range(1, FV_CG_TOTAL + 1)]
    FV_NAME_PREFIX   = fv_get("name_prefix")

    # ---------- 主角命名 ----------

    def fv_valid_player_name(given):
        """留空合法（提交时落本部默认名）；非空 1–4 字，仅收中文 / 英文 / 数字 / 下划线 / 连字符。"""
        given = (given or "").strip()
        if not given:
            return True
        if len(given) > 4:
            return False
        return bool(re.fullmatch(r"[一-鿿A-Za-z0-9_-]+", given))

    def fv_stage_player_name(given):
        """校验通过才落暂存键；返回是否合法（取名屏据此决定离屏或提示）。"""
        if not fv_valid_player_name(given):
            return False
        given = (given or "").strip()[:4]
        persistent.vn7_pending_given = given
        return True

    def fv_apply_player_name():
        given = getattr(persistent, "vn7_pending_given", None)
        if fv_valid_player_name(given):
            given = (given or "").strip()[:4]
            store.fv_player = given or fv_get("default_player")
            persistent.vn7_last_given = given
        else:
            store.fv_player = fv_get("default_player")
            persistent.vn7_last_given = ""
        persistent.vn7_pending_given = None

    # ---------- 进度统计 ----------

    def fv_progress():
        valid_ch = {"ch%02d" % i for i in range(1, FV_CHAPTER_TOTAL + 1)}
        ch = len((persistent.vn7_chapters or set()) & valid_ch)
        cg = len((persistent.vn7_cg or set()) & set(FV_CG_IDS))
        end = len(persistent.vn7_endings or set())
        return (min(ch, FV_CHAPTER_TOTAL),
                min(cg, FV_CG_TOTAL),
                min(end, FV_ENDING_TOTAL))

    # ---------- 章节 / 结局解锁记录（set 去重，老存档兼容） ----------

    def fv_unlock_chapter(ch_id):
        """记录已读章节，并把当前章节元数据写回 store，存档卡才能显示章号。"""
        bag = getattr(persistent, "vn7_chapters", None)
        if not isinstance(bag, set):
            bag = set()
        bag.add(ch_id)
        persistent.vn7_chapters = bag

        store.fv_chapter_id = ch_id
        digits = re.sub(r"\D", "", str(ch_id))
        store.fv_chapter_no = int(digits) if digits else 0
        store.fv_chapter_title = ""

    def fv_unlock_ending(end_id):
        """记录已达成结局。set 语义：重复达成 / 读档重进不会重复 +1。"""
        bag = getattr(persistent, "vn7_endings", None)
        if not isinstance(bag, set):
            bag = set()
        bag.add(end_id)
        persistent.vn7_endings = bag

    # ---------- 主菜单氛围（白天 / 夜晚 / 跟随时间） ----------

    def _fv_ambience_mode():
        mode = getattr(persistent, "vn7_ambience", "auto")
        if mode not in ("auto", "day", "night"):
            mode = "auto"
        return mode

    def fv_is_day():
        mode = _fv_ambience_mode()
        if mode == "day":
            return True
        if mode == "night":
            return False
        return 6 <= datetime.datetime.now().hour < 18

    def fv_day_bg_ok():
        return renpy.loadable(fv_get("bg_day"))

    def fv_cycle_ambience():
        cur = _fv_ambience_mode()
        persistent.vn7_ambience = {"auto": "day", "day": "night", "night": "auto"}[cur]
        renpy.restart_interaction()

    def fv_ambience_label():
        return {"auto": "跟随时间", "day": "白天", "night": "夜晚"}[_fv_ambience_mode()]

    # ---------- 字号 ----------

    def fv_dialogue_size():
        idx = getattr(persistent, "vn7_text_scale", None)
        if not isinstance(idx, int):
            idx = 1
        if idx < 0 or idx >= len(FV_TEXT_SCALES):
            idx = 1
        return FV_TEXT_SCALES[idx][1]

    def fv_name_size():
        return fv_dialogue_size()

    def fv_set_text_scale(index):
        persistent.vn7_text_scale = max(0, min(len(FV_TEXT_SCALES) - 1, int(index)))
        renpy.restart_interaction()

    # ---------- 减少动画 ----------

    def fv_toggle_reduce_motion():
        persistent.reduce_motion = not bool(persistent.reduce_motion)

    def fv_reduce():
        return bool(persistent.reduce_motion)

    def fv_toggle_type_sound():
        persistent.fv_type_sound_enabled = not bool(getattr(persistent, "fv_type_sound_enabled", False))
        renpy.restart_interaction()

    # ---------- 错峰工具 ----------

    def fv_stagger(i, step=0.04, cap=0.40):
        """第 i 项的入场延迟，带封顶，避免长列表末尾等太久。"""
        return min(cap, max(0, i) * step)

    # ---------- 存档配置：自动 5 槽，手动 9 页 × 6 槽 ----------

    config.autosave_slots = 5
    config.has_autosave = True
    config.autosave_on_choice = True
    # 退出时自动存档会拍到主菜单 / 启动页，覆盖章节缩略图；关掉。
    config.autosave_on_quit = False

    def fv_save_json(d):
        """存档时回填章节上下文，供存档卡显示。"""
        d["fv_chapter_no"] = int(getattr(store, "fv_chapter_no", 0) or 0)
        d["fv_chapter"] = getattr(store, "fv_chapter_title", "") or ""
        d["fv_player"] = getattr(store, "fv_player", fv_get("default_player")) or fv_get("default_player")

    if fv_save_json not in config.save_json_callbacks:
        config.save_json_callbacks.append(fv_save_json)
