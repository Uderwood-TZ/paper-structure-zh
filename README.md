<p align="center">
  <img src="assets/banner.svg" width="100%" alt="论文写作结构 · Paper Structure ZH · 六句摘要、五段引言、一段结论">
</p>

<p align="center">
  <strong>中文</strong>　 ·　 <a href="#english">English</a>　 ·　 <a href="#写作规则">写作规则</a>　 ·　 <a href="#安装">安装</a>　 ·　 <a href="examples/zh.md">中文样稿</a>　 ·　 <a href="examples/en.md">English sample</a>
</p>
<p align="center">
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-217762?style=flat-square"></a>
  <a href="skills/paper-structure-zh/SKILL.md"><img alt="Codex skill" src="https://img.shields.io/badge/Codex-skill-293962?style=flat-square"></a>
  <img alt="Python 3.10 or newer" src="https://img.shields.io/badge/Python-3.10%2B-6654af?style=flat-square">
</p>

**Paper Structure ZH** 是一个中英文论文写作技能。给 Codex 一份研究材料和正文目录，它会把同一个研究问题贯穿摘要、引言和结论。每项贡献都要能在正文里找到依据。

| 摘要 | 引言 | 结论 |
| :---: | :---: | :---: |
| **6 句** · 一段交代问题和结果 | **5 段** · 从研究意义写到逐节安排 | **1 段** · 说清结果在什么条件下有用 |

> **两处固定开头**　引言第四段和结论都以 `In this paper,` 起笔。中文稿也保留这个英文开头。论文自写文字一律使用陈述句，标题和图注也一样。

## 写作规则

### 摘要的六句话

| 句序 | 这句话要交代的内容 |
| :---: | --- |
| **01** | 把研究价值和当前困难放在同一句里，交代困难带来的具体影响。 |
| **02** | 针对这个困难，写清研究目标和总体做法。 |
| **03** | 介绍关键设定、实验设计或推导的第一步。 |
| **04** | 给出最重要的结果，优先使用已有数值、定理或明确的比较。 |
| **05** | 用验证、第二项结果或边界情形说明结论的适用范围。 |
| **06** | 说明结果让读者能做出哪项判断，或解决了哪项实际困难。 |

### 引言的五个自然段

| 段落 | 写法 |
| --- | --- |
| **01　研究意义** | 从对象的实际用途或理论价值切入，说明现有局限影响了什么。 |
| **02　进展与缺口** | 根据真实文献梳理已有贡献。明确哪些问题已经解决，哪些条件下还存在困难。 |
| **03　方法依据** | 指出方法的哪项性质恰好能处理上一段的困难，并交代依据。材料不足时不宣称方法新颖。 |
| **04　本文贡献** | 以 `In this paper,` 开头，用具体做法、结果和证据解释本文补上了哪一处缺口。 |
| **05　正文安排** | 对照实际目录，按顺序逐节介绍研究任务、关键结果及相互联系。 |

### 结论的一个自然段

以 `In this paper,` 开头，在同一段中回到研究目标，交代方法、最重要的结果、成立条件及其价值。结论中的每项发现都应已在正文出现。

### 看一个例子

两个传感器同时更新读数，各给对方的旧读数分配权重 $a$。下面这段把收敛条件写成可核验的贡献。

> In this paper, we use these recurrences to prove that a weight in $[0,1]$ guarantees convergence to the initial mean for every pair of readings exactly when $0<a<1$.

读数之和不变，差值每轮乘以 $1-2a$。这给出严格的权重范围，也解释了为什么 $a=1$ 时两个不同的读数只会互换。参见[中文样稿](examples/zh.md)和[英文样稿](examples/en.md)。两份样稿只演示结构与推导，没有虚构文献或实验。

## 安装

使用 Git、Python 3.10 及以上版本和 Codex。下载仓库后，安装和检查都可离线完成。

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

检查器只读文件。它会核对句数、段数和两处开头，并标出问号所在行。缩写、复杂公式、原样引文和网址可能触发误报。原文引语、文献题名、代码和公式应照录。研究意义、引文真实性、推导和证据仍需逐项核实。

[MIT 许可证](LICENSE)　·　[完整技能](skills/paper-structure-zh/SKILL.md)　·　[本地检查器](skills/paper-structure-zh/scripts/check_structure.py)

---

## English

[中文 ↑](#写作规则) · [Full guide](skills/paper-structure-zh/references/guide-en.md) · [Sample manuscript](examples/en.md) · [Install](#install) · [MIT license](LICENSE)

**Paper Structure ZH** is a bilingual Codex skill for research papers. Give it your source material and section outline. It follows a single research gap from the abstract through the introduction to the conclusion, keeping each claim tied to evidence in the paper.

| Abstract | Introduction | Conclusion |
| :---: | :---: | :---: |
| **6 sentences** in one paragraph | **5 paragraphs** ending in a section guide | **1 paragraph** with scope and significance |

> **Two exact openings**　Begin paragraph four of the introduction and the conclusion with `In this paper,`. Keep the English phrase in Chinese drafts too. Use declarative sentences throughout, including headings and captions.

### Six sentences in the abstract

| Sentence | Job |
| :---: | --- |
| **01** | Establish the value of the subject and the specific obstacle in one sentence. |
| **02** | Give the objective and the overall approach to that obstacle. |
| **03** | Describe the key assumptions, the design or the first analytical step. |
| **04** | State the central finding with a number, theorem or comparison when available. |
| **05** | Use a check, a second result or a boundary case to establish its scope. |
| **06** | Explain the decision, calculation or interpretation the finding makes possible. |

### Five paragraphs in the introduction

| Paragraph | Job |
| --- | --- |
| **01　Significance** | Explain the application or theoretical need and the consequence of the current limitation. |
| **02　Prior work** | Credit earlier results with verifiable sources and identify the conditions under which a gap remains. |
| **03　Method** | Explain which property of the method addresses that gap. Support any claim of novelty. |
| **04　Contribution** | Start with `In this paper,`. Describe the work, the results and the evidence that connects them to the gap. |
| **05　Roadmap** | Follow the actual section order and explain the task and contribution of each remaining section. |

### One paragraph in the conclusion

Begin with `In this paper,`. Return to the objective and method, state the strongest finding, and give its scope and concrete value. Keep every result traceable to the body of the paper.

### A worked example

Two sensors update simultaneously, each giving weight $a$ to the other sensor’s previous reading. The [sample introduction](examples/en.md) states the contribution precisely.

> In this paper, we use these recurrences to prove that a weight in $[0,1]$ guarantees convergence to the initial mean for every pair of readings exactly when $0<a<1$.

The sum stays constant. At each step the difference is multiplied by $1-2a$. This explains the strict bounds and why unequal readings just trade places at $a=1$. The [Chinese](examples/zh.md) and [English](examples/en.md) excerpts illustrate the structure with a self-contained calculation.

### Install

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

The [checker](skills/paper-structure-zh/scripts/check_structure.py) reads the file without modifying it. It checks counts and openings and flags lines with question marks. Abbreviations, equations, quoted titles and URLs can trigger false positives. Preserve quotations, source titles, formulas and code. Review the argument, references and evidence separately.
