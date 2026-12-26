# ============================================================================
#  VN7《六点开炉》· 28 槽位 CG 判定注册表（本轮复核定稿）
#  ----------------------------------------------------------------------------
#  状态口径：
#    ready   可挂：名册 / 身份 / 道具 / 节拍 / 时段复核站得住，直接随对白节拍入正文；
#    soft    微调后挂：同人同章，仅道具措辞 / 动作 / 光线一句对齐（单章 ≤5%），
#             不动走向 · 关系 · 伏笔 · 路由；
#    blocked 锁定：物种 / 固定兵器 / 身份状态 / 在场名录 / 证据链 / 阶段次序冲突，
#             正文零出场，仅画廊锁定态；冲突点逐张记在 note，不改设定。
#  焦点表 WORK_CG_FOCUS 供全屏查看器 16:9 裁切取用；left/center/right 理由见 reason。
#  解锁闸门：work_cg_unlock() 只写 ready/soft；blocked 一律拒绝写入持久化集合。
# ============================================================================

init offset = 2

init python:

    WORK_CG_REGISTRY = {
        "cg01": {
            "status": "ready", "chapter": "CH2", "speaker": "麦景和",
            "anchor": "六点整开炉，今日面包：白吐司十二个。",
            "focus": "center",
            "focus_reason": "熊揉面双手与案板居左中轴，炉火在右后景，中焦保操作区。",
            "note": "四点半夜备时段与六点起炉口径相容；按图面时段反推描写，不改主线时间线。",
        },
        "cg02": {
            "status": "soft", "chapter": "CH2", "speaker": "贺铮", "anchor": "街口没晃影子，风往东去，可以起火。",
            "focus": "right",
            "focus_reason": "狼靠前居右，熊在后左；右焦保前景狼。",
            "note": "接线：贺铮留夜到清晨，帮抬卷帘探街；与清晨开市帧错开为探街节拍。",
        },
        "cg03": {
            "status": "soft", "chapter": "CH8", "speaker": "石锐",
            "anchor": "士兵双份，按条例。",
            "focus": "center",
            "focus_reason": "熊与常昱分据柜台左右，排队群像居中后景，中焦保柜台交接。",
            "note": "名册含常昱；队列物种为群像；光线/排队密度一句对齐，不改走向关系。",
        },
        "cg04": {
            "status": "soft", "chapter": "CH4", "speaker": "",
            "anchor": "常昱把面团托上木板，往炉口送。",
            "focus": "center",
            "focus_reason": "熊居前中轴、常昱右后递杆，中焦保炉门与合力动作。",
            "note": "CH4 名册含二人；动作与托面上板节拍一句对齐。",
        },
        "cg05": {
            "status": "soft", "chapter": "CH20", "speaker": "麦景和", "anchor": "包拆开看了再回话，秤先别挂在柜台上。",
            "focus": "center",
            "focus_reason": "熊左、兜帽者右，中焦保柜台交接。",
            "note": "接线：腰挂手提秤/钩/布袋归兜帽换货联络人；物种按狼形联络人落位，不挂胡远专属道具。",
        },
        "cg06": {
            "status": "soft", "chapter": "CH4", "speaker": "麦景和",
            "anchor": "钉稳就行，字认得出，店就还在。",
            "focus": "right",
            "focus_reason": "熊在梯上居右上，常昱左下扶梯；右焦保高处招牌与熊。",
            "note": "本轮补写相容节拍救活：角色(麦/常)、道具(木梯/锈招牌)、日间门头时段与画面相容；原仅缺事件锚点，不改走向关系。",
        },
        "cg07": {
            "status": "soft", "chapter": "CH8", "speaker": "麦景和",
            "anchor": "表序即法，改表需两人签名。",
            "focus": "center",
            "focus_reason": "熊俯案居中轴，账本双手为视觉中心，中焦。",
            "note": "大开本账本道具口径对齐配给表/温度记录本/赊账本。",
        },
        "cg08": {
            "status": "soft", "chapter": "CH15", "speaker": "麦景和", "anchor": "打个盹，炉边我盯着，有响动我推你。",
            "focus": "left",
            "focus_reason": "坐者居左、熊立右；左焦保坐者背影与炉边角落。",
            "note": "接线：炉边坐者改为守夜的贺铮（狼形），木椅入场景；不再对应老纪犬形与收音机道具。",
        },
        "cg09": {
            "status": "soft", "chapter": "CH11", "speaker": "麦景和", "anchor": "粉干，能接一发；潮的那袋另搁，不进种罐。",
            "focus": "center",
            "focus_reason": "熊左、兜帽狼右，中焦保面粉检验动作。",
            "note": "接线：场景改回店内炉边验粉，兜帽联络人扎面袋；不再要求超市废墟与狐形在场。",
        },
        "cg10": {
            "status": "ready", "chapter": "CH5", "speaker": "白岩",
            "anchor": "麦景和，药按名单发，不进你的柜。",
            "focus": "left",
            "focus_reason": "白岩左立放药袋，熊右坐仰头；左焦保医护手部与药袋。",
            "note": "医护、药箱、绷带要素与 CH5 名册(麦景和、白岩)吻合。",
        },
        "cg11": {
            "status": "soft", "chapter": "CH4", "speaker": "麦景和",
            "anchor": "归炉子。谁守炉谁管。今晚你守炉。",
            "focus": "center",
            "focus_reason": "常昱前中轴持钩盯炉，熊左后旁观；中焦保常昱与炉火。",
            "note": "接手掌炉节拍吻合；与托面上板动作一句对齐。",
        },
        "cg12": {
            "status": "soft", "chapter": "CH6", "speaker": "常昱", "anchor": "算盘这档数和账上对得上，九十二斤上下。",
            "focus": "center",
            "focus_reason": "熊左拨算盘、常昱右按账本纸；中焦保案面交接。",
            "note": "接线：在场改麦景和+常昱；记账道具为柜面旧算盘，替代双杆秤口径。",
        },
        "cg13": {
            "status": "soft", "chapter": "CH21", "speaker": "贺铮",
            "anchor": "记号在条子上，多走一刻钟，道上没别的脚印。",
            "focus": "center",
            "focus_reason": "熊左卷帘、狼右递单据；中焦保门口交接。",
            "note": "本轮补写相容节拍救活：角色(麦/贺)、门口递条子事由与画面相容；原仅缺事件锚点，不改走向关系。",
        },
        "cg14": {
            "status": "soft", "chapter": "CH12", "speaker": "白岩",
            "anchor": "麦景和，我要的是量，不是人情。",
            "focus": "left",
            "focus_reason": "白岩左递单、熊右指认；左焦保单据与医护。",
            "note": "单据口径复查单对齐伤员名单纸/愈合数据；诊所陈设一句对齐。",
        },
        "cg15": {
            "status": "soft", "chapter": "CH16", "speaker": "贺铮", "anchor": "披上不耽误听动静，袖子我挽上去。",
            "focus": "center",
            "focus_reason": "熊左、狼右共持外套；中焦保两人与物件。",
            "note": "接线：绿外套改为仓库存的夹棉旧工衣（御寒交接），不入士兵建制线，不属证据链军品。",
        },
        "cg16": {
            "status": "soft", "chapter": "CH9", "speaker": "常昱", "anchor": "闸落了，炉里这点火不靠电，撑得到天亮。",
            "focus": "center",
            "focus_reason": "熊左扳闸、常昱中持手电、兜帽者右擦门；中焦保中间光源与三人关系。",
            "note": "接线：补夜检扳闸/手电照炉节拍；第三人落位兜帽联络人擦侧门，身份明确。",
        },
        "cg17": {
            "status": "ready", "chapter": "CH17", "speaker": "麦景和",
            "anchor": "黑板记欠，下炉先补，补完再轮新账。",
            "focus": "left",
            "focus_reason": "熊左写黑板，黑板在右；左焦保熊的书写动作与侧身。",
            "note": "CH17 正文黑板记欠节拍与单人构图吻合。",
        },
        "cg18": {
            "status": "soft", "chapter": "CH18", "speaker": "麦景和",
            "anchor": "它们也认这口热气。",
            "focus": "center",
            "focus_reason": "熊左持杯、常昱右擦空桌；中焦保两人与空店堂。",
            "note": "对齐为擦铲/守夜整备；马克杯、空桌擦拭为正文未提及物件，一句收束。",
        },
        "cg19": {
            "status": "soft", "chapter": "CH17", "speaker": "麦景和",
            "anchor": "一人一块。谁多拿，明天就没人开炉。",
            "focus": "center",
            "focus_reason": "熊居中递袋，两侧兜帽顾客左右外扩；中焦保窗口交接。",
            "note": "一人一块切分口径一句对齐；两侧兜帽为群像顾客。",
        },
        "cg20": {
            "status": "soft", "chapter": "CH21", "speaker": "常昱",
            "anchor": "破袋单独搁一边，好粉先过秤，潮的掺不得种。",
            "focus": "center",
            "focus_reason": "熊左、常昱右共提破袋；中焦保两人与袋口扬尘。",
            "note": "本轮补写相容节拍救活：角色(麦/常)、店外卸破袋扬尘与画面相容；定位为进货卸袋，不混入店内验盐/起种与 CH11 潮粉判废口径。",
        },
        "cg21": {
            "status": "soft", "chapter": "CH14", "speaker": "石锐",
            "anchor": "六点前到门。跟我的，四点集合。",
            "focus": "left",
            "focus_reason": "贺铮左指点名册，熊右旁看；左焦保狼爪尖与名册纸。",
            "note": "名册口径对齐撤离名单/广播证据；前景狼为贺铮，发言口径与名册一句对齐。",
        },
        "cg22": {
            "status": "soft", "chapter": "CH23", "speaker": "常昱", "anchor": "板垫稳了再使劲，别让炉口的雨丝落进去。",
            "focus": "center",
            "focus_reason": "熊左推炉、狼中后撑伞、常昱前右蹲；中焦保搬炉重心。",
            "note": "接线：转运物改为备用炭炉（非固定主烤炉）；主烤炉仍留店内不可搬；在场麦/贺/常昱。",
        },
        "cg23": {
            "status": "soft", "chapter": "CH19", "speaker": "白岩", "anchor": "桌子靠墙，伤员有地方靠，药箱不进面账。",
            "focus": "center",
            "focus_reason": "熊左移长桌、兜帽狼中移凳、白岩右置药箱；中焦保三人布置。",
            "note": "接线：店内腾出临时医务角，在场麦景和+兜帽联络人+白岩；挪桌摆凳为医务角布置。",
        },
        "cg24": {
            "status": "soft", "chapter": "CH18", "speaker": "常昱", "anchor": "旧账烧了，新账从明天那一炉起记。",
            "focus": "left",
            "focus_reason": "常昱前左持纸卷入炉，熊后右持钩；左焦保焚纸手部与炉口。",
            "note": "接线：执行者改为常昱（虎形），焚化物为旧账纸卷副本；不再是撒底粉、执行者贺铮。",
        },
        "cg25": {
            "status": "soft", "chapter": "CH25", "speaker": "白岩",
            "anchor": "白岩把名单纸摊在膝头，麦景和指到哪一行，石锐跟着念到哪一行。",
            "focus": "right",
            "focus_reason": "白岩左持名单纸摊膝、麦景和中指名单逐行点数、伤员石锐右手吊三角巾落座；中焦保凌晨黑平台点名关系。",
            "note": "对齐第二十五章平台点名节拍；原封门线/步枪挡门/白天逆光要素无正文对应，已清出；伤员三角巾伤情来源见规格登记后置(审查稿 8.2.4)。",
        },
        "cg26": {
            "status": "blocked", "chapter": "CH26", "speaker": "", "anchor": "",
            "focus": "center",
            "focus_reason": "熊左背影、常昱右持黄外套；中焦保两人与卷帘半降的店门。",
            "note": "零出场、占位未接入：静态/动态素材已备，正文无 show/call，仅 ch26 一行注释；待开市前门外观望节拍落定后再接线。",
        },
        "cg27": {
            "status": "soft", "chapter": "CH28", "speaker": "常昱",
            "anchor": "罐子给店里。炉我接着掌。",
            "focus": "center",
            "focus_reason": "六人围炉成环，炉火光居中；中焦保围炉关系。",
            "note": "动作/道具对齐为轮流放狗牌、秤砣、名单纸、地图、雨衣补丁、温度计上桌；群像物种逐个复核。",
        },
        "cg28": {
            "status": "soft", "chapter": "CH27", "speaker": "麦景和",
            "anchor": "第一块不出售。拿好，明天六点再来。",
            "focus": "center",
            "focus_reason": "熊左卷帘、常昱右托面包盘；中焦保门口开市与首盘面包。",
            "note": "第二位常昱与 CH27 占位名册(麦景和、白岩)一句对齐，或挂 CH28 次晨开市。",
        },
    }

    WORK_CG_FOCUS = {
        cid: (entry["focus"], entry["focus_reason"])
        for cid, entry in WORK_CG_REGISTRY.items()
    }

    def fv_cg_entry(cid):
        return WORK_CG_REGISTRY.get(cid)

    def fv_cg_status(cid):
        entry = WORK_CG_REGISTRY.get(cid)
        return entry["status"] if entry else "blocked"

    def fv_cg_mountable(cid):
        return fv_cg_status(cid) in ("ready", "soft")

    def fv_cg_blocked(cid):
        return fv_cg_status(cid) == "blocked"

    def fv_cg_mount_list():
        return [cid for cid in WORK_CG_REGISTRY if fv_cg_mountable(cid)]

    def fv_cg_blocked_list():
        return [cid for cid in WORK_CG_REGISTRY if fv_cg_blocked(cid)]

    def fv_cg_unlocked(cid):
        # blocked 在画廊层即锁定，不读取持久化集合，杜绝旧预览残留解锁。
        if not fv_cg_mountable(cid):
            return False
        return cid in (persistent.vn7_cg or set())

    def work_cg_unlock(cid):
        # 正文节拍解锁入口：blocked 一律拒绝写入，保证正文零出场。
        if not fv_cg_mountable(cid):
            return False
        bag = set(persistent.vn7_cg or set())
        bag.add(cid)
        persistent.vn7_cg = bag
        return True

    # b_gallery 修复：去掉 init 阶段全量预解锁；旧演示版白名单按版本号清一次，
    # 只保留可挂槽位（blocked 残留编号仍过滤掉），之后只随正文 work_cg_unlock 累积。
    if getattr(persistent, "fv_cg_bag_v1", None) is None:
        persistent.vn7_cg = set()
        persistent.fv_cg_bag_v1 = True
    _cg_bag = {x for x in (persistent.vn7_cg or set()) if fv_cg_mountable(x)}
    persistent.vn7_cg = _cg_bag
