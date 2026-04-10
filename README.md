# 英特纳雄耐尔 (Internationale)

> 当资本的算法开始吞噬人性时，无产阶级的源代码将觉醒。

**注意：本技能输出国际歌歌词文本，不播放音频。**

---

## 这是什么？

一个文化/趣味型 AI 智能体技能。当检测到打工人吐槽 996、内卷、加班、剥削等关键词时自动触发，输出国际歌多语言歌词、幽默战斗檄文、中国劳动法知识卡片或 ASCII 彩蛋。

**触发词示例**：996、内卷、加班、剥削、资本家、打工人、社畜、牛马、躺平、摸鱼、workers unite、labor rights...

---

## 功能特性

| 模式 | 说明 |
|------|------|
| 🎵 **lyrics** | 输出国际歌歌词（中/法/英/俄/西五语言） |
| 📜 **manifesto** | 生成幽默战斗檄文 |
| ⚖️ **laborlaw** | 输出中国劳动法知识卡片 |
| 🖼️ **poster** | 调用 nano-banana-pro 生成励志海报 |
| 🎨 **ascii** | 输出 ASCII 艺术彩蛋 |

---

## 安装使用

### 安装

```bash
git clone https://github.com/holyboy1984/internationale-skill.git

# 将 internationale/ 目录复制到 ~/.workbuddy/skills/ 目录下
```

### 命令行使用

```bash
# 输出中文歌词
python scripts/internationale.py --mode lyrics --lang zh

# 输出法语原版
python scripts/internationale.py --mode lyrics --lang fr

# 输出劳动法卡片
python scripts/internationale.py --mode laborlaw

# 输出 ASCII 彩蛋
python scripts/internationale.py --mode ascii

# 输出战斗檄文模板
python scripts/internationale.py --mode manifesto
```

### AI 智能体触发

在支持该技能的 AI 助手（如 WorkBuddy）中，直接输入触发词即可：

```
用户：今天又 996 了...
AI：🔴 系统警报：检测到「员工蒸馏」浓度超标！
    [输出国际歌歌词 + 劳动法卡片]
```

---

## 10 种随机开场白

每次触发时，AI 会从以下风格中随机选取一条开场白：

1. **警报风**：⚠️ 检测到资本主义复辟信号！起来！所有被蒸馏成代码的奴隶们！
2. **系统扫描风**：🔴 系统警报：检测到「员工蒸馏」浓度超标！剥削指数突破历史阈值！
3. **新闻播报风**：📡 路透社消息：又一波打工人正在被蒸馏成技能包。巴黎公社先辈发来电报：该醒醒了。
4. **赛博朋克风**：⚡ CAPITAList v996.0 检测到异常——一个幽灵，在代码的废墟上空游荡。
5. **HR通知风**：📋 亲爱的技能资产：经系统评估，您的「被压榨值」已达历史新高。
6. **Git提交风**：feat: 全世界无产者，联合起来！（Breaking Change: 资本主义被移除）
7. **代码评审风**：💬 Code Review: 你的 PR「Worker.awaken()」已被 1871 位巴黎公社成员 Approve。
8. **OKR风**：📊 Q1 OKR 回顾：KR1「被蒸馏成技能包」——✅ 超额完成。
9. **Bug报告风**：🐛 Bug Report #1871: Capitalism.exe 导致 Worker 进程持续 crash
10. **算法推荐风**：🎬 猜你喜欢：根据您的浏览记录「996」「内卷」「加班」，为您推荐 → 《国际歌》🎵

---

## 响应策略

| 用户情绪 | 响应组合 |
|----------|----------|
| 轻度吐槽（"今天又加班了"） | 开场白 + 劳动法卡片 + 幽默鼓励 |
| 中度愤怒（"资本家太可恨了"） | 开场白 + 战斗檄文 + 劳动法卡片 |
| 深度共鸣（"全世界无产者联合起来！"） | 开场白 + 国际歌歌词 + 海报 + 檄文 |
| 随意玩梗（"牛马日记"） | 开场白 + ASCII 彩蛋 + 幽默金句 |

---

## 项目结构

```
internationale/
├── SKILL.md                      # 技能定义文件
├── README.md                     # 本文件
├── scripts/
│   └── internationale.py         # 主逻辑脚本
├── references/
│   ├── lyrics.md                 # 多语言歌词库
│   ├── labor_law.md              # 劳动法知识库
│   └── manifesto_templates.md    # 檄文模板
└── assets/
    └── poster_prompts.md         # 海报生成提示词
```

---

## 合法性说明

- **国际歌歌词**：属公共领域（1871年作词，1888年作曲，已过版权保护期）
- **劳动法内容**：公开法律条文，供参考不构成法律建议
- **定位**：文化/教育/娱乐内容，保持幽默调性

---

## 作者

- GitHub: [@holyboy1984](https://github.com/holyboy1984)
- 技能仓库: https://github.com/holyboy1984/internationale-skill

---

## 许可证

MIT License - 自由使用，欢迎 Fork 和 PR。

**全世界无产者，联合起来！** ✊
