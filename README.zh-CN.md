<a href="https://github.com/yoruuuchan/create-blender-story-video/tree/main/examples/morpho"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/readme/yoru-still.webp"><img src="assets/readme/yoru.webp" width="100%" alt="Yoru · 影像与代码。机械蓝闪蝶在表芯上振翅，光掠过蓝绿色的鳞片。"></picture></a>

[English](README.md) · [43 个 PR 已合并](https://github.com/search?q=is%3Apr+is%3Amerged+author%3Ayoruuuchan+-user%3Ayoruuuchan+merged%3A%3C%3D2026-12-24&type=pullrequests) · [写信给我](#联系我)

**我是 Yoru，飞穿越机、拍片，也做 AI 创作工具。** 我剪片有个毛病，剪着剪着，GitHub 上就多了个仓库。

### 拆开这只蓝闪蝶

仔细看，后翅比前翅慢了三帧。翅膀上的 **20,170 枚鳞片**，连同底下的齿轮，都出自[同一个 Blender 脚本](https://github.com/yoruuuchan/create-blender-story-video/blob/main/examples/morpho/morpho.py)。

我做了 [Blender Story Video](https://github.com/yoruuuchan/create-blender-story-video)，让 AI 跟我一起做分镜、渲染和剪辑。半夜渲染断了，早上能从缺的那一帧接着跑。

我还整理了 [119 张达芬奇模板](https://github.com/yoruuuchan/davinci-ograf-templates)。这回挑了一张，把四片翅膀的鳞片数做成了动画。

<details>
<summary><b>看白模、表芯和鳞片动画</b></summary>

<p align="center"><a href="https://github.com/yoruuuchan/create-blender-story-video/tree/main/examples/morpho"><img src="assets/readme/clay.webp" width="49%" alt="去掉材质后，翅脉和镂空的翼缘清晰可见"></a> <a href="https://github.com/yoruuuchan/create-blender-story-video/blob/main/examples/morpho/morpho.py"><img src="assets/readme/mechanism.webp" width="49%" alt="放大的摆轮、红宝石轴心和层层叠起的鳞片"></a></p>

每片前翅有 6,577 枚鳞片，每片后翅有 3,508 枚。[用同款点阵模板](https://github.com/yoruuuchan/davinci-ograf-templates/blob/main/CATALOG.md#chart-live-moves-dot-swarm)

<p align="center"><a href="https://github.com/yoruuuchan/davinci-ograf-templates/tree/main/templates/data/chart-live-moves-dot-swarm"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/readme/morpho-zh-still.webp"><img src="assets/readme/morpho-zh.webp" width="560" alt="点阵展示四片翅膀的鳞片数量。每片前翅 6,577 枚，每片后翅 3,508 枚，合计 20,170 枚。"></picture></a></p>

[查看 Blender 工程](https://github.com/yoruuuchan/create-blender-story-video/tree/main/examples/morpho) · [看 4K 静帧](https://github.com/yoruuuchan/create-blender-story-video/blob/main/docs/images/morpho-4k.webp)

</details>

### 从外拍到发稿

<p align="center"><a href="https://github.com/yoruuuchan/cocodot"><img src="assets/readme/cocodot.webp" width="32%" alt="CocoDot 的日间和夜间地图"></a> <a href="https://github.com/yoruuuchan/wechat-md-studio"><img src="assets/readme/reed.webp" width="32%" alt="芦苇将一篇读书会回顾排成卡片和长图"></a> <a href="https://github.com/yoruuuchan/yoru-design-systems"><img src="assets/readme/systems.webp" width="32%" alt="Mayonaka 真夜中设计系统的音乐界面"></a></p>

**[CocoDot](https://github.com/yoruuuchan/cocodot)**　出门踩点前，拖一拖[光影罗盘](https://urbex.yoru-and-akari.dev/)的时间轴，就能在地图上看到傍晚的光从哪边来、影子往哪儿落。

**[芦苇 Reed](https://github.com/yoruuuchan/wechat-md-studio)**　同一篇稿子，公众号留全文，小红书只挑三个地点，长图换张封面。底稿改了，没单独动过的地方跟着改。[打开芦苇](https://wechat.yoru-and-akari.dev/)

**[Yoru Design Systems](https://github.com/yoruuuchan/yoru-design-systems)**　我把 10 套设计系统做成 AI 可以直接用的技能。上图的霓虹播放器用的是「真夜中」，这页的蝴蝶封面用的是 PAPER。

### 在别人的仓库里

8 个开源项目合并过我的修改。我修过 [Operit](https://github.com/AAswordman/Operit/pull/1155) 删字时乱跳的光标，让 [cli2api](https://github.com/caigee-cmd/cli2api/pull/577) 的进程在启动检查失败后能恢复，还给 [Olympus 相机文件管理器](https://github.com/dpolarov/olympus-view-and-delete/pull/46) 加了简体中文。

<details>
<summary>翻翻其他项目</summary>

- [Claude Kill Switch](https://github.com/yoruuuchan/claude-killswitch) 在 Windows 上给 Claude Desktop 和 Claude Code 配置防火墙，防止代理中断时意外直连。
- [Akari Pulse](https://github.com/yoruuuchan/akari-pulse) 把 vivo WATCH GT 的数据送到自己的数据库，供 AI 读取。
- [Listening Bridge](https://github.com/yoruuuchan/listening-bridge) 让 AI 知道电脑或手机正在放哪首歌、唱到哪一句。[LyricLens](https://github.com/yoruuuchan/LyricLens) 把歌词变成复习卡。
- [Yoru Studio](https://github.com/yoruuuchan/yoru-studio-oss) 帮我管分镜和外拍。[BGM 搜索速查表](https://github.com/yoruuuchan/bgm-search-cheatsheet) 收了 20 种剪辑场景的搜歌关键词。
- [ChatGPT MCP Connect](https://github.com/yoruuuchan/chatgpt-mcp-connect) 记录我试过的工具接入方法。[is-ai-down](https://github.com/yoruuuchan/is-ai-down) 帮忙排查服务连不上的原因。

</details>

### 联系我

如果你们也在做创作工具，**下一版，一起做？**

[打开邮件应用](mailto:yoruandakari@duck.com)，或者直接复制邮箱。

```
yoruandakari@duck.com
```
