# ============================================================================
#  VN7《六点开炉》· 作品配置（本工程唯一允许手写的配置文件）
#  本部独立取值：配色 / 作品标识 / 背景钩子 / 计数 / 命名全部属 VN7。
#  样式 / 点位 / 字号 / 圆角 / 间距仍由共享框架层冻结，本文件只覆盖 WORK_* 项。
# ============================================================================

# ---- 作品标识 ----
define WORK_ID = "vn7"
define WORK_SLUG = "liudiankailu"
define WORK_TITLE_ZH = "六点开炉"
define WORK_TITLE_EN = "BreadatSix"
define WORK_BUILD_NAME = "BreadatSix"
define WORK_PACKAGE = "com.sukakanger.liudiankailu"
define WORK_PUBLISHER = "SukaKanger Produced。"

# ---- P0 开局三门槛差异绑定 ----
# 现有取名屏名（回灌通用取名组件到位后切换为新组件屏名）。
define WORK_NAME_SCREEN = "fv_name_entry"
# 开局设置页底部主按钮文案（按本部凌晨开炉气质定制，七部不重复）。
define WORK_START_BUTTON = "生火，揉第一炉面"

# ---- Logo（路径参数化；七部各挂各的，不共用一张）----
define WORK_LOGO_MASK = "images/branding/logo_hq_vn7.png"
define WORK_LOGO_SRC = "images/branding/logo_hq_vn7.png"
define WORK_LOGO_W = 762
define WORK_LOGO_H = 270
define WORK_LOGO_DW = 720
define WORK_LOGO_DH = 253
define WORK_LOGO_TOP = 56
# 可见 alpha 包围盒（x, y, w, h，离线实测 SRC logo_vn7.png 1769×621：x=39 y=35 w=1690 h=547）；
# 本部为 baked 位图（自带字形 alpha，不再走 AlphaMask 蒙版合成），crop 按源图坐标取；
# 去透明边后按统一占比放大，避免透明边把可见文字撑小。
define WORK_LOGO_BBOX = (39, 35, 1690, 547)
define WORK_LOGO_CENTER_X = 0.5

# ---- 版本号档位（单一真值在 core/50_ui_version.rpy 拼合，此处只覆盖档位）----
define WORK_VERSION_MAJOR = 1
define WORK_VERSION_YEAR = 2026
define WORK_VERSION_CHAPTERS = 28
define WORK_VERSION_PATCH = 2
define WORK_VERSION_STAGE = "5-beta"

# ---- 主题配色（11 令牌；键名沿用令牌层约定，取值为 VN7 本部自有配色）----
define WORK_PALETTE = {
    "FV_GOLD":      "#d9944e",
    "FV_GOLD_SOFT": "#E1AC75",
    "FV_GOLD_DIM":  "#986837",
    "FV_INK":       "#f0e2cb",
    "FV_DIM":       "#b49b7c",
    "FV_FAINT":     "#756551",
    "FV_PANEL":     "#2a211a",
    "FV_PANEL_HI":  "#3a2c21",
    "FV_PAPER":     "#d2ae80",
    "FV_PAPER_HI":  "#D7B88F",
    "FV_PAPER_INK": "#2b2118",
}

# ---- 剧情 / 角色钩子 ----
define WORK_DEFAULT_PLAYER = "麦景和"
define WORK_NAME_PREFIX = ""
define WORK_PROTAG_TAG = "maijinghe"
define WORK_NAME_TO_TAG = {
    "麦景和": "maijinghe",
    "贺铮":   "hezheng",
    "常昱":   "changyu",
    "白岩":   "baiyan",
    "胡远":   "huyuan",
    "石锐":   "shirui",
}
define WORK_BUST_CROP = {
    "baiyan": (421, 58, 380, 380),
    "changyu": (776, 58, 380, 380),
    "huyuan": (590, 56, 396, 396),
    "maijinghe": (550, 50, 467, 467),
    "hezheng": (573, 47, 490, 490),
    "shirui": (432, 35, 620, 620),
}

# ---- 背景钩子（指向本部 images_bg.rpy 已入库的背景标签；cover 适配在框架层）----
define WORK_BG_DAY = "bg vn7_老店堂"
define WORK_BG_NIGHT = "bg vn7_老店堂"
define WORK_BG_MENU_DAY = "bg vn7_老店堂"
define WORK_BG_MENU_NIGHT = "bg vn7_老店堂"
define WORK_BG_LOADING = "bg vn7_老店堂"

define WORK_TYPE_SOUND_ENABLED = False
# 逐字打字音绑定（素材全部取自本部既有 audio/ui，不新生成）；留空列表 = 静音。
define WORK_TYPE_TICKS = ["audio/ui/type_1.wav", "audio/ui/type_3.wav"]
define WORK_TYPE_TICK_VOLUME = 0.22

# ---- 发行 / 社交外链（七部统一版式；无独立发行页时走 VLink 兜底）----
define WORK_URL_VLINK  = "https://vlink.cc/sukakanger"
define WORK_URL_ITCH   = ""   # 独立发行页；留空则自动用 VLink 兜底
define WORK_URL_GITHUB = "https://github.com/SukaKanger/VN7-BreadAtSix"
define WORK_URL_BILI   = "https://space.bilibili.com/"
define WORK_URL_AFDIAN = "https://afdian.com/a/sukakanger"
define WORK_URL_DOUYIN = "https://www.douyin.com/"
define WORK_URL_YUEDONG = ""  # 悦动字体：既有工程/配置未检索到精确链接，先挂同风格按钮记为待补

# ---- 计数口径：必须在 core init -6 读取前生效，故用 init -50 提前赋值 ----
init -50 python:
    store.WORK_VERSION_MAJOR    = 1
    store.WORK_VERSION_YEAR     = 2026
    store.WORK_VERSION_CHAPTERS = 28
    store.WORK_VERSION_PATCH     = 2
    store.WORK_VERSION_STAGE     = "5-beta"
    store.WORK_CHAPTER_TOTAL = 28
    store.WORK_CG_TOTAL      = 30
    store.WORK_ENDING_TOTAL  = 7
