# ============================================================
#  VN7《六点开炉》真互斥双线 + 三结局 · 样板接线（2026-12-03）
#  ------------------------------------------------------------
#  · 本文件为样板层：在既有 28 章单链之外，接入一条从早期/中期
#    真正分叉的互斥线，A/B 两线各跑两个实质不同的场景，再各自
#    落到不同结局；第三结局由 B 线内的次级互斥选择触发。
#  · 真互斥口径：分叉后背景不同、在场主角不同、事件不同、结局不同；
#    不靠终局菜单或结局文本换皮制造差异。
#  · 美术：中途分叉不配新 CG，全部用现有背景 + 主角立绘 + 演出；
#    结局 CG 槽位先接线，素材未到位时自动回落现有静态 CG / 背景立绘。
#  · 红线：不新增立绘、不启用 blocked CG、不引入配角立绘、不跑 TTS。
#  · 取证：WIRE_QA=1 时 _wire_shot 落盘到 CLONE_QA_DIR。
#  · label 独立前缀，不与主线 story_wire 既有 label 重名；结局末尾
#    走本文件自带清场收尾 vn7_s_cleanup，不跳进主线旧结局链。
# ============================================================

init offset = 20

default flag_route = ""
default flag_route_c = False

# ---- QA / 调试入口（warp 定位；正式分叉在 ch05 末尾接入） ----
label vn7_sample_probe:
    $ fv_stage_reset()
    $ renpy.config.skipping = None
    $ preferences.skip_unseen = False
    $ renpy.config.modal_blocks_pause = False
    jump vn7_sample_intro

label vn7_sample_probe_b:
    $ fv_stage_reset()
    $ renpy.config.skipping = None
    $ preferences.skip_unseen = False
    $ renpy.config.modal_blocks_pause = False
    jump vn7_route_b

label vn7_sample_probe_c:
    $ fv_stage_reset()
    $ renpy.config.skipping = None
    $ preferences.skip_unseen = False
    $ renpy.config.modal_blocks_pause = False
    jump vn7_route_c

# ---------- 分叉现场（共同前置） ----------
label vn7_sample_intro:
    $ fv_bgm("suspense")
    scene bg vn7_老店堂
    $ fv_focus("maijinghe", "neutral")
    show screen say(None, "白岩背着药箱从后门走了，店里一下静下来，只剩炉膛压着半格火。麦景和合上记录本压到秤砣底下，抬眼看了看身边两个人。")
    $ fv_focus("hezheng", "serious")
    show screen say("贺铮", "东口隧道我摸过一遍，平台那段还有灯。再不走，天一亮灰霾起来，路就更难认。")
    $ fv_focus("changyu", "neutral")
    show screen say("常昱", "面种和火种都在地窖和炉里，我守着店能行。师傅你要去枢纽，店里交给我。")
    $ fv_focus("maijinghe", "serious")
    show screen say("麦景和", "眼下就两条路：要么留下看住炉火，要么跟贺铮去枢纽那边探个虚实。怎么选，你们给我个准话。")
    if wire_auto:
        $ flag_route = "a"
        jump vn7_route_a
    else:
        menu:
            "留下守店：炉火和面种不能离人，我跟常昱把店守住。":
                $ flag_route = "a"
                jump vn7_route_a
            "跟贺铮走隧道：去铁路枢纽找收容点，看看那边能不能落脚。":
                $ flag_route = "b"
                jump vn7_route_b

# ============================================================
#  A 线 · 守炉留店
#  A1 后厨烤炉区（麦景和 / 常昱）→ A2 地窖（麦景和 / 常昱）
#  结局 A「炉灯不灭」老店堂（麦景和 / 常昱）
# ============================================================
label vn7_route_a:
    $ flag_route = "a"

    # ---- A1 后厨烤炉区 ----
    $ fv_bgm("day")
    scene bg vn7_后厨烤炉区
    $ fv_focus("maijinghe", "neutral")
    $ fv_focus("changyu", "neutral")
    show screen say(None, "后厨只靠炉膛那点光。常昱把最后一罐老面抱到炉边砖台上，湿布先揭一半，酸气飘出来，他忍住没急着开盖。")
    $ fv_focus("changyu", "serious")
    show screen say("常昱", "这罐是陈记的老种，启了封就得一发接一发，中间断了温就废。")
    $ fv_focus("maijinghe", "neutral")
    show screen say("麦景和", "我知道。今晚先听声，酸得正就加一点碱，别一次下多。")
    show screen say(None, "两人围着炉子把炭火重新压过一遍，添了半铲煤，风门收小半格。火苗矮下去又稳住，炉壁存住热，够撑到明早六点第一炉。")
    if WIRE_QA:
        $ renpy.pause(0.8, hard=True)
        $ _wire_shot("route_a1.png")

    # ---- A2 地窖 ----
    scene bg vn7_地窖
    $ fv_focus("maijinghe", "neutral")
    $ fv_focus("changyu", "neutral")
    show screen say(None, "地窖比店里低好几度，麦景和提灯先下到第六级台阶。常昱跟在后头，把土豆筐、盐袋、面种罐一一点过去，灯苗贴着井壁晃。")
    $ fv_focus("maijinghe", "serious")
    show screen say("麦景和", "土豆十一筐零半筐，盐两袋，面种三罐。账都在本子上，你每天开罐放一次气，酸了就记下来。")
    $ fv_focus("changyu", "neutral")
    show screen say("常昱", "门我来锁，梯口那块砖压住。有人下来，先听脚步声再应声。")
    show screen say(None, "两人把地窖口木板盖好，梯子靠回墙边。麦景和最后看一眼那几筐土豆，转身上楼，脚步放得很慢，怕惊动底下存着的东西。")
    if WIRE_QA:
        $ renpy.pause(0.8, hard=True)
        $ _wire_shot("route_a2.png")
    jump vn7_proto_end_a

