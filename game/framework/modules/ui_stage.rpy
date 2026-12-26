# ============================================================
#  VN3《光蚀之处》• 角色演出层（舞台）
#  ------------------------------------------------------------
#  同框最多三人：left / center / right。
#  说话者全亮 alpha 1.0 + 亮度 +5%；换人时上浮 8px（0.12s 起 / 0.16s 回）。
#  非说话者实心压暗：alpha 1.0 + 低饱和 + 降亮度 + 冷色微染，不再透明透底。
#  由 tools/wire_fv_stage.py 在编译产物里插入 $ fv_focus("tag") 调用。
#  正式立绘按 game/images/chr/<tag>/<tag>_<expr>.png 同名覆盖即可。
#
#  站位规则（laneB 第二轮返工，2026-11-26）：
#   · 三人同框：主角林默固定最左；陈朗居中、周叙居右，其余配角按优先级填。
#   · 两人同框：主角 + 另一人排 左 + 中；无主角两人排 中 + 右，不留空位。
#   · 单人场景：居中（沿用既有美术构图）。
#   · 退场一人后，剩余角色自动重排槽位。
#
#  归一化规则（2026-11-27 返工，取代旧的统一 zoom 0.78）：
#   · 每角色取全部表情的 alpha 并集包围盒（本地脚本实测，见下表），裁掉透明边；
#   · 裁后人物可见高度统一到 FV_TARGET_H = 864px（介于 768 与 960 之间，脚部下压 32px 可被对话框/隐藏 UI 盖住），宽高比不变，脚底贴屏底；
#   · 不再使用统一 zoom；缩放系数由包围盒高度反推，各角色独立。
#
#  残影 / 叠层加固：
#   · 同一 tag 换表情前先 hide 旧 entry，再 show 新图，杜绝旧图残留。
#   · 立绘统一 zorder 0（CG 为 100，压在立绘之上，不与立绘争层）。
#   · show 每次重建 at_list，不沿用旧 transform 的 alpha / 色彩状态。
#   · scene 语句 / 章节切换经 scene_callback 强制 reset：清旧 tag、旧表情、重复 entry。
# ============================================================

init offset = 1

default fv_speaker = None
default fv_stage_slots = {}
default fv_stage_expr = {}
# 朝向（显式覆盖 auto/left/right）与计算结果（flip）。
default fv_stage_face = {}
default fv_stage_flip = {}

transform fv_slot_left:
    xcenter 0.16
    yalign 1.0

transform fv_slot_center:
    xcenter 0.50
    yalign 1.0

transform fv_slot_right:
    xcenter 0.84
    yalign 1.0

transform fv_char_focus:
    alpha 1.0
    matrixcolor SaturationMatrix(1.0) * BrightnessMatrix(0.05)

transform fv_char_dim:
    # 实心压暗：不透明，低饱和 + 降亮度 + 冷色微染，杜绝透明鬼影。
    alpha 1.0
    matrixcolor SaturationMatrix(0.45) * BrightnessMatrix(-0.20) * TintMatrix("#D9E2EC")

transform fv_speaker_hop:
    easeout 0.12 yoffset -8
    easein 0.16 yoffset 0

transform fv_shake_soft:
    linear 0.03 xoffset 6
    linear 0.03 xoffset -6
    linear 0.03 xoffset 4
    linear 0.03 xoffset -4
    linear 0.03 xoffset 0

transform fv_shake_hard:
    linear 0.02 xoffset 10 yoffset 3
    linear 0.02 xoffset -10 yoffset -3
    linear 0.02 xoffset 7 yoffset 2
    linear 0.02 xoffset -7 yoffset -2
    linear 0.02 xoffset 0 yoffset 0

