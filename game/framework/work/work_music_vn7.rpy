# VN7_六点开炉 BGM 槽定义（2026-12-11 BGM 返修定稿；CC0 1.0，来源 G:\UrbanBeasts_Music_CC0）
# 切片归属（本部互斥切片，禁止跨部借用），共 7 首物理曲：
#   主菜单   ← oga_caravan.ogg.ogg
#   日常     ← oga_gone_fishin_by_memoraphile_CC0_0.mp3
#   悬疑/调查/夜间 ← oga_ambientmain_0.ogg
#   紧张     ← oga_8bit Bossa.mp3
#   情感/回忆/温情/隐藏结局 ← oga_ObservingTheStar.ogg
#   结局-真/尾声 ← oga_Next to You.mp3
#   孤寂/悲恸/坏结局 ← oga_BGM_Menu_1.mp3
# 授权：CC0 1.0 公有领域奉献，可商用免署名；台账见 docs\audio_license_ledger.md。
# 注意：实际播放映射以 framework/modules/ui_audio.rpy 的 FV_BGM 字典为准；本文件为槽位声明，保持向后兼容。
init offset = 4

define audio.bgm_title = "audio/bgm/bgm_title.ogg"        # 主菜单 ← oga_caravan.ogg.ogg
define audio.bgm_day = "audio/bgm/bgm_day.mp3"            # 日间/日常 ← oga_gone_fishin_by_memoraphile_CC0_0.mp3
define audio.bgm_campus = "audio/bgm/bgm_day.mp3"         # 店内日常（复用日常槽）
define audio.bgm_daily3 = "audio/bgm/bgm_day.mp3"         # 日常备选（复用日常槽）
define audio.bgm_night = "audio/bgm/bgm_investigate.ogg"  # 夜间/压抑探查 ← oga_ambientmain_0.ogg
define audio.bgm_investigate = "audio/bgm/bgm_investigate.ogg"  # 调查/悬疑 ← oga_ambientmain_0.ogg
define audio.bgm_suspense = "audio/bgm/bgm_investigate.ogg"      # 悬疑 ← oga_ambientmain_0.ogg
define audio.bgm_rain = "audio/bgm/bgm_investigate.ogg"   # 雨夜氛围（复用调查氛围槽）
define audio.bgm_urgent = "audio/bgm/bgm_urgent.mp3"     # 紧张 ← oga_8bit Bossa.mp3
define audio.bgm_memory = "audio/bgm/bgm_memory.ogg"      # 回忆/情感 ← oga_ObservingTheStar.ogg
define audio.bgm_warm = "audio/bgm/bgm_memory.ogg"         # 温情 ← oga_ObservingTheStar.ogg
define audio.bgm_reveal = "audio/bgm/bgm_memory.ogg"      # 揭示/情感 ← oga_ObservingTheStar.ogg
define audio.bgm_ending_hidden = "audio/bgm/bgm_memory.ogg" # 隐藏结局 ← oga_ObservingTheStar.ogg
define audio.bgm_lonely = "audio/bgm/bgm_menu1.mp3"       # 孤寂/悲恸 ← oga_BGM_Menu_1.mp3
define audio.bgm_grief1 = "audio/bgm/bgm_menu1.mp3"       # 悲恸 ← oga_BGM_Menu_1.mp3
define audio.bgm_ending_bad = "audio/bgm/bgm_menu1.mp3"   # 低潮分支/坏结局 ← oga_BGM_Menu_1.mp3
define audio.bgm_ending_true = "audio/bgm/bgm_ending.mp3"  # 真结局 ← oga_Next to You.mp3
define audio.bgm_coda = "audio/bgm/bgm_ending.mp3"         # 尾声 ← oga_Next to You.mp3
