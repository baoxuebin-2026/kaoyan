# -*- coding: utf-8 -*-
"""
Process pending zone file: MinerU_markdown_张宇2027考研数学一四套预测卷
Deep cleanup, frontmatter formatting, 4-paper split, and Base board generation.
"""

import os
import re
from pathlib import Path

raw_file = Path(r"E:\kaoyan\00_PDF转MD待检区\MinerU_markdown_张宇2027考研数学一四套预测卷（纯净试题版）_2125967762852519936.md")
dest_dir = Path(r"E:\kaoyan\考研数学\张宇2027考研数学一四套预测卷")
dest_dir.mkdir(parents=True, exist_ok=True)

archive_dir = Path(r"E:\kaoyan\_archive")
archive_dir.mkdir(parents=True, exist_ok=True)

with open(raw_file, "r", encoding="utf-8") as f:
    full_text = f.read()

# Split into 4 papers
parts = re.split(r'# 2027 年全国硕士研究生招生考试\s*\n+# 数学（一）预测卷（([一二三四])）', full_text)

# parts structure: [header_part, '一', content_1, '二', content_2, '三', content_3, '四', content_4]
papers_raw = {
    parts[1]: parts[2],
    parts[3]: parts[4],
    parts[5]: parts[6],
    parts[7]: parts[8],
}

def general_clean(text: str) -> str:
    # 替换 MinerU 识别异常符号
    t = text
    t = re.sub(r'\\operatorname\*\s*\{\s*l\s*i\s*m\s*\}\s*_\s*\{\s*n\s+([\\a-zA-Z0-9]+)\s*\}', r'\\lim_{n \\to \1}', t)
    t = re.sub(r'\\operatorname\*\s*\{\s*l\s*i\s*m\s*\}', r'\\lim', t)
    t = re.sub(r'\\operatorname\*\s*\{\s*m\s*i\s*n\s*\}', r'\\min', t)
    t = re.sub(r'\\operatorname\*\s*\{\s*m\s*a\s*x\s*\}', r'\\max', t)
    t = re.sub(r'\\sharp\s*\\nmid\s*\\mathrm\s*\{\s*t\s*f\s*\}', r'\\text{其他}', t)
    t = re.sub(r'\{\s*\\mathord\s*\{\s*\\mathbb\s*\{\s*H\s*\}\s*\}\s*\\nmid\s*\\mathrm\s*\{\s*H\s*\}\s*\}', r'\\text{其他}', t)
    
    # 修复选择题选项括号粘连
    t = re.sub(r'（\(A\)', r'（ ）\n(A)', t)
    t = re.sub(r'，则\s*）\(A\)', r'，则 （ ）\n(A)', t)
    t = re.sub(r'则\s*（\s*\(A\)', r'则 （ ）\n(A)', t)
    t = re.sub(r'（\s*\(A\)', r'（ ）\n(A)', t)
    
    # 整理选项间距
    t = re.sub(r'\(A\)\s*', r'\n(A) ', t)
    t = re.sub(r'\s*\(B\)\s*', r'\t(B) ', t)
    t = re.sub(r'\s*\(C\)\s*', r'\n(C) ', t)
    t = re.sub(r'\s*\(D\)\s*', r'\t(D) ', t)
    
    # 修复多余的独立空行和括号
    t = re.sub(r'\n{3,}', '\n\n', t)
    return t

# Clean Paper 1
p1 = papers_raw['一']
p1 = general_clean(p1)
p1 = p1.replace("③ 若曲线 ③若曲线 $y = f ( x )$ 在区间 [−1,1] 上是凹的，则其切线斜率在 [−1,1] 上单调递增。 在区间[-1,1] 上是凹的，则其切线斜率在[-1,1] 上单调递增。",
                "③ 若曲线 $y = f(x)$ 在区间 $[-1, 1]$ 上是凹的，则其切线斜率在 $[-1, 1]$ 上单调递增。")
