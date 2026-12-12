# A K3 subquotient of an eight-loop amplitude and coaction instability at finite loop order

**八圈模图物理周期的 K3 子商与有限圈截断的余作用不稳定性**

[中文论文](output/pdf/paper-zh.pdf) · [English article](output/pdf/paper-en.pdf) · [重要性说明](output/pdf/significance-zh.pdf) · [Statement of significance](output/pdf/significance-en.pdf)

Anonymous mathematical manuscript for review. Theorem 1.1 identifies the highest weight quotient of the minimal realization of the eight-loop modular graph with its physical form and positive simplex. Exactly one copy of $T(Y)(-11)$ occurs in weight $24$. Theorem 1.2 gives a witness to instability of the canonical primitive $\phi^4$ amplitude span through $h$ loops for every finite integer $h\geq 8$. **Stability of the union over all loop orders remains open.**

匿名数学审阅稿。正单纯形与费曼形式共同保留的最高权商为二秩，型为 $(13,11)$、$(11,13)$。双三角形递推为每个有限截止 $h\geq 8$ 各给出一张不同的见证图。允许任意高圈图和有限跨圈消项后，仍须判定能否补出同一具体拷贝中的另一方向。未宣称解决全圈闭性、七圈截断或普通数值周期的独立性。

## Reading guide · 审阅入口

| Document / 文档 | 中文 | English |
| --- | --- | --- |
| Article with references / 含文献的论文全文 | [19 页 PDF](output/pdf/paper-zh.pdf) · [TeX](tex/paper-zh.tex) | [21-page PDF](output/pdf/paper-en.pdf) · [TeX](tex/paper-en.tex) |
| Significance / 重要性说明 | [2 页 PDF](output/pdf/significance-zh.pdf) · [TeX](tex/significance-zh.tex) | [2-page PDF](output/pdf/significance-en.pdf) · [TeX](tex/significance-en.tex) |

* [Claim and evidence map · 结论与证据](MAP.md) records the hypotheses, proof locations, exact calculations, fixed source revisions and formal status. 本稿给出数学证明和有限代数证书，无已编译 Lean 解答或 Comparator 验收。
* [Prior work and scope · 文献与范围](PRIOR.md) identifies earlier non-Tate statements and the local differences between printed formulas. 原文的非 Tate 解释、点数和绝对上同调结果均有明确归属。
* [Use and permission · 使用与许可](NOTICE.md) covers the review copy, embedded fonts and external dependencies. 暂供匿名审阅。

To audit the central argument, compare (5.2) with (5.9). The first is an equality of periods on three actual positive regions. The second identifies top forms in function fields. Lemma 4.3 is what allows the second calculation to be used without replacing the chains. In §8, taking the quotient before passing to the weight graded piece explains why higher-weight cancellation causes no gap.

建议先看式 (5.2) 保存的可变端点，再看式 (5.9) 中十个独立对数坐标。由引理 4.3 的式 (4.7) 排除低权残留后，可查第 7 节递推与第 8 节指定拷贝的交线。最后一节只加强全圈稳定性所需的条件。

## Reproduction · 独立重现

Use this directory as the working directory. Files in the parent repository, personal TeX settings, a bibliography service and a proof assistant are unnecessary. The portable build writes into `.build/portable/`, leaving the supplied PDFs unchanged. A PDF rebuild needs a POSIX shell, `latexmk` and TeX Live with XeLaTeX, `xeCJK`, `unicode-math`, TikZ and the other packages in [the preamble](tex/style.tex). The tested installation was TeX Live 2025 with STIX Two, Libertinus Sans and [Fandol](https://ctan.org/tex-archive/obsolete/fonts/fandol). The diagrams and bibliography are included.

在本目录运行以下命令。第一项可单独核对收到的文件。第二项检查现成 PDF、配对 TeX 与证书记录。第三项在 SymPy 1.14.0 下重新计算三份证书。最后两项在不读取个人 TeX 配置的情况下重建并检查四份文档。

```sh
shasum -a 256 -c SHA256SUMS
uv run --no-project python -B check.py
sh certificate/replay.sh
sh build.sh
uv run --no-project python -B check.py --build portable
```

The checks use Python 3.9 or later and Poppler's `pdfinfo`, `pdffonts` and `pdftotext`. The algebra programs require SymPy 1.14.0. Without a cached dependency, `uv` may need a network connection to install it. With a ready Python environment containing that version, the following commands use only installed tools.

已备好相应版本的 Python 和 SymPy 时也可离线运行下列命令。证书重放采用精确算术，逐字节比较重新生成的 JSON，不修改随附记录。

```sh
python3 -B check.py
sh certificate/replay.sh python3 -B
```

For a local configuration that selects XeLaTeX from the first line and writes to `tex/.aux/`, `sh build.sh --local` uses that configuration and loads `yurie-thm` when available. The portable mode instead uses `amsthm`. Both modes accept an optional command prefix and its arguments after the mode flag. Each entry is compiled separately. To check the local mode, use `uv run --no-project python -B check.py --build local`.

本机模式按各主文件首行选择引擎。通用模式显式指定 XeLaTeX 和输出目录，使用标准定理环境。两种方式都逐个文档编译，可在模式选项后传入命令前缀及其参数。改变字体、TeX 宏包或 PDF 后端可能改变分页和哈希值。

## Verification · 核对记录

Both builds returned clean final logs. All four pairs of locally and portably built PDFs had identical layout-preserving text extraction. The articles agree on 89 labels and 14 bibliography entries. Together the eleven paired TeX units in each language contain 755 inline expressions, 81 displays, 138 cross-references and 44 citation calls, in addition to the shared figure and reference sources. The three computed records agree byte for byte with the supplied data. The [checker](check.py) compares paired sources and validates document metadata, embedded subsets, external links and the [manifest](SHA256SUMS). These checks do not verify the mathematical inferences.

两种方式的最终日志都没有缺字、盒子溢出、未解析引用或其他警告。比较包括逐行的行内公式多重集、行间数学环境、交叉引用、文献键和编号。交付 PDF 已去除作者字段，使用嵌入的字体子集。重建文件、日志和同步定位数据不属于审阅副本。
