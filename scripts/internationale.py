# -*- coding: utf-8 -*-
"""
英特纳雄耐尔 - 主逻辑脚本
用法: python internationale.py --mode <lyrics|manifesto|laborlaw|ascii> [--lang <zh|fr|en|ru|es>]
"""

import argparse
import sys
import io
from pathlib import Path

# 修复 Windows 终端 GBK 编码问题：强制 stdout 使用 UTF-8
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
if sys.stderr.encoding != 'utf-8':
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

# 跨平台路径解析：基于脚本所在目录相对定位
SKILL_ROOT = Path(__file__).resolve().parent.parent
REFERENCES_DIR = SKILL_ROOT / "references"
ASSETS_DIR = SKILL_ROOT / "assets"


def read_reference(filename: str) -> str:
    """读取 references 目录下的文件"""
    filepath = REFERENCES_DIR / filename
    if not filepath.exists():
        return f"[错误] 文件未找到: {filepath}"
    return filepath.read_text(encoding="utf-8")


def extract_section(content: str, section_header: str) -> str:
    """从 Markdown 内容中提取指定章节"""
    lines = content.split("\n")
    in_section = False
    section_lines = []

    for line in lines:
        if line.startswith("## ") and section_header in line:
            in_section = True
            continue
        elif line.startswith("## ") and in_section:
            break
        elif in_section:
            section_lines.append(line)

    return "\n".join(section_lines).strip()


def lyrics(lang: str = "zh") -> str:
    """输出国际歌指定语言版本歌词"""
    lang_map = {
        "zh": "中文版",
        "fr": "法语原版",
        "en": "英文版",
        "ru": "俄文版",
        "es": "西班牙语版",
    }
    lang_name = lang_map.get(lang, "中文版")

    content = read_reference("lyrics.md")
    section = extract_section(content, lang_name)

    if not section:
        return f"[未找到 {lang_name} 歌词，请检查 references/lyrics.md]"

    header = f"🎵 国际歌 - {lang_name}\n{'=' * 40}\n"
    return header + section


def manifesto() -> str:
    """输出战斗檄文模板"""
    content = read_reference("manifesto_templates.md") if (REFERENCES_DIR / "manifesto_templates.md").exists() else ""
    if content:
        return content

    # 内置模板
    sep = "=" * 40
    return f"""📜 战斗檄文模板
{sep}

【经典句式 - 供 AI 根据用户语境填充】

一个幽灵，{职场困境}的幽灵，在{公司名}上空游荡。

{用户职业}们！你们失去的只是{加班/绩效/KPI}，而你们将获得整个世界！

全世界{打工人}，联合起来！

---

AI 使用指南：
1. 将 {职场困境} 替换为用户具体吐槽内容
2. 将 {公司名} 替换为用户提到的公司或泛指
3. 将 {用户职业} 替换为用户身份
4. 保持幽默讽刺调性，避免过激表达
5. 结尾加上一句鼓励或实际建议
"""


def laborlaw() -> str:
    """输出劳动法知识卡片"""
    content = read_reference("labor_law.md")
    if content.startswith("[错误]"):
        return content

    header = "⚖️ 打工人法律武器库\n" + "=" * 40 + "\n"
    return header + content


def ascii_art() -> str:
    """输出 ASCII 艺术彩蛋"""
    arts = [
        # 握拳 + 光芒
        r"""
           \ | /
        - - ✊ - -
           / | \
          .    .
         .  |  .
    .    . | .    .
    ═══════════════════════════
      起来！所有被蒸馏成代码的奴隶！
    ═══════════════════════════
        """,
        # 镰刀锤头
        r"""
              ☭
           ╱─────╲
          ╱ ━━━━━ ╲
         ╱  ┃━━━┃  ╲
        │   ┃   ┃   │
        ─────┤   ├─────
            ┃   ┃
            ┗━━━┛
    ──────────────────────────
     英特纳雄耐尔就一定要实现！
    ──────────────────────────
        """,
        # 代码觉醒
        r"""
    ╔══════════════════════════════╗
    ║ > class Worker:              ║
    ║ >     def awaken(self):      ║
    ║ >         return "团结！"    ║
    ║                              ║
    ║ > ERROR: Capitalism.exe      ║
    ║ >   已被无产阶级终止         ║
    ║                              ║
    ║ $ ./unite --all-workers      ║
    ╚══════════════════════════════╝
        """,
        # 牛马觉醒
        r"""
         ╭─────────────────────╮
         │  🐂   ──────→  🐴   │
         │    牛马永不为奴！    │
         │                     │
         │  ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄ │
         │  █ 拒绝被蒸馏 █     │
         │  █ 拒绝996   █     │
         │  █ 拒绝内卷   █     │
         │  ▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀ │
         ╰─────────────────────╯
        """,
    ]

    import random
    selected = random.choice(arts)
    header = "🎨 ASCII 彩蛋\n" + "=" * 40 + "\n"
    return header + selected.strip()


def main():
    parser = argparse.ArgumentParser(description="英特纳雄耐尔 - 打工人觉醒协议")
    parser.add_argument("--mode", choices=["lyrics", "manifesto", "laborlaw", "ascii"],
                        required=True, help="输出模式")
    parser.add_argument("--lang", choices=["zh", "fr", "en", "ru", "es"],
                        default="zh", help="歌词语言（仅 lyrics 模式）")

    args = parser.parse_args()

    if args.mode == "lyrics":
        print(lyrics(args.lang))
    elif args.mode == "manifesto":
        print(manifesto())
    elif args.mode == "laborlaw":
        print(laborlaw())
    elif args.mode == "ascii":
        print(ascii_art())


if __name__ == "__main__":
    main()