p1 = p1.replace(r"\int _ { 7 } ^ { 8 } f ( x ) \ \mathrm { d } x =$ 一", r"\int_{7}^{8} f(x) \mathrm{d}x =$ ____")
p1 = p1.replace(r"且 $X  Y$ 相互独立", r"且 $X, Y$ 相互独立")
p1 = p1.replace(r"求 $\mathrm { E } ( \hat { \theta } )  \mathrm { D } ( \hat { \theta } )$", r"求 $\mathrm{E}(\hat{\theta})$ 与 $\mathrm{D}(\hat{\theta})$；")

# Clean Paper 2
p2 = papers_raw['二']
p2 = general_clean(p2)
p2 = p2.replace(r"$a _ { n } = \left[ \sum _ { k = 1 } ^ { n } { \frac { 1 } { 2 ( 1 + 2 + \cdots + k ) } } \right] ^ { r }$ 11. 设 ，则 $\operatorname* { l i m } _ { n \to \infty } a _ { n } =$",
                r"11. 设 $a_n = \left[ \sum_{k=1}^n \frac{1}{2(1+2+\cdots+k)} \right]^n$，则 $\lim_{n \to \infty} a_n = $ ____")
p2 = p2.replace(r"$\lambda _ { i } ( i = 1 , 2 , 3 )$ ），则$\begin{array} { r l r } { \mathrm { r } ( \lambda _ { 1 } \alpha \alpha ^ { \mathrm { T } } + \lambda _ { 2 } \beta \beta ^ { \mathrm { T } } + \lambda _ { 3 } \gamma \gamma ^ { \mathrm { T } } ) } & { { } } & { } \end{array}$",
                r"$\lambda_i (i=1,2,3)$，则 $\operatorname{r}(\lambda_1 \alpha\alpha^\mathrm{T} + \lambda_2 \beta\beta^\mathrm{T} + \lambda_3 \gamma\gamma^\mathrm{T})$")
p2 = p2.replace(r"$A _ { i j } ( i , j = 1 , 2 , 3 )$ ），其中", r"$A_{ij} (i,j=1,2,3)$，其中")
p2 = p2.replace(r"则该微分方程是 0", r"则该微分方程是 ____.")
p2 = p2.replace(r"求 $f ( u )$ 0", r"求 $f(u)$。")
p2 = p2.replace(r"$( x \geq 0 )$ ），且", r"$(x \ge 0)$，且")
p2 = p2.replace(r"(1) 求 $\mathrm { P } \{ Y = 0 \}$ 及 的分布函数；判断 是否为连续型随机变量，并说明理由；",
                r"(1) 求 $\mathrm{P}\{Y = 0\}$ 及 $Y$ 的分布函数；判断 $Y$ 是否为连续型随机变量，并说明理由；")
p2 = p2.replace("— 预测卷（二）试题完 —", "").strip()

# Clean Paper 3
p3 = papers_raw['三']
p3 = general_clean(p3)
p3 = p3.replace(r"(常数 $p > 0 , q > 0 )$ ）的解", r"(常数 $p > 0, q > 0$) 的解")
p3 = p3.replace(r"④ $\operatorname { r } ( B ) > \operatorname { r } \left[ { \binom { A ^ { \mathrm { T } } A } { B ^ { \mathrm { T } } B } } \right]$ C",
                r"④ $\operatorname{r}(B) > \operatorname{r}\begin{bmatrix} A^\mathrm{T}A \\ B^\mathrm{T}B \end{bmatrix}$；")