label vn7_proto_end_a:
    $ fv_unlock_ending("end_a_hold")
    $ fv_bgm("ending_true", fade=2.0)
    scene bg vn7_老店堂
    $ fv_focus("maijinghe", "neutral")
    $ fv_focus("changyu", "neutral")
    show screen say(None, "天快亮的时候，老店堂的炉火还没断。常昱守在炉边掀开醒发箱看了一眼，面团正好醒开，麦景和在旁边记完最后一行炉温。")
    $ fv_focus("maijinghe", "neutral")
    show screen say("麦景和", "六点这炉，咱们守住了。外头怎么样先不管，这条街的规矩，今天没断。")
    $ fv_focus("changyu", "neutral")
    show screen say("常昱", "师傅，下一炉我来掌，你去靠一会儿。")
    # 结局 CG：复用现有 cg28 的收束思路；图未到位则保留背景 + 立绘演出。
    if renpy.loadable("images/cg/cg28.png"):
        show cg28 at cg_push_slow zorder 100
    show screen say(None, "炉火压着半格，桌上物件一件没乱。守到天亮的人没走，店也还在原地，炉温记进本子，明早六点照常开第一炉。")
    if WIRE_QA:
        $ renpy.pause(0.8, hard=True)
        $ _wire_shot("end_a.png")
    hide cg28
    jump vn7_s_cleanup

# ============================================================
#  B 线 · 随路撤枢纽
#  B1 后门后巷（麦景和 / 贺铮）→ B2 隧道岔道口（麦景和 / 贺铮 / 石锐）
#  次级互斥：继续去枢纽 → 结局 B；折返带面种 → 第三结局 C
# ============================================================
label vn7_route_b:
    $ flag_route = "b"

    # ---- B1 后门后巷 ----
    $ fv_bgm("lonely")
    scene bg vn7_后门后巷
    $ fv_focus("maijinghe", "neutral")
    $ fv_focus("hezheng", "serious")
    show screen say(None, "后门后巷结着薄冰，贺铮踩碎一块先停下，招手让麦景和贴墙跟上。两边铺子都关着门，风顺墙根往里灌，两人脚步压得很轻。")
    $ fv_focus("hezheng", "serious")
    show screen say("贺铮", "贴墙走，别踩窨井盖。前头垃圾站绕北边，多二十步，避开那三只晃悠的。")
    $ fv_focus("maijinghe", "neutral")
    show screen say("麦景和", "记号我来画，墙根留个粉笔箭头，回头认路用。")
    show screen say(None, "麦景和摸出半截粉笔，在墙根画三道短杠，再画个朝东的箭头，吹掉指头上的灰。两人贴南墙往东走，灰霾里铁锈味一阵一阵飘过来。")
    if WIRE_QA:
        $ renpy.pause(0.8, hard=True)
        $ _wire_shot("route_b1.png")

    # ---- B2 隧道岔道口 ----
    scene bg vn7_隧道岔道口
    $ fv_focus("maijinghe", "neutral")
    $ fv_focus("hezheng", "serious")
    $ fv_focus("shirui", "neutral")
    show screen say(None, "岔道口墙面潮得发黑，石锐从东侧岔道押后归队，短刀别在臂弯里。他报完东侧无异动，把肩上绳换到左手，退到两人身后站定。")
    $ fv_focus("shirui", "serious")
    show screen say("石锐", "东口能走人，西口塌了半边。我数过脚印，就一趟，跟咱们同方向。")
    $ fv_focus("hezheng", "neutral")
    show screen say("贺铮", "平台那段还有灯，顺着轨道走两百步就到。")
    show screen say(None, "手电光压得很低，只照脚面前半米。三个人在岔道口站了一小会儿，听了听两头的动静，水滴从管顶落下来，一声隔一声，没人先开口。")
    if WIRE_QA:
        $ renpy.pause(0.8, hard=True)
        $ _wire_shot("route_b2.png")

    # ---- 次级互斥：去枢纽 / 折返带面种 ----
    if wire_auto:
        jump vn7_proto_end_b
    else:
        menu:
            "继续随队往枢纽走，先到平台会合。":
                jump vn7_proto_end_b
            "折返回店，把地窖里的面种带上再走。":
                $ flag_route_c = True
                jump vn7_route_c