init python:

    # 禁止裸 `import renpy.xxx`：init python 以 store 为命名空间，裸包导入会覆盖
    # store.renpy 导出代理，剥掉 common 层依赖的一级别名（music/context/...）。
    # 一律用 `from renpy... import 子模块 as 别名`，只绑定别名，不触碰 store.renpy。
    from renpy.audio import music as _music
    from renpy import game as _game

    # ---- 每角色归一化表（本地脚本 measure_bbox.py 实测 alpha 并集包围盒） ----
    # crop = (x, y, w, h)，源图 1536×1536（Gen3，2026-12-07 重测）；zoom = 目标高 / 包围盒高，运行时反推。
    # 目标可见高由适配层按虚拟高比例派生（fw_sprite_height = vh × 0.80），
    # 不再写死 864px；底部对齐，宽高比保持不变。
    def fv_target_h():
        return fw_sprite_height()

    FV_SPRITE_NORM = {
        "maijinghe": (493, 91, 552, 1429),
        "hezheng": (444, 91, 649, 1430),
        "changyu": (276, 91, 997, 1413),
        "baiyan": (379, 92, 776, 1428),
        "huyuan": (439, 92, 659, 1428),
        "shirui": (489, 92, 560, 1429),
    }

    # 未知兜底基准：源图边长 2048；兜底缩放 = 基准高 / 源图边长，不写死固定 zoom。
    FV_SPRITE_BASE_H = 768
    FV_SPRITE_SRC = 2048

    # 每角色目标可见高 px = 768 x 身高/185（旧 832 留档）；同角色全部表情共用同一归一基准。
    FV_SPRITE_TARGET = {
        "maijinghe": 830.3,
        "hezheng": 788.8,
        "changyu": 738.9,
        "baiyan": 726.5,
        "huyuan": 738.9,
        "shirui": 809.5,
    }

    # 全部需要强制清场的 tag：归一后 key + fv_ 前缀别名（linmo / fv_linmo 同族）。
    FV_ALL_TAGS = list(FV_SPRITE_NORM.keys()) + ["fv_" + k for k in FV_SPRITE_NORM.keys()]

    FV_SLOT = {"left": fv_slot_left, "center": fv_slot_center, "right": fv_slot_right}
    # 显式层序：左槽在后、右槽在前，避免同 zorder 下按 show 调用顺序随机叠人。
    FV_SLOT_Z = {"left": 0, "center": 1, "right": 2}

    def _fv_z(tag):
        return FV_SLOT_Z.get(store.fv_stage_slots.get(tag, "center"), 1)
    # 空位挑选顺序：左 → 中 → 右。
    FV_SLOT_ORDER = ["left", "center", "right"]
    # 主角 tag：任何局面下固定占最左槽位。
    FV_PROTAG_TAGS = {"maijinghe", "fv_maijinghe"}
    # 配角槽位优先级：三人同框时按此表依次填 中、右。
    FV_OTHER_ORDER = ["hezheng", "changyu", "baiyan", "huyuan", "shirui"]
    FV_DEFAULT_EXPR = {
        "maijinghe": "neutral",
        "fv_maijinghe": "neutral",
        "hezheng": "neutral",
        "fv_hezheng": "neutral",
        "changyu": "neutral",
        "fv_changyu": "neutral",
        "baiyan": "neutral",
        "fv_baiyan": "neutral",
        "huyuan": "neutral",
        "fv_huyuan": "neutral",
        "shirui": "neutral",
        "fv_shirui": "neutral",
    }

    # 演出层（perf_20261208）：全作品统一表情键 / 瞬态表情集合 / 回落基准表情。
    # 瞬态表情（surprised）在新一句台词开场时自动回落为基准表情，不卡在上一帧。
    FV_EXPR_KEYS = ["neutral", "angry", "confident", "sad", "surprised", "serious"]
    FV_TRANSIENT_EXPRS = frozenset(["surprised"])
    FV_REST_EXPR = "neutral"
    # 本作无 happy / shy 素材键：就近映射到已有表情；未知名一律回落 neutral。
    # 护栏：normalize 之后再 show，杜绝 show 未定义图。
    FV_EXPR_MAP = {"happy": "confident", "shy": "serious"}

    def fv_expr_normalize(expr):
        if expr in FV_EXPR_KEYS:
            return expr
        return FV_EXPR_MAP.get(expr, FV_REST_EXPR)

    def fv_normalize_tag(tag):
        """别名归一：fv_<tag> 与 <tag> 视为同一角色，避免双份立绘并存。
        数据驱动：剥掉 fv_ 前缀后命中归一表即归一；未命中原样返回。"""
        if tag in FV_SPRITE_NORM:
            return tag
        if tag and tag.startswith("fv_") and tag[3:] in FV_SPRITE_NORM:
            return tag[3:]
        return tag

    def fv_alias_tags(tag):
        """该角色在舞台上可能占用的全部 tag（归一后 key + fv_ 前缀别名）。
        清场时双扫：历史遗留挂在 fv_<tag> 下的孤儿 entry 也一并藏掉，杜绝残影。"""
        n = fv_normalize_tag(tag)
        fam = [n]
        pre = "fv_" + n
        if pre != n:
            fam.append(pre)
        return fam

    def fv_master_entries():
        """直接遍历 master 层在场 entry（不靠 tag 拼写猜测），返回 entry 列表。
        兜底用于清扫历史上以任意别名 / 前缀挂出、但未被 alias_tags 枚举到的挂件。"""
        try:
            sl = _game.context().scene_lists
            return list(sl.layers.get("master", []))
        except Exception:
            return []

    def fv_hide_family(tag):
        """按族系藏掉该角色全部在场 entry：
        1) 先按族系 tag（归一 key + fv_ 前缀别名）renpy.hide；
        2) 再遍历 master 层 entry 兜底：tag 落在族系内的孤儿挂件一并藏掉。
        与具体表情名无关，只认角色族系，保证换表情是替换而非叠加。"""
        fam = set(fv_alias_tags(tag))
        for t in fam:
            renpy.hide(t)
        for e in fv_master_entries():
            if getattr(e, "tag", None) in fam:
                renpy.hide(e.tag)

    def _fv_norm_transform(tag):
        """按角色包围盒裁掉透明边，可见高度按角色分档目标高；未知 tag 按 基准高/2048 等比兜底。"""
        crop = FV_SPRITE_NORM.get(tag)
        if crop is None:
            return Transform(zoom=FV_SPRITE_BASE_H / FV_SPRITE_SRC)
        x, y, w, h = crop
        return Transform(crop=(x, y, w, h), zoom=FV_SPRITE_TARGET[tag] / h)

    def fv_stage_reset():
        """强制清场：藏掉全部已知角色族系（含 fv_ 前缀别名）的旧 entry，
        清空槽位 / 表情 / 说话人状态。"""
        for t in FV_SPRITE_NORM.keys():
            fv_hide_family(t)
        # 字典兜底：清掉历史遗留的别名 key，避免别名档残留到 relayout / focus。
        for alias in list(FV_PROTAG_TAGS) + ["fv_" + k for k in FV_SPRITE_NORM.keys()]:
            store.fv_stage_slots.pop(alias, None)
            store.fv_stage_expr.pop(alias, None)
        store.fv_stage_slots = {}
        store.fv_stage_face = {}
        store.fv_stage_flip = {}
        # 表情字典为对话框头像卡元数据：清台只撤舞台立绘，保留最近表情（D23）。
        store.fv_speaker = None

    def _fv_scene_cast_reset(layer):
        """scene 语句回调：master 层切场景时强制 reset，杜绝旧 tag / 旧表情漂浮残留。"""
        if layer in (None, "master"):
            fv_stage_reset()

    # 挂到 scene 回调链：scene bg ... 之后自动清场（剧本里的 $ fv_stage_reset() 仍保留）。
    if _fv_scene_cast_reset not in config.scene_callbacks:
        config.scene_callbacks.append(_fv_scene_cast_reset)

    # 显示名 → 立绘 tag 反查表：与 fv_hud.FV_NAME_TO_TAG 同源，
    # 运行时读作品配置 WORK_NAME_TO_TAG，模块内不硬编码旧工程角色名。
    def fv_tag_by_who(who):
        return (fv_get("name_to_tag") or {}).get(who)

    def fv_say_face_callback(event, **kwargs):
        """对白 begin 回调：按本条台词文本推断表情，同 tag 换表情走 hide→show，不叠旧图。
        兜底栈前瞻取不到台词的局面（voice 节点插队 / 剧本直接 say），由这里二次校正。"""
        if event != "begin":
            return
        # 新一句开场：先把上一句残留的瞬态表情（震惊等）回落基准表情，不卡帧。
        fv_revert_transient()
        who = kwargs.get("who")
        what = kwargs.get("what")
        if not who or what is None:
            return
        tag = fv_tag_by_who(who)
        if not tag:
            return
        tag = fv_normalize_tag(tag)
        if tag not in store.fv_stage_slots:
            return
        new_expr = fv_expr_normalize(fv_infer_face(what))
        if store.fv_stage_expr.get(tag, "neutral") == new_expr:
            return
        store.fv_stage_expr[tag] = new_expr
        fv_hide_family(tag)
        renpy.show(
            "%s %s" % (tag, new_expr),
            at_list=_fv_at(tag, tag == store.fv_speaker),
            zorder=_fv_z(tag),
        )

    if fv_say_face_callback not in config.all_character_callbacks:
        config.all_character_callbacks.append(fv_say_face_callback)

    # ---- C-P2：voice 归属审计日志 + 旁白残留兜底守卫 ----
    def _fv_audit_log_dir():
        import os as _vo_os
        root = _vo_os.path.dirname(renpy.config.gamedir)
        qa = _vo_os.path.join(root, "qa")
        ts = None
        try:
            with open(_vo_os.path.join(qa, "fix_abcd_ts.txt"), encoding="utf-8") as f:
                ts = f.read().replace("", "").strip()
        except Exception:
            ts = None
        if ts:
            d = _vo_os.path.join(qa, "fix_abcd_" + ts, "LOGS")
        else:
            cands = [c for c in (_vo_os.path.join(qa, x) for x in _vo_os.listdir(qa))
                     if _vo_os.path.isdir(c) and _vo_os.path.basename(c).startswith("fix_abcd_")]
            d = sorted(cands)[-1] if cands else _vo_os.path.join(qa, "fix_abcd_unknown", "LOGS")
        _vo_os.makedirs(d, exist_ok=True)
        return d

    def fv_voice_audit_log(source, file, line, speaker, injected, audio_path, rule, note):
        import json as _vo_json, datetime as _vo_dt
        try:
            d = _fv_audit_log_dir()
            rec = {
                "timestamp": _vo_dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3],
                "source": source, "file": file, "line": line,
                "speaker": speaker, "injected": bool(injected),
                "audio_path": audio_path, "rule": rule, "note": note,
            }
            with open(_vo_os.path.join(d, "voice_audit_C.jsonl"), "a", encoding="utf-8") as f:
                f.write(_vo_json.dumps(rec, ensure_ascii=False) + "\n")
        except Exception:
            pass

    def fv_voice_guard_callback(event, **kwargs):
        if event != "begin":
            return
        who = kwargs.get("who")
        store.fv_last_who = who
        if who is None:
            try:
                pf = _music.get_playing(channel="voice")
                if pf is not None:
                    _music.stop("voice")
                    fv_voice_audit_log("runtime", "", None, None, False, pf or "",
                                        "narration", "narration_begin_stopped_residual_voice")
            except Exception:
                pass

    if fv_voice_guard_callback not in config.all_character_callbacks:
        config.all_character_callbacks.append(fv_voice_guard_callback)

    def fv_relayout():
        """按在场人数与主角 / 配角优先级重排槽位，结果写回 fv_stage_slots。"""
        slots = store.fv_stage_slots
        tags = list(slots.keys())
        prot = [t for t in tags if t in FV_PROTAG_TAGS]
        others = [t for t in tags if t not in FV_PROTAG_TAGS]
        # 配角按固定优先级排序：陈朗 → 周叙 → 宋辞 → 方远 ……
        others.sort(key=lambda t: FV_OTHER_ORDER.index(t) if t in FV_OTHER_ORDER else 99)
        layout = {}

        if len(tags) <= 1:
            if tags:
                layout[tags[0]] = "center"
        elif len(tags) == 2:
            if prot:
                layout[prot[0]] = "left"
                layout[others[0]] = "center"
            else:
                layout[others[0]] = "center"
                layout[others[1]] = "right"
        else:
            # 20261207 返工：三人及以上一律铺满左/中/右三席，主角优先占左；
            # 主角不在场时配角同样从左槽起排，避免第三人无席可去而叠在右席。
            order = list(prot) + list(others)
            for t, s in zip(order, ["left", "center", "right"]):
                layout[t] = s

        # 槽位表只收录本次分配成功的 tag；未进 layout 的超员 tag 不得沿用旧槽。
        for t in list(slots.keys()):
            if t not in layout:
                slots.pop(t, None)
        slots.update(layout)

    def fv_pick_slot():
        used = list(store.fv_stage_slots.values())
        # 左槽预留给主角：台上有主角时才允许用左槽；无主角时配角只填中、右，不顶左位。
        has_prot = any(t in FV_PROTAG_TAGS for t in store.fv_stage_slots)
        order = ["left", "center", "right"] if has_prot else ["center", "right", "left"]
        for s in order:
            if s not in used:
                return s
        # 三槽已满：返回 None，由调用方走超员驱逐（A-P3），不得再回退到已占用槽位。
        return None

    FV_STAGE_CAPACITY = 3

    def fv_evict_lru_nonprot():
        """超员时驱逐最旧（插入序首位）的非主角；主角 linmo 固定保留。返回被逐 tag，无可驱逐返回 None。"""
        others = [t for t in list(store.fv_stage_slots.keys()) if t not in FV_PROTAG_TAGS]
        if not others:
            return None
        victim = others[0]
        fv_hide(victim)
        return victim

    # 槽位比例由适配层 fw_slot 派生（相对当前画布 0..1），不再锁 1920 安全带；
    # 16:9 / 20:9 / 21:9 三档都按当前画布居中避让，立绘不出屏。
    def _fv_slot_center(slot_name):
        sw = renpy.config.screen_width
        if slot_name == "center":
            return sw * 0.50
        if sw >= 2300:
            return sw * (0.20 if slot_name == "left" else 0.80)
        return sw * (0.21 if slot_name == "left" else 0.79)

    def _fv_compute_facing():
        """按席位横向位置自动判定朝向，写入 fv_stage_flip。
        规则（auto，默认）：
          · 单人独白：保持源图基线朝向，不翻转；
          · 双人对峙：最左面向右（flip=True），最右面向左（flip=False）；
          · 三人及以上：最左面向右（flip=True），最右面向左（flip=False），居中向前。
        显式 fv_face(tag, "left"/"right") 覆盖自动结果。"""
        slots = store.fv_stage_slots
        order = sorted(slots.keys(), key=lambda t: _fv_slot_center(slots[t]))
        for t in slots:
            store.fv_stage_flip[t] = False
        if len(order) >= 2:
            store.fv_stage_flip[order[0]] = True
            store.fv_stage_flip[order[-1]] = False
        for t in slots:
            face = store.fv_stage_face.get(t, "auto")
            if face == "left":
                store.fv_stage_flip[t] = False
            elif face == "right":
                store.fv_stage_flip[t] = True

    def fv_face(tag, direction="auto"):
        """显式朝向接口：direction ∈ auto / left / right。"""
        tag = fv_normalize_tag(tag)
        if not tag or tag not in store.fv_stage_slots:
            return
        if direction not in ("auto", "left", "right"):
            direction = "auto"
        store.fv_stage_face[tag] = direction
        _fv_compute_facing()
        _fv_rebuild(store.fv_speaker)

    def fv_look_left(tag):
        fv_face(tag, "left")

    def fv_look_right(tag):
        fv_face(tag, "right")

    def fv_face_reset(tag):
        fv_face(tag, "auto")

    def fv_revert_transient():
        """把台上仍处于瞬态表情（默认仅 surprised）的角色回落为基准表情。
        新一句台词开场时由 say 回调统一调用，避免震惊脸卡到下一镜。"""
        changed = False
        for t, s in list(store.fv_stage_slots.items()):
            if store.fv_stage_expr.get(t) in FV_TRANSIENT_EXPRS:
                store.fv_stage_expr[t] = FV_REST_EXPR
                changed = True
        if changed:
            _fv_compute_facing()
            _fv_rebuild(store.fv_speaker)

    def fv_bounce(tag, kind="shock"):
        """显式触发一次强调弹动（kind: shock 震惊 / emphasis 其它强调情绪）。
        不改变表情，只在既有变换链上追加一次性一击回弹变换并重挂；减少动画 / QA
        静态取证模式下回落到恒等，不挂弹动。"""
        tag = fv_normalize_tag(tag)
        if not tag or tag not in store.fv_stage_slots:
            return
        try:
            reduce = bool(fv_effect_reduce())
        except Exception:
            reduce = False
        static = getattr(store, "_fv_qa_static", False)
        z = _fv_z(tag)
        at = _fv_at(tag, tag == store.fv_speaker)
        if not (reduce or static):
            eff = fv_emphasis_bounce if kind == "emphasis" else fv_shock_bounce
            at = at + [eff]
        renpy.show("%s %s" % (tag, store.fv_stage_expr.get(tag, "neutral")),
                   at_list=at, zorder=z)

    def fv_set_expr(tag, expr):
        """QA / 剧本直改表情：归一后落表并按新表情重建在场角色。"""
        tag = fv_normalize_tag(tag)
        if tag in store.fv_stage_slots:
            store.fv_stage_expr[tag] = fv_expr_normalize(expr)
            _fv_compute_facing()
            _fv_rebuild(store.fv_speaker)

    def _fv_rebuild(focus_tag=None):
        """重排后把在场每个角色都按新席位 / 表情重建一遍，只 show 新人会导致旧人留旧席。"""
        slots = store.fv_stage_slots
        _fv_compute_facing()
        if focus_tag is None and len(slots) == 1:
            focus_tag = next(iter(slots), None)
        for t in list(slots.keys()):
            e = store.fv_stage_expr.get(t, "neutral")
            fv_hide_family(t)
            renpy.show("%s %s" % (t, e), at_list=_fv_at(t, t == focus_tag), zorder=_fv_z(t))

    def _fv_at(tag, focus):
        # 先按角色包围盒裁掉透明边，可见高度统一到 FV_TARGET_H，宽高比不变；
        # 再按槽位百分比居中、脚底贴屏底；坐标全部取整，不留浮点半像素。
        slot_name = store.fv_stage_slots.get(tag, "center")
        xc = _fv_slot_center(slot_name)
        sh = renpy.config.screen_height
        # 竖屏：脚底抬到安全底缘以上 24px，避开手机虚拟导航条 / 圆角裁切；横屏维持贴屏底。
        try:
            _fm = fw_metrics()
            if _fm["portrait"]:
                floor_y = (_fm["safe_y"] + _fm["safe_h"]) - 24.0
            else:
                floor_y = float(sh)
        except Exception:
            floor_y = float(sh)
        # QA / 弹动叠加量：_fv_qa_zoom 额外缩放，_fv_qa_yoff 额外纵向位移（px）。
        # 烘焙进既有裁切 / 定位链，复用其中心 / 底锚点，不另挂独立 Transform。
        extra_zoom = float(getattr(store, "_fv_qa_zoom", 1.0) or 1.0)
        extra_yoff = float(getattr(store, "_fv_qa_yoff", 0.0) or 0.0)
        crop = FV_SPRITE_NORM.get(tag)
        if crop:
            cx, cy, cw, ch = crop
            zoom = (FV_SPRITE_TARGET[tag] / ch) * extra_zoom
            crop_t = Transform(crop=(cx, cy, cw, ch), zoom=zoom)
        else:
            crop_t = Transform(zoom=FV_SPRITE_BASE_H / FV_SPRITE_SRC * extra_zoom)
        pos_t = Transform(xpos=int(round(xc)), ypos=int(round(floor_y)), xanchor=0.5, yanchor=1.0,
                          yoffset=extra_yoff)
        # 朝向翻转：flip=True 时水平镜像；锚点固定水平中心，避免 xzoom=-1 绕左边缘
        # 镜像把立绘甩出场外。
        flip_t = Transform(xzoom=-1.0 if store.fv_stage_flip.get(tag, False) else 1.0,
                            xanchor=0.5)
        color_t = fv_char_focus if focus else fv_char_dim
        # 震惊弹动：surprised 表情挂一次性一击回弹变换；可复用到其它强调情绪。
        expr = store.fv_stage_expr.get(tag, "neutral")
        eff_t = None
        if expr == "surprised":
            try:
                _reduce = bool(fv_effect_reduce())
            except Exception:
                _reduce = False
            _static = getattr(store, "_fv_qa_static", False)
            if not (_reduce or _static):
                eff_t = fv_shock_bounce
        at = [crop_t, pos_t, flip_t, color_t]
        if eff_t is not None:
            at.insert(2, eff_t)
        return at

    FV_FACE_CUE = {
        "surprised": ["震惊", "惊讶", "吃惊", "愣", "一怔", "呆住", "瞪大", "瞪圆",
                      "瞳孔", "没料到", "没想到", "猛地", "骤然", "僵住", "惊"],
        "angry": ["怒", "吼", "咆哮", "咬牙", "厉声", "冷声", "斥", "拍桌", "攥紧",
                  "拳头", "恼", "火气", "发狠", "逼视", "滚", "闭嘴", "混蛋"],
        "sad": ["难过", "悲", "低声", "沉默", "叹", "眼圈", "红了眼", "垂下眼",
                "苦涩", "苦笑", "发白", "发颤", "喉结", "哭", "颤"],
        "happy": ["笑", "弯眼", "弯起", "轻松", "打趣", "调侃", "咧嘴", "笑意", "温和",
                  "哈", "好耶", "太棒"],
        "shy": ["脸红", "耳根", "别开脸", "别过脸", "窘", "不好意思", "羞"],
    }

    def fv_infer_face(text):
        """从台词文本推断表情：强情绪词优先，其次终止标点/短问句。"""
        if not text:
            return None
        best, score = None, 0
        for exp, words in FV_FACE_CUE.items():
            if any(w in text for w in words):
                s = 4 if exp in ("angry", "shy") else 3
                if s > score:
                    best, score = exp, s
        if "？！" in text or "！？" in text:
            return "surprised"
        if text.rstrip().endswith("！") or "！" in text[-3:]:
            if any(w in text for w in ["笑", "好", "太", "真", "哈"]):
                return "happy"
            if any(w in text for w in ["怒", "滚", "闭嘴", "混蛋", "别"]):
                return "angry"
            if score < 3:
                return "surprised"
        if text.startswith("……") or text.startswith("..."):
            if score < 3:
                return "sad"
        if text.rstrip().endswith("？") and len(text) <= 9:
            if score < 3:
                return "surprised"
        return best

    def _fv_next_what():
        """取当前 $ fv_focus(...) 之后第一条 say 的台词文本。
        向前跳过 voice / python 等非对白节点，最多追 5 层；不碰剧本文件，只读执行栈 next 节点。"""
        try:
            node = _game.context().current
            for _ in range(5):
                node = getattr(node, "next", None)
                if node is None:
                    break
                what = getattr(node, "what", None)
                if isinstance(what, str) and what:
                    return what
        except Exception:
            pass
        return ""

    def fv_show(tag, expr=None, slot=None):
        raw = tag
        tag = fv_normalize_tag(tag)
        if expr is None:
            expr = fv_infer_face(_fv_next_what()) or FV_DEFAULT_EXPR.get(tag, "neutral")
        expr = fv_expr_normalize(expr)
        # 先撤同角色族系全部旧 entry（含历史遗留的 fv_<tag> 孤儿挂件），避免重复叠层。
        fv_hide_family(raw)
        while len(store.fv_stage_slots) >= FV_STAGE_CAPACITY:
            if fv_evict_lru_nonprot() is None:
                break
        picked = slot or fv_pick_slot()
        if picked is None:
            return
        store.fv_stage_slots[tag] = picked
        store.fv_stage_expr[tag] = expr
        store.fv_stage_face.setdefault(tag, "auto")
        fv_relayout()
        # 重排后必须把已在场的每个角色都按新槽位重建一遍：
        # 只 show 新来的那个，先前上台的角色仍停在旧槽位（典型症状就是主角被顶到中间）。
        _fv_rebuild(tag)

    def fv_focus(tag, expr=None):
        raw = tag
        tag = fv_normalize_tag(tag)
        # 主角 linmo 与其他角色同样登台；槽位由 fv_relayout 固定到最左，不被配角顶位。
        if expr is None:
            expr = fv_infer_face(_fv_next_what())
        expr = fv_expr_normalize(expr) if expr else None
        if tag not in store.fv_stage_slots:
            fv_show(tag, expr)
            return
        elif expr:
            # 同角色换表情：先撤掉旧 entry（族系双 tag + 在场遍历清扫），再 show 新图，避免旧图 / 旧变换残留。
            store.fv_stage_expr[tag] = expr
            fv_hide_family(raw)
        prev = store.fv_speaker
        store.fv_speaker = tag
        hop = (prev != tag)
        fv_relayout()
        _fv_compute_facing()
        for t in list(store.fv_stage_slots.keys()):
            e = store.fv_stage_expr.get(t, "neutral")
            # 先清旧 entry（族系 tag + 在场遍历清扫）再按新槽位 / 表情重建，杜绝重复叠层与残影。
            fv_hide_family(t)
            if t == tag:
                lst = _fv_at(t, True) + ([fv_speaker_hop] if hop else [])
            else:
                lst = _fv_at(t, False)
            renpy.show("%s %s" % (t, e), at_list=lst, zorder=_fv_z(t))

    def fv_hide(tag):
        """退场：移除槽位/表情记录，藏掉立绘（归一前别名 + 归一后 key 双 tag 都清），剩余角色自动重排。"""
        raw = tag
        tag = fv_normalize_tag(tag)
        if tag in store.fv_stage_slots:
            del store.fv_stage_slots[tag]
        store.fv_stage_expr.pop(tag, None)
        store.fv_stage_face.pop(tag, None)
        store.fv_stage_flip.pop(tag, None)
        # 族系清扫：别名与归一后 key 任一挂过 entry 都藏掉，与具体表情名无关。
        fv_hide_family(raw)
        fv_relayout()
        _fv_compute_facing()
        for t in list(store.fv_stage_slots.keys()):
            ee = store.fv_stage_expr.get(t, "neutral")
            fv_hide_family(t)
            renpy.show("%s %s" % (t, ee), at_list=_fv_at(t, False), zorder=_fv_z(t))

    def fv_set_speaker(char_id):
        store.fv_speaker = fv_normalize_tag(char_id)
        renpy.restart_interaction()







