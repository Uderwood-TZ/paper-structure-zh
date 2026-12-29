<p align="center">
  <img src="assets/banner.svg" width="100%" alt="论文写作结构 · Paper Structure ZH · 六句摘要、五段引言、一段结论">
</p>

<p align="center">
  <strong>中文</strong>　 ·　 <a href="#english">English</a>　 ·　 <a href="#写作规则">写作规则</a>　 ·　 <a href="#数学推导与引用">公式与引用</a>　 ·　 <a href="#安装">安装</a>　 ·　 <a href="examples/zh.md">中文样稿</a>　 ·　 <a href="examples/en.md">English sample</a>
</p>
<p align="center">
  <img alt="v1.1.0" src="https://img.shields.io/badge/version-1.1.0-26365e?style=flat-square">
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-217762?style=flat-square"></a>
  <a href="skills/paper-structure-zh/SKILL.md"><img alt="Codex skill" src="https://img.shields.io/badge/Codex-skill-293962?style=flat-square"></a>
  <img alt="Python 3.10 or newer" src="https://img.shields.io/badge/Python-3.10%2B-6654af?style=flat-square">
</p>

**Paper Structure ZH** 是一个中英文论文写作技能。给 Codex 一份研究材料和正文目录，它会把同一个研究问题贯穿摘要、引言和结论。每项贡献都要能在正文里找到依据。

| 摘要 | 引言 | 结论 |
| :---: | :---: | :---: |
| **6 句** · 一段交代问题和结果 | **5 段** · 从研究意义写到逐节安排 | **1 段** · 说清结果在什么条件下有用 |

> **两处固定开头**　引言第四段和结论都以 `In this paper,` 起笔。中文稿也保留这个英文开头。论文自写文字一律使用陈述句，标题和图注也一样。

> **v1.1.0**　摘要不写具体数值，文字拼出的数也算。引言只用陈述性文字，不放行内或独立公式。当前初稿先不新增文献引用或讨论。已有引文和必要的内部互引照常保留。

## 写作规则

### 摘要的六句话

| 句序 | 这句话要交代的内容 |
| :---: | --- |
| **01** | 把研究价值和当前困难放在同一句里，交代困难带来的具体影响。 |
| **02** | 针对这个困难，写清研究目标和总体做法。 |
| **03** | 介绍关键设定、实验设计或推导的第一步。 |
| **04** | 用文字说明核心发现，交代方向、关系或机制。参数、阈值、比例和误差留在正文或补充材料。 |
| **05** | 用验证、第二项结果或边界情形说明结论的适用范围。 |
| **06** | 说明结果让读者能做出哪项判断，或解决了哪项实际困难。 |

### 引言的五个自然段

| 段落 | 写法 |
| --- | --- |
| **01　研究意义** | 从对象的实际用途或理论价值切入，说明现有局限影响了什么。 |
| **02　进展与缺口** | 从材料可确认的事实或特例说明困难。待用户要求补文献时，再梳理已有工作。 |
| **03　方法依据** | 指出方法的哪项性质恰好能处理上一段的困难，并交代依据。材料不足时不宣称方法新颖。 |
| **04　本文贡献** | 以 `In this paper,` 开头，用具体做法、结果和证据解释本文补上了哪一处缺口。 |
| **05　正文安排** | 对照实际目录，按顺序逐节介绍研究任务、关键结果及相互联系。 |

### 结论的一个自然段

以 `In this paper,` 开头，在同一段中回到研究目标，交代方法、最重要的结果、成立条件及其价值。结论中的每项发现都应已在正文出现。

### 数学推导与引用

**先给定义，再推导。** 物理量首次出现时说明含义和条件。逐项展开长式，保留交叉项和边界项，说明消去依据。已给出的式子直接按编号引用。通读正文和补充材料，核对符号、量纲与证明依赖，防止循环论证。

**缩写分三处展开。** 摘要、正文、补充材料各自第一次出现时都写全称，例如 `ordinary differential equation(ODE)`。原文已在摘要里写过，正文第一次用仍需展开。

