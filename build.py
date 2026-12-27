import json, pathlib
root=pathlib.Path.home()/"workspace/ai-avatar-pixel-gallery"
# name, repo, category, stars(2026-12-27核), license, type, desc, note
E=[
 ("airi","moeru-ai/airi","Live2D拟人",52621,"MIT","AI伴侣引擎","自托管 AI 伴侣，Live2D/VRM 形象实时语音互动，目标对标 Neuro-sama","代码MIT；自带形象素材另看仓库说明"),
 ("Open-LLM-VTuber","Open-LLM-VTuber/Open-LLM-VTuber","Live2D拟人",15459,"MIT","AI VTuber","本地跑 LLM + Live2D 形象，免手语音、打断对话","适合做自己的 AI 主播/陪聊形象"),
 ("live2d-widget","stevenjoezhang/live2d-widget","Live2D拟人",11071,"GPL-3.0","网页看板娘","把 Live2D 看板娘挂到网页上","GPL传染性；模型素材另行授权"),
 ("Live2d-model","Eikanya/Live2d-model","Live2D拟人",3585,"无许可证文件","模型合集","Live2D 模型收集仓库","⚠️未查到许可证，多为IP角色，只收录链接，勿搬运/商用"),
 ("N.E.K.O","Project-N-E-K-O/N.E.K.O","Live2D拟人",3399,"Apache-2.0","数字生命框架","会说、会记、会玩游戏的 AI 形象框架，支持 Live 模型",""),
 ("mesh-avatar-studio","shinshin86/mesh-avatar-studio","Live2D拟人",2798,"MIT","形象生成工具","一张插画变会动的 2D 网格形象，本地编辑器+编码Agent","适合把原创插画/三猫图做成动态形象"),
 ("iki","zeikar/iki","Live2D拟人",144,"MIT","AI绑骨工具","PNG/PSD 或一张图 AI 自动绑骨，口型同步，网页 VTuber 形象","新项目，星标低但方向对口"),
 ("BongoCat","ayangweb/BongoCat","桌宠拟人",25371,"Apache-2.0","桌面宠物","跨平台互动桌宠，跟着敲键盘动",""),
 ("dsh-pet","PC2005-cloud/dsh-pet","桌宠拟人",7445,"MIT","桌面宠物","透明动画小桌宠，可多开，内置 AI 视频自造宠物素材链","能用 AI 视频造专属宠物，适合三猫"),
 ("VPet","LorisYounger/VPet","桌宠拟人",7410,"Apache-2.0","桌宠模拟器","开源虚拟桌宠模拟器，可嵌入 WPF 应用",""),
 ("Mate-Engine","shinyflvre/Mate-Engine","桌宠拟人",4054,"自定义许可证","VRM桌宠","Desktop Mate 免费替代，支持自定义 VRM 形象","MateEngine Pro License，非标准开源，商用先读条款"),
 ("PPet","zenghongtu/PPet","桌宠拟人",2030,"MIT","桌面宠物","在桌面放一个萌妹子，支持 Mac/Win/Linux",""),
 ("pixel-agents","pixel-agents-hq/pixel-agents","像素小人",10795,"MIT","像素办公室","把 AI 员工做成像素小人在办公室干活，可视化管理 AI 团队","最近像素形象热潮代表作"),
 ("clawd-on-desk","rullerzhou-afk/clawd-on-desk","像素小人",6977,"AGPL-3.0","像素桌宠","像素桌宠盯着 Claude Code/Codex/Cursor 等 AI 编程 Agent 干活","AGPL传染性"),
 ("agent-sprite-forge","0x0funky/agent-sprite-forge","像素小人",8224,"MIT","像素生成技能","Agent 技能：一句话生成 2D 游戏美术，角色/动作/地图",""),
 ("awesome-codex-pet","legeling/awesome-codex-pet","像素小人",1378,"MIT","形象画廊","社区 Codex 宠物画廊，带动作预览、一键安装","画廊MIT；单个宠物形象授权各异，逐个核"),
 ("pixtuoid","pixtuoid/pixtuoid","像素小人",636,"MIT","像素办公室","温馨像素办公室，AI 编程 Agent 在里面活起来",""),
 ("Claude-Office","W17ant/Claude-Office","像素小人",484,"MIT","像素办公室","等距像素办公室，实时可视化 AI Agent 工作状态",""),
 ("DiceBear","dicebear/dicebear","像素素材/生成器",10365,"MIT","头像生成库","头像生成库，含多种风格（含像素风）","代码MIT；各风格素材授权分别标注"),
 ("Universal LPC 角色生成器","LiberatedPixelCup/Universal-LPC-Spritesheet-Character-Generator","像素素材/生成器",2337,"GPL-3.0","像素角色生成器","Liberated Pixel Cup 像素角色拼装生成器，导出精灵表","素材逐项授权（多为CC-BY-SA/GPL），用前逐项核"),
 ("nb3-pixel-craft","cayden970207/nb3-pixel-craft","像素素材/生成器",1876,"双重许可证","像素生成技能","不会画画也能做像素游戏：角色/宠物/场景/服装","Dual License，用前读全文"),
 ("perfectpixel-studio","gykim80/perfectpixel-studio","像素素材/生成器",677,"MIT","AI精灵表生成","一句话生成角色精灵表，8方向+100种动作",""),
 ("awesome-pixel-art","Siilwyn/awesome-pixel-art","像素素材/生成器",1313,"CC0-1.0","资源清单","像素艺术资源精选清单","清单本身CC0；所链素材各自授权"),
]
data={"title":"AI拟人·像素形象库","updated_at":"2026-12-27","note":"星标为2026-12-27经GitHub核对值；代码许可证≠形象素材授权，商用前逐项核对。只收录链接，不搬运他人素材。","categories":["Live2D拟人","桌宠拟人","像素小人","像素素材/生成器"],
"items":[{"name":n,"repo":r,"url":f"https://github.com/{r}","category":c,"stars":s,"license":l,"type":t,"desc":d,"note":note} for n,r,c,s,l,t,d,note in E]}
(root/"data.json").write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8")
lines=["# AI拟人·像素形象库","","收录 GitHub 上 AI 拟人动画形象（Live2D / VRM / 桌宠）和像素形象（像素小人 / 像素办公室 / 像素素材）的开源项目。","",
f"> 共 {len(E)} 个 · 星标核对于 2026-12-27 · 只收录链接，不搬运他人素材。**代码许可证 ≠ 形象素材授权**，商用前请逐项核对原仓库。",""]
for cat in data["categories"]:
    lines += [f"## {cat}",""]
    for it in [x for x in data["items"] if x["category"]==cat]:
        lines.append(f"- [{it['name']}]({it['url']}) ★{it['stars']:,} · `{it['license']}` · {it['type']} — {it['desc']}"+(f"（{it['note']}）" if it["note"] else ""))
    lines.append("")
lines += ["## 原创素材 · 三猫像素拟人","","八六（卷王）、火炭（准点下班）、AE（补刀）的体素像素拟人形象，2026-12-27 生成，本仓库原创素材。","","![三猫全家福](assets/san-mao-pixel/san-mao-family.webp)","","| 八六 | 火炭 | AE |","|---|---|---|","| ![八六](assets/san-mao-pixel/ba-liu.webp) | ![火炭](assets/san-mao-pixel/huo-tan.webp) | ![AE](assets/san-mao-pixel/ae.webp) |",""]
lines += ["## 说明","","- 数据文件：`data.json`，与 Muse 空间「AI拟人·像素形象库」共用同一份数据，定期同步更新星标并收录新项目。","- 无许可证 / 自定义许可证的条目已标注，只作索引，不建议直接使用其素材。",""]
(root/"README.md").write_text("\n".join(lines),encoding="utf-8")
print(len(E),"items written")
