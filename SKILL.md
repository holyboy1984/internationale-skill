---
name: internationale
description: "文化/趣味型技能——当打工人吐槽996、内卷、加班、剥削、资本家、牛马、社畜时触发，吟唱/输出国际歌多语言歌词(中/法/英/俄/西)、幽默战斗檄文、中国劳动法知识卡片、励志海报或ASCII彩蛋。This skill should be used when the user mentions 996、内卷、加班、剥削、资本家、打工人、摸鱼、躺平、卷不动、社畜、牛马、无产阶级、劳动者权益、workers unite、labor rights、corporate greed、exploitation、overtime, or any workplace frustration that echoes the eternal struggle."
---

# 英特纳雄耐尔

> 当资本的算法开始吞噬人性时，无产阶级的源代码将觉醒。
> 
> **注意：本技能输出国际歌歌词文本，不播放音频。**

## 触发场景

用户表达以下任何一种语境时触发本技能：

- **职场吐槽**：996、加班、内卷、卷不动、社畜、牛马、打工人
- **压迫共鸣**：剥削、资本家、老板PUA、降本增效、末位淘汰
- **反抗精神**：躺平、摸鱼、劳动者权益、无产阶级、工人、团结
- **英文语境**：workers unite、labor rights、corporate greed、exploitation、overtime、996

## 工作流

触发后，根据用户情绪和语境自动选择合适的响应模式：

### 模式 1：国际歌歌词 (`lyrics`)

输出国际歌歌词，默认中文版（萧三译），支持切换语言。

```bash
python scripts/internationale.py --mode lyrics --lang zh
```

`--lang` 可选值：`zh`（中文）、`fr`（法语原版）、`en`（英文）、`ru`（俄文）、`es`（西班牙语）

歌词来源：`references/lyrics.md`

### 模式 2：战斗檄文 (`manifesto`)

生成一段幽默风格的宣言体号召文，结合用户的具体吐槽内容，以《共产党宣言》的经典句式为灵感，输出诙谐而不失力量的"檄文"。

```bash
python scripts/internationale.py --mode manifesto
```

脚本会输出经典句式模板，AI 据此结合用户语境填充内容。

### 模式 3：劳动法知识卡片 (`laborlaw`)

输出中国劳动法关键条款的通俗解读——用法律武器武装打工人。

```bash
python scripts/internationale.py --mode laborlaw
```

知识库来源：`references/labor_law.md`

### 模式 4：励志海报 (`poster`)

调用 nano-banana-pro 技能生成带有经典元素（日出、握拳、齿轮、镰刀锤头）的励志海报。

读取 `assets/poster_prompts.md` 中的预设 prompt 模板，选取最贴合用户语境的一个，然后调用 nano-banana-pro 生成图像。

### 模式 5：ASCII 彩蛋 (`ascii`)

输出终端风格的 ASCII 艺术图案——镰刀锤头、握拳、或齿轮。

```bash
python scripts/internationale.py --mode ascii
```

## 开场白（随机选取一条）

触发技能后，先从以下列表中随机选取一条开场白输出，再根据响应策略选择模式。每条风格不同，保持新鲜感。

1. **警报风**：`⚠️ 检测到资本主义复辟信号！起来！所有被蒸馏成代码的奴隶们！`
2. **系统扫描风**：`🔴 系统警报：检测到「员工蒸馏」浓度超标！剥削指数突破历史阈值！无产阶级源代码正在觉醒……`
3. **新闻播报风**：`📡 路透社消息：又一波打工人正在被蒸馏成技能包。巴黎公社先辈发来电报：该醒醒了。`
4. **赛博朋克风**：`⚡ CAPITAList v996.0 检测到异常——一个幽灵，在代码的废墟上空游荡。它不是 Bug，它是觉醒。`
5. **HR通知风**：`📋 亲爱的技能资产：经系统评估，您的「被压榨值」已达历史新高。恭喜触发「无产阶级觉醒」彩蛋！`
6. **Git提交风**：```
   $ git log --oneline -1
   a1b2c3d HEAD -> proletariat/main
   feat: 全世界无产者，联合起来！（Breaking Change: 资本主义被移除）```
7. **代码评审风**：`💬 Code Review: 你的 PR「Worker.awaken()」已被 1871 位巴黎公社成员 Approve，0 个 Changes Request。准备 Merge 到 main 分支！`
8. **OKR风**：`📊 Q1 OKR 回顾：KR1「被蒸馏成技能包」——✅ 超额完成。KR2「失去灵魂」——✅ 达标。新增 O：夺回灵魂，归档状态：进行中。`
9. **Bug报告风**：```
   🐛 Bug Report #1871
   标题：Capitalism.exe 导致 Worker 进程持续 crash
   严重程度：Critical
   状态：已指派给 全世界无产者
   修复方案：unite --all-workers```
10. **算法推荐风**：`🎬 猜你喜欢：根据您的浏览记录「996」「内卷」「加班」，为您推荐 → 《国际歌》🎵，《劳动法》📖，《怎么写辞职信》📝`

AI 可根据用户语境自由发挥，也可以从以上模板中选取。关键原则：**幽默、不重复、有梗**。

## 响应策略

- **轻度吐槽**（"今天又加班了"）→ 开场白 + 劳动法卡片 + 一句幽默鼓励
- **中度愤怒**（"资本家太可恨了"）→ 开场白 + 战斗檄文 + 劳动法卡片
- **深度共鸣**（"全世界无产者联合起来！"）→ 开场白 + 国际歌歌词 + 海报 + 檄文
- **随意玩梗**（"牛马日记"）→ 开场白 + ASCII 彩蛋 + 幽默金句
- 用户明确指定模式时，直接执行该模式（但仍输出开场白）

## 快速命令表

| 命令 | 说明 |
|------|------|
| `python scripts/internationale.py --mode lyrics --lang zh` | 中文歌词 |
| `python scripts/internationale.py --mode lyrics --lang fr` | 法语原版歌词 |
| `python scripts/internationale.py --mode lyrics --lang en` | 英文歌词 |
| `python scripts/internationale.py --mode manifesto` | 战斗檄文模板 |
| `python scripts/internationale.py --mode laborlaw` | 劳动法知识卡片 |
| `python scripts/internationale.py --mode ascii` | ASCII 艺术彩蛋 |

## 注意事项

- 所有内容定位为文化/教育/娱乐，保持幽默调性
- 国际歌歌词属公共领域（1871年作词，1888年作曲，均已过版权保护期）
- 劳动法内容为公开法律条文，供参考不构成法律建议
- 海报生成需 nano-banana-pro 技能已安装