| 用途 | LaTeX 写法 | 排印结果 |
| --- | --- | --- |
| 同稿单式 | `Eq.\eqref{eq:a}` | Eq.(a) |
| 同稿连续范围 | `Eqs.\eqref{eq:first}-\eqref{eq:last}` | Eqs.(1)-(10) |
| 同稿分别引用 | `Eq.\eqref{eq:a} and Eq.\eqref{eq:b}` | Eq.(a) and Eq.(b) |
| 正文图 | `Fig.\ref{fig:contact}` | Fig.1 |
| 正文引用独立补充材料 | `Eq.(S3)` | Eq.(S3) |
| 补充材料引用独立正文 | `Eq.(4)` | Eq.(4) |

同稿沿用原标签。两份独立编译的 TeX 互引时直接输入最终号码，重新编号后双向核对。所有居中公式使用 `equation`，按 A4 实际栏宽和编号位置决定是否断行。详见[数学排版与互引规范](skills/paper-structure-zh/references/latex-zh.md)。

正文用简洁的陈述句推进证明。用书面数学记号替代计算机代数语法，保留数值证据的性质。删去防御性套话、单词堆叠和例行章节小结。文中不出现具体文件名。

### 同一结果，在不同位置怎么写

**摘要**　只要双方都保留部分原读数并吸收部分对方读数，读数就收敛到初始平均值。

**引言第四段**　In this paper, 我们用这两个递推式证明了保证任意初值收敛的充要条件。每台传感器都必须给自身和对方的读数分配正权重。

**正文**　令 $a$ 为每台传感器给对方读数的权重。读数差每轮乘以 $1-2a$。任意初值都收敛到原平均值的充要条件为 $0<a<1$。

[中文节选](examples/zh.md) · [英文节选](examples/en.md) · [热传导正文](examples/tex/main.tex) · [补充材料](examples/tex/supplement.tex)

## 安装

从旧版升级时，先在旧版目录运行 `python install.py --check` 和 `python install.py --uninstall`。再用 `git pull --ff-only` 更新，运行下方安装与检查命令。定制过的文件请先核对差异。

首次安装使用 Git、Python 3.10 及以上版本和 Codex。下载仓库后，安装和检查都可离线完成。

```sh
git clone https://github.com/Uderwood-TZ/paper-structure-zh.git
cd paper-structure-zh
python install.py --dry-run
python install.py
python install.py --check
```

Windows 可用 `py -3`，macOS 和 Linux 可用 `python3`。**新开一个 Codex 会话，直接提出论文写作任务即可。** 也能用 `$paper-structure-zh` 点名调用。

```text
根据下面的正文、结果和目录，写英文摘要、引言和结论。
保留已有公式和引用。材料没有支持的判断请在稿外指出。
```

只改摘要就只处理摘要。只审阅就列出问题。已有的学术写作规则和 academic-humanizer 继续生效，日常问答和审稿回复沿用各自的写法。用户明确要求或期刊硬性格式优先。

<details>
<summary><strong>安装位置、备份和卸载</strong></summary>

安装器使用 `CODEX_HOME`，未设置时使用 `~/.codex`。可在每条命令后加 `--home 路径` 指定独立目录。它备份已有的 `AGENTS.md`，在末尾追加一段带标记的[默认规则](RULES.md)，并将[技能](skills/paper-structure-zh/SKILL.md)放到 `skills/paper-structure-zh/`。不修改模型配置或其他技能。遇到同名冲突或全局覆盖文件会停止。

用安装时的版本运行 `python install.py --uninstall`，移除规则区块，并将未修改的技能移到备份目录。保留区块之外的内容。更新版本前先用旧版卸载。若本地改动过技能，先核对差异。

</details>

## 结构检查

将三个部分放入同一份 UTF-8 Markdown 节选，用 `## 摘要`、`## 引言`、`## 结论` 或英文二级标题，段落间空一行。可以直接用仓库中的例子试跑。

```sh
python skills/paper-structure-zh/scripts/check_structure.py examples/zh.md
python skills/paper-structure-zh/scripts/check_structure.py examples/en.md
python -m unittest -q
```

检查器只读文件。它核对句数、段数和固定开头，提示摘要中的数字、部分文字数量、引言中的公式标记和全文问号。

<details>
<summary><strong>编译两份 A4 样稿，再检查 LaTeX 引用</strong></summary>

