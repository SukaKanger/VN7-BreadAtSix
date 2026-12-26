# ============================================================
#  VN3《光蚀之处》• 音效 / BGM 槽预编译
#  使用方式：play audio.sfx_<slot> / play audio.bgm_<slot>
#  正式音频同路径覆盖即可。
# ============================================================

init offset = 1

# 当前 BGM 槽位跟随存档；读档后由 after_load 重放，避免读档进游戏后音乐通道是空的。
default fv_bgm_key = None
default fv_last_bgm_error = None

define audio.sfx_door_open = "audio/sfx/door_open.wav"
define audio.sfx_door_slam = "audio/sfx/door_slam.wav"
define audio.sfx_lock_turn = "audio/sfx/lock_turn.wav"
define audio.sfx_footsteps = "audio/sfx/footsteps.wav"
define audio.sfx_paper_rustle = "audio/sfx/paper_rustle.wav"
define audio.sfx_phone_vibrate = "audio/sfx/phone_vibrate.wav"
define audio.sfx_recording_noise = "audio/sfx/recording_noise.wav"
define audio.sfx_impact = "audio/sfx/impact.wav"
define audio.sfx_glass_crack = "audio/sfx/glass_crack.wav"
define audio.sfx_wind = "audio/sfx/wind.wav"
define audio.sfx_rain = "audio/sfx/rain.wav"
define audio.sfx_heartbeat = "audio/sfx/heartbeat.wav"
define audio.sfx_chair_scrape = "audio/sfx/chair_scrape.wav"
define audio.sfx_keys_jingle = "audio/sfx/keys_jingle.wav"
define audio.sfx_alarm = "audio/sfx/alarm.wav"
define audio.sfx_breath = "audio/sfx/breath.wav"

# BGM 槽已移交 framework/work/work_music_vn7.rpy（第三方 CC0 素材入库，2026-11-30）
# 全部 BGM 为第三方 CC0 1.0 / 公有领域曲目（素材自身许可，非项目本体许可）。
# 来源、许可原文与哈希台账见 docs/audio_license_ledger.md；项目本体许可见根目录 LICENSE（MIT）。


init python:

    # 注意：本块禁止写裸 `import renpy.audio.music`。init python 以 store 为命名空间，
    # 裸包导入会把 store.renpy（导出代理，挂 music/context/load_module/has_screen 等一级别名）
    # 覆盖成纯 renpy 包，导致 common 层 00mixers/00library/00start 报 AttributeError。
    # 需要子模块时用 `from renpy.audio import music as _music` 别名形式，不触碰 store.renpy。
    from renpy.audio import music as _music

    # 场景 → 曲目（2026-12-11 BGM 返修定稿；本部互斥切片，CC0 1.0，共 7 首物理曲）。
    # 主菜单 caravan / 日常 gone_fishin / 悬疑调查 ambientmain / 紧张 8bit Bossa /
    # 情感 ObservingTheStar / 结局 Next to You / 孤寂悲恸坏结局 BGM_Menu_1。
    # 结局三槽：true=Next to You、hidden=ObservingTheStar、bad=BGM_Menu_1（三首不同物理文件）。
    FV_BGM = {
        # 主菜单
        "title":         "audio/bgm/bgm_title.ogg",
        # 日常（店内 / 日间 / 日常备选，同曲复用）
        "day":           "audio/bgm/bgm_day.mp3",
        "campus":        "audio/bgm/bgm_day.mp3",
        "daily3":        "audio/bgm/bgm_day.mp3",
        # 悬疑 / 调查 / 夜间压抑 / 雨夜氛围（同曲复用）
        "investigate":   "audio/bgm/bgm_investigate.ogg",
        "suspense":      "audio/bgm/bgm_investigate.ogg",
        "night":         "audio/bgm/bgm_investigate.ogg",
        "rain":          "audio/bgm/bgm_investigate.ogg",
        # 紧张
        "urgent":        "audio/bgm/bgm_urgent.mp3",
        # 情感 / 回忆 / 温情 / 揭示（隐忍摊牌）/ 隐藏结局收束（同曲复用）
        "memory":        "audio/bgm/bgm_memory.ogg",
        "warm":          "audio/bgm/bgm_memory.ogg",
        "reveal":        "audio/bgm/bgm_memory.ogg",
        "ending_hidden": "audio/bgm/bgm_memory.ogg",
        # 孤寂 / 悲恸 / 低潮分支（坏结局，同曲复用）
        "lonely":        "audio/bgm/bgm_menu1.mp3",
        "grief1":        "audio/bgm/bgm_menu1.mp3",
        "ending_bad":    "audio/bgm/bgm_menu1.mp3",
        # 结局圆满 / 尾声
        "ending_true":   "audio/bgm/bgm_ending.mp3",
        "coda":          "audio/bgm/bgm_ending.mp3",
    }

    def fv_bgm(key, fade=1.5, fadeout=None, volume=0.55):
        """切 BGM：同一首不重开；缺文件静默跳过；交叉淡入淡出。
        fade=fadein 秒；fadeout 缺省同 fade；volume 只限 music 通道，voice 通道不动。
        常规场景 fade=1.5；冲击/紧迫 fade=0.6；结局收束 fade=2.0。"""
        path = FV_BGM.get(key, key)
        if not path:
            return False
        try:
            if not renpy.loadable(path):
                alt = path[:-4] + (".mp3" if path.lower().endswith(".ogg") else ".ogg")
                if renpy.loadable(alt):
                    path = alt
                else:
                    return False
            store.fv_bgm_key = key
            cur = _music.get_playing(channel="music")
            if cur:
                norm = str(cur).replace("\\", "/")
                if norm == path or norm.endswith("/" + path) or norm.endswith(path):
                    return True
            _music.play(path, channel="music", loop=True,
                             fadein=fade, fadeout=(fade if fadeout is None else fadeout),
                             relative_volume=volume)
            return True
        except Exception as e:
            store.fv_last_bgm_error = "%r (%r)" % (path, e)
            return False

    def fv_bgm_resume():
        """读档后恢复当前章节 BGM；没有记录（老存档 / 主菜单）则不动。"""
        key = getattr(store, "fv_bgm_key", None)
        if key:
            return fv_bgm(key, fade=0.0)
        return False

    def fv_bgm_stop(fade=1.5):
        """静默 BGM 通道：当前在播才淡出停止；无在播曲目时静默跳过。
        供结局场景尾部收尾使用，不参与同曲幂等判断。"""
        try:
            if _music.get_playing(channel="music"):
                _music.stop(channel="music", fadeout=fade)
            return True
        except Exception:
            return False


label after_load:
    # 读档时 Ren'Py 不保证 music 通道恢复到存档时的曲目；按存档里的 fv_bgm_key 重放。
    $ fv_bgm_resume()
    return