# Fix relation symbols in Q7
p3 = re.sub(
    r'① 若 A 与 C 等价，B 与 D 等价，则.*?\( C \\begin\{array\} \{ c c \} \{ \{ C \} \} & \{ \{ O \} \} \\\\ \{ \{ O \} \} & \{ \{ D \} \} \\end\{array\} \\right\)',
    r'① 若 $A$ 与 $C$ 等价，$B$ 与 $D$ 等价，则 $\\begin{pmatrix} A & O \\\\ O & B \\end{pmatrix}$ 与 $\\begin{pmatrix} C & O \\\\ O & D \\end{pmatrix}$ 等价；',
    p3, flags=re.DOTALL
)
p3 = re.sub(
    r'② 若 A 与 C 相似，B 与 D 相似，则.*?\( C \\begin\{array\} \{ l l \} \{ C \} & \{ O \} \\\\ \{ O \} & \{ D \} \\end\{array\} \\right\)',
    r'② 若 $A$ 与 $C$ 相似，$B$ 与 $D$ 相似，则 $\\begin{pmatrix} A & O \\\\ O & B \\end{pmatrix}$ 与 $\\begin{pmatrix} C & O \\\\ O & D \\end{pmatrix}$ 相似；',
    p3, flags=re.DOTALL
)
p3 = re.sub(
    r'③ 若 A 与 C 合同，B 与 D 合同，则.*?\( C \\begin\{array\} \{ l l \} \{ C \} & \{ O \} \\\\ \{ O \} & \{ D \} \\end\{array\} \\right\)',
    r'③ 若 $A$ 与 $C$ 合同，$B$ 与 $D$ 合同，则 $\\begin{pmatrix} A & O \\\\ O & B \\end{pmatrix}$ 与 $\\begin{pmatrix} C & O \\\\ O & D \\end{pmatrix}$ 合同。',
    p3, flags=re.DOTALL
)
p3 = p3.replace(r"在 $X = x \left( 0 < x < 1 \right)$ 的条件下", r"在 $X = x (0 < x < 1)$ 的条件下")
p3 = p3.replace(r"{ \mathrm { ~ d } } t$ t，则", r"\mathrm{d}t$，则")
p3 = p3.replace(r"令 $Y = | X |$ C", r"令 $Y = |X|$。")
p3 = p3.replace("— 预测卷（三）试题完 —", "").strip()

# Clean Paper 4
p4 = papers_raw['四']
p4 = general_clean(p4)
# Q2 options
p4 = re.sub(
    r'2\.\s*设 y\(x\) 是微分方程.*?当 x → 0 时，y\(x\) （ ）.*?\$\$\s*x\s*\^\s*\{3\}\s*\$\$',
    r'''2. 设 $y(x)$ 是微分方程 $x y' - y = x (y - 2x)$ 满足 $\\lim_{x \\to 0} \\frac{y(x)}{x} = 0$ 的解，则当 $x \\to 0$ 时，$y(x)$ （ ）
(A) 与 $x^2$ 同阶但不等价\t(B) 与 $x^2$ 等价
(C) 与 $x^3$ 同阶但不等价\t(D) 与 $x^3$ 等价''',
    p4, flags=re.DOTALL
)
# Q5 stem
p4 = re.sub(
    r'\$\$\s*A = \(\\alpha , \\beta , \\gamma\).*?\$\$[\s\S]*?通解为 （ ）',
    r'''5. 设 $A = (\\alpha, \\beta, \\gamma)$ 为 3 阶正交矩阵，$k$ 为任意常数，则方程组 $\\begin{pmatrix} \\alpha\\alpha^\\mathrm{T} \\\\ \\beta\\beta^\\mathrm{T} \\end{pmatrix} x = \\begin{pmatrix} \\alpha \\\\ \\beta \\end{pmatrix}$ 的通解为 （ ）''',
    p4
)
p4 = p4.replace(r"则 $\sum _ { n = 1 } ^ { \infty } ( n b _ { 2 n } ) ^ { n } =$ C", r"则 $\sum_{n=1}^\infty (n b_{2n})^n = $ ____")
p4 = p4.replace(r"恰有一个事件发生的概率为 C", r"恰有一个事件发生的概率为 ____.")
p4 = p4.replace(r"$- \infty < x < + \infty$ 0", r"$-\infty < x < +\infty$。")
p4 = p4.replace(r"22.（本题满分 分）", r"22.（本题满分 12 分）")
p4 = p4.replace("— 预测卷（四）试题完 —", "").strip()