label vn7_proto_end_b:
    $ fv_unlock_ending("end_b_hub")
    $ fv_bgm("ending_bad")
    scene bg vn7_铁路枢纽安全区
    $ fv_focus("maijinghe", "neutral")
    $ fv_focus("hezheng", "serious")
    $ fv_focus("shirui", "neutral")
    show screen say(None, "枢纽安全区雨丝斜落，临时炉点起一堆火，围着七八个背包袱的人。贺铮上前报人数，石锐守入口，麦景和卸下背包清点盐和土豆。")
    $ fv_focus("maijinghe", "neutral")
    show screen say("麦景和", "店那边是常昱守着，我们这边先把人收拢。炉点不能灭，跟店里一个道理。")
    $ fv_focus("hezheng", "neutral")
    show screen say("贺铮", "道口今晚有灯，明天再探往东那条线。")
    # 结局 CG：复用现有 cg28 收束思路；图未到位则保留背景 + 立绘演出。
    if renpy.loadable("images/cg/cg28.png"):
        show cg28 at cg_push_slow zorder 100
    show screen say(None, "人在临时炉边聚齐，老店留在身后那条巷子里。路总算走出来了，店里的钟点只能先记在本子上，等下回再点。")
    if WIRE_QA:
        $ renpy.pause(0.8, hard=True)
        $ _wire_shot("end_b.png")
    hide cg28
    jump vn7_s_cleanup

# ============================================================
#  第三结局 C · 重建新店堂（B 线次级选择触发，专属新增 CG 槽位）
#  安全区新面包店堂（麦景和 / 常昱 / 白岩）
# ============================================================
label vn7_route_c:
    $ flag_route_c = True
    $ fv_bgm("warm")
    scene bg vn7_安全区新面包店堂
    $ fv_focus("maijinghe", "neutral")
    $ fv_focus("changyu", "neutral")
    $ fv_focus("baiyan", "neutral")
    show screen say(None, "过了些日子，安全区腾出一间临街小屋，常昱砌好新砖炉，白岩把医疗包搁到隔开刀的柜台角。麦景和推门进来，抱着老店那罐面种。")
    $ fv_focus("changyu", "neutral")
    show screen say("常昱", "师傅，炉我生上了，面种一接上，新店堂就能开第一炉。")
    $ fv_focus("baiyan", "neutral")
    show screen say("白岩", "名单跟人过来了，伤员我这边接着看。药账不混面账，老规矩。")
    if WIRE_QA:
        $ renpy.pause(0.8, hard=True)
        $ _wire_shot("route_c1.png")
    jump vn7_proto_end_c

label vn7_proto_end_c:
    $ fv_unlock_ending("end_c_rebuild")
    $ fv_bgm("ending_hidden", fade=2.0)
    scene bg vn7_安全区新面包店堂
    $ fv_focus("maijinghe", "neutral")
    $ fv_focus("changyu", "neutral")
    $ fv_focus("baiyan", "neutral")
    show screen say(None, "新店堂的第一炉慢慢胀起来，裂口冒着白汽。三个人各守各的位置，炉火重新亮起来的时候，这条街上又有了一个六点开门的地方。")
    # 第三结局专属新增 CG（外包）：素材未到位前自动回落背景 + 立绘演出，样板现在即可跑。
    # 动态 show 包裹在 loadable 守护内；图未注册时不挂任何 CG，避免静态图缺失报错。
    if renpy.loadable("images/cg/cg_end_c.png"):
        $ renpy.show("cg_end_c")
    show screen say(None, "面种接上新炉，名单落在新柜，炉火照着三张熟面孔。这一回不是守着旧店，店是在新地方重新开起来的。")
    if WIRE_QA:
        $ renpy.pause(0.8, hard=True)
        $ _wire_shot("end_c.png")
    $ renpy.hide("cg_end_c")
    jump vn7_s_cleanup

# ---------- 样板自带清场收尾：不接入主线旧结局链 ----------
label vn7_s_cleanup:
    $ fv_stage_reset()
    hide screen say
    if WIRE_QA:
        $ renpy.pause(0.6, hard=True)
        $ renpy.quit()
    return