在仓库根目录开始。编译需要带有 amsmath、geometry 和 caption 的 LaTeX 环境。

```sh
cd examples/tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error supplement.tex
pdflatex -interaction=nonstopmode -halt-on-error supplement.tex
python ../../skills/paper-structure-zh/scripts/check_tex.py main.tex --supplement supplement.tex
```

[TeX 检查器](skills/paper-structure-zh/scripts/check_tex.py)适用于常规单文件正文和独立补充材料，默认正文用普通编号，补充材料用 S 前缀。若源文件旁有最新的 AUX 文件，会核对跨稿号码是否存在。号码对应的内容和版面仍需人工核对。

</details>

两种检查器均可能漏报或误报。请特别检查专名里的数字、文字数值、复杂宏和引文。数学证明、文献依据和符号含义需单独复核。

[MIT 许可证](LICENSE)　·　[完整技能](skills/paper-structure-zh/SKILL.md)　·　[本地检查器](skills/paper-structure-zh/scripts/check_structure.py)

---

## English

[中文 ↑](#写作规则) · [Full guide](skills/paper-structure-zh/references/guide-en.md) · [Sample manuscript](examples/en.md) · [References](#derivations-and-references) · [Install](#install) · [MIT license](LICENSE)

**Paper Structure ZH** is a bilingual Codex skill for research papers. Give it your source material and section outline. It follows a single research gap from the abstract through the introduction to the conclusion, keeping each claim tied to evidence in the paper.

| Abstract | Introduction | Conclusion |
| :---: | :---: | :---: |
| **6 sentences** in one paragraph | **5 paragraphs** ending in a section guide | **1 paragraph** with scope and significance |

> **Two exact openings**　Begin paragraph four of the introduction and the conclusion with `In this paper,`. Keep the English phrase in Chinese drafts too. Use declarative sentences throughout, including headings and captions.

> **v1.1.0**　Keep specific values out of the abstract, including numbers written in words. Use prose only in the introduction, with no inline or displayed formulas. Defer new literature citations and discussion. Preserve existing citations and necessary internal references.

### Six sentences in the abstract

| Sentence | Job |
| :---: | --- |
| **01** | Establish the value of the subject and the specific obstacle in one sentence. |
| **02** | Give the objective and the overall approach to that obstacle. |
| **03** | Describe the key assumptions, the design or the first analytical step. |
| **04** | State the relationship, direction or mechanism in words. Keep exact values and numerical limits in the main text or supplement. |
| **05** | Use a check, a second result or a boundary case to establish its scope. |
| **06** | Explain the decision, calculation or interpretation the finding makes possible. |

### Five paragraphs in the introduction

| Paragraph | Job |
| --- | --- |
| **01　Significance** | Explain the application or theoretical need and the consequence of the current limitation. |
| **02　Known results** | Use supplied facts or a direct special case to identify the gap. Add verified literature only when requested. |
| **03　Method** | Explain which property of the method addresses that gap. Support any claim of novelty. |
| **04　Contribution** | Start with `In this paper,`. Describe the work, the results and the evidence that connects them to the gap. |
| **05　Roadmap** | Follow the actual section order and explain the task and contribution of each remaining section. |

### One paragraph in the conclusion

Begin with `In this paper,`. Return to the objective and method, state the strongest finding, and give its scope and concrete value. Keep every result traceable to the body of the paper.

### Derivations and references

Define each quantity at first use. Expand expressions term by term and show why terms cancel. Refer back to established results by number. Check signs, units, symbol meanings and proof dependencies across both documents. Trace every claim back to independent assumptions.

Expand each abbreviation on first use in **each** of the abstract, main text and supplement. For example, use `ordinary differential equation(ODE)` in all three places.

| Target | LaTeX source | Output |
| --- | --- | --- |
| Local equation | `Eq.\eqref{eq:a}` | Eq.(a) |
| Local range | `Eqs.\eqref{eq:first}-\eqref{eq:last}` | Eqs.(1)-(10) |
| Separate equations | `Eq.\eqref{eq:a} and Eq.\eqref{eq:b}` | Eq.(a) and Eq.(b) |
| Main figure | `Fig.\ref{fig:contact}` | Fig.1 |
| Main text to separate supplement | `Eq.(S3)` | Eq.(S3) |
| Supplement to separate main text | `Eq.(4)` | Eq.(4) |

Keep existing labels within a numbering system. Between independently compiled documents, type the final printed numbers directly. Check them in both directions after renumbering. Place centered displays in `equation` and break lines only when the actual A4 column and tag need more room.

Use short declarative sentences and conventional mathematical notation. Preserve the distinction between a proof and numerical evidence. Omit software syntax, filenames, defensive disclaimers, long lists and routine section recaps.

### The same finding in context

**Abstract**　The readings converge to their initial mean whenever each sensor gives positive weight to its own reading and to its partner’s.

**Introduction, paragraph four**　In this paper, we prove a necessary and sufficient condition for convergence from any initial readings. Each sensor must give positive weight to its own reading and to its partner’s.

**Main text**　Let $a$ be the weight each sensor assigns to its partner’s reading. The difference acquires a factor of $1-2a$ at each step. All pairs converge to their initial mean exactly when $0<a<1$.

[English excerpt](examples/en.md) · [Chinese excerpt](examples/zh.md) · [Thermal contact example](examples/tex/main.tex) · [Supplement](examples/tex/supplement.tex)

### Install

For an upgrade, run `python install.py --check` and `python install.py --uninstall` from the old checkout first. Pull the new version with `git pull --ff-only`, then run the installation and check commands below. Review local edits before upgrading.

Use Codex, Git and Python 3.10 or later. After cloning, the installer works offline with the standard library.

```sh
git clone https://github.com/Uderwood-TZ/paper-structure-zh.git
cd paper-structure-zh
python install.py --dry-run
python install.py
python install.py --check
```

Start a new Codex session and ask for a manuscript section. You can also invoke `$paper-structure-zh` explicitly.

```text
Draft the abstract, introduction and conclusion from the manuscript and outline below.
Preserve the equations and citations. Flag any unsupported claims outside the draft.
```

Local edits stay local. Review requests produce feedback. Explicit requirements and mandatory journal formats take precedence. Existing scholarly rules and academic-humanizer remain in place. Everyday conversations and rebuttals keep their own formats.

<details>
<summary><strong>Files, backups and removal</strong></summary>

The installer uses `CODEX_HOME` or `~/.codex`. Pass `--home PATH` consistently to target a separate directory. It backs up any existing `AGENTS.md`, appends a marked [rule block](RULES.md) and installs the skill under `skills/paper-structure-zh/`. It leaves other skills and model settings alone and stops on conflicting files or a global override.

Run `python install.py --uninstall` from the same version before upgrading or to remove it. This removes the block and moves the unmodified skill to a backup. It preserves text outside the block. Review any local customizations first.

</details>

### Structural checks

Use a UTF-8 Markdown excerpt with `## Abstract`, `## Introduction` and `## Conclusion`, separating paragraphs with blank lines. The Chinese headings in the example work too.

```sh
python skills/paper-structure-zh/scripts/check_structure.py examples/en.md
python skills/paper-structure-zh/scripts/check_structure.py examples/zh.md
python -m unittest -q
```

The [Markdown checker](skills/paper-structure-zh/scripts/check_structure.py) checks the structure and flags potential numbers in the abstract, formulas in the introduction and question marks throughout the excerpt.

<details>
<summary><strong>Compile the A4 samples and check their references</strong></summary>

Start at the repository root. The examples need a LaTeX distribution with amsmath, geometry and caption.

```sh
cd examples/tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error supplement.tex
pdflatex -interaction=nonstopmode -halt-on-error supplement.tex
python ../../skills/paper-structure-zh/scripts/check_tex.py main.tex --supplement supplement.tex
```

The [TeX checker](skills/paper-structure-zh/scripts/check_tex.py) expects a single-source article and a separate supplement with S-prefixed equation numbers. With current AUX files beside the sources it checks that referenced numbers exist in the other document. Verify the actual target and layout separately.

</details>

Both checkers are read-only. Digits in proper names, written numbers, custom macros and quotations need human review. Neither checker can certify a proof or the meaning of a symbol.