papers_cleaned = {
    '一': p1.strip(),
    '二': p2.strip(),
    '三': p3.strip(),
    '四': p4.strip()
}

paper_nums = ['一', '二', '三', '四']
for i, num in enumerate(paper_nums):
    prev_link = f"[[2027年数学一张宇预测卷（{paper_nums[i-1]}）|⬅️ 上一卷]]" if i > 0 else "第一卷"
    next_link = f"[[2027年数学一张宇预测卷（{paper_nums[i+1]}）|下一卷 ➡️]]" if i < 3 else "最后一卷"
    
    header = f"""---
title: "2027年考研数学一 张宇4套预测卷（卷{num}）"
type: 冲刺模拟卷复盘
subject: 考研数学
source: "张宇2027考研数学一四套预测卷（纯净试题版）"
paper: "预测卷（{num}）"
difficulty: "⭐️⭐️⭐️⭐️"
score_total: 150
score_actual: 
status: 待模考
tags:
  - 冲刺模拟卷
  - 押题卷复盘
  - 考研数学
  - 数学一
  - 张宇4套卷
---

# 2027 年全国硕士研究生招生考试 数学（一）预测卷（{num}）

> [!NOTE] 模考总览与复盘导航
> - **科目**：考研数学一（科目代码：301）
> - **整卷难度**：⭐️⭐️⭐️⭐️ | **总分 / 时限**：150 分 / 180 分钟
> - **试卷结构**：选择题 10 道 (50分) | 填空题 6 道 (30分) | 解答题 6 道 (70分)
> - **模考状态**：`待模考` | **实得分数**：`____ / 150`
> - **全套导航**：{prev_link} · [[张宇4套卷模考看板.base|📊 模考总看板]] · {next_link}

---
"""
    footer = f"""

---

## 模考复盘与盲区自查

> [!TIP]- 模考核心分析记录区（做完后展开填写）
> ### 1. 失分题号与归因
> - **选择题失分**：
> - **填空题失分**：
> - **解答题失分**：
> 
> ### 2. 知识盲区与回流母稿计划
> - [ ] 盲区 1：
> - [ ] 盲区 2：

---
**试卷导航**：{prev_link} · [[张宇4套卷模考看板.base|返回看板]] · {next_link}
"""
    body = papers_cleaned[num]
    # Ensure headings formatting
    full_content = header + "\n" + body + "\n" + footer
    
    out_file = dest_dir / f"2027年数学一张宇预测卷（{num}）.md"
    with open(out_file, "w", encoding="utf-8") as out_f:
        out_f.write(full_content)
    print(f"Generated: {out_file.name}")

# Create .base board
base_content = """filters:
  and:
    - file.hasTag("张宇4套卷")
properties:
  note.title:
    displayName: 试卷名称
  note.paper:
    displayName: 试卷分卷
  note.difficulty:
    displayName: 预估难度
  note.score_actual:
    displayName: 实得分数
  note.status:
    displayName: 模考进度
views:
  - type: table
    name: 4套卷模考统计表
    order:
      - title
      - paper
      - difficulty
      - score_actual
      - status
    sort:
      - property: file.name
        direction: ASC
  - type: kanban
    name: 模考复盘看板
    groupBy:
      property: status
      direction: ASC
    order:
      - title
      - score_actual
"""

base_file = dest_dir / "张宇4套卷模考看板.base"
with open(base_file, "w", encoding="utf-8") as bf:
    bf.write(base_content)
print(f"Generated board: {base_file.name}")

# Move raw file to _archive
archived_path = archive_dir / raw_file.name
if raw_file.exists():
    os.replace(raw_file, archived_path)
    print(f"Archived raw file to: {archived_path}")

print("Processing complete!")
