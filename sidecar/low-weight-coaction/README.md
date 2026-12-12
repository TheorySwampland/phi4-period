# The low-weight coaction on motivic graph periods

**动机图周期的低权余作用**

[English article](output/pdf/paper-en.pdf) · [中文论文](output/pdf/paper-zh.pdf) · [Significance](output/pdf/significance-en.pdf) · [重要性说明](output/pdf/significance-zh.pdf)

Let $A$ be Brown’s constant motivic graph period space with the simplex framing, and $V$ the rational span of canonical primitive $\phi^4$ amplitudes. Theorem 1.1 gives $W_5 A=\mathbb Q\,1$ and $W_6 A=W_7 A=V\cap W_7 A=\mathbb Q\,1\oplus\mathbb Q\,\zeta^{\mathfrak m}(3)$. It allows finite sums across all loop orders and retains the Tate character. **Coaction closure in unrestricted weight remains open.**

本文在完整实现范畴中确定全圈 Hodge 权七以内的图周期。两个方向由双边图和四面体的规范振幅给出。对固定图允许任意相对 de Rham 类时，出现第二个方向的充要条件是图含有四面体的细分。这是定理 1.2 的内容。证明未假定数值周期映射单射。

## Reading guide · 审阅入口

| Document / 材料 | 中文 | English |
| --- | --- | --- |
| Full paper with references / 论文全文含参考文献 | [PDF，26 页](output/pdf/paper-zh.pdf) · [TeX](tex/paper-zh.tex) | [PDF, 29 pages](output/pdf/paper-en.pdf) · [TeX](tex/paper-en.tex) |
| Significance / 重要性说明 | [PDF，2 页](output/pdf/significance-zh.pdf) · [TeX](tex/significance-zh.tex) | [PDF, 2 pages](output/pdf/significance-en.pdf) · [TeX](tex/significance-en.tex) |

* [Claim and proof map / 结论与证明对照](MAP.md) connects the two editions to the fixed mathematical derivation and distinguishes the formal status. 本文给出数学证明，未声称有已编译的 Lean 解答或 Comparator 验收。
* [Prior work / 文献与查重](PRIOR.md) distinguishes Brown’s prediction from his published weight-two result, the ordinary wheel integrals, other coactions and public formalizations.
* [Reuse and permission / 使用与许可](NOTICE.md) describes the source and font terms. This is an anonymous review copy.

For a detailed reading, start with the comparison of column filtrations in (4.3), then the scalar averaging calculation (5.4)–(5.5). Theorem 6.4 uses a different, ordinary face complex to retain arithmetic extensions. The connecting map (7.4) and the boundary estimate in Lemma 8.1 together explain why the numerical value of the tetrahedron suffices to identify its motivic class. Equation (9.1) gives the full coaction.

建议先核对式 (4.3) 中带法向对数的过滤比较，再核对式 (5.4)–(5.5) 中同尺度截断与平均。定理 6.4 改用普通面复形以保留算术扩张。式 (7.4) 的连接映射与引理 8.1 的相对权界共同说明为何此时能用四面体的数值确定动机系数。式 (9.1) 给出完整余作用。

## Reproduction · 独立重现

Copy the directory containing this file, including `tex/` and `output/pdf/`. No parent repository, personal TeX configuration, external bibliography processor, private data, network request or Lean project is needed for the build. The source includes the [reference list](tex/reference.tex), [face illustration](tex/average.tex) and [two graph drawings](tex/example.tex).

从本文件所在目录运行下列命令。通用模式使用标准 TeX Live 的 XeLaTeX 与 `amsthm`，忽略个人配置，在 `.build/portable/` 内编译，不覆盖随附的四份 PDF。文献和插图都在本目录中。

```sh
sh build.sh
uv run --no-project python -B check.py --build portable
```

The build requires a POSIX shell, `latexmk` and a TeX installation with XeLaTeX, `xeCJK`, `unicode-math`, `tikz-cd` and the other packages loaded by [the shared preamble](tex/style.tex). The tested distribution is TeX Live 2025, with STIX Two Text and Math, Libertinus Sans and Fandol. On installations without Fandol, the original font files are available from the [CTAN archive](https://ctan.org/tex-archive/obsolete/fonts/fandol). The script fixes the document date in UTC. Changes to fonts, TeX packages or the PDF backend can change file hashes and pagination.

本机配置模式由 `sh build.sh --local` 选择。它使用主文件第一行的 XeLaTeX 标记、`latexmk` 自动切换到源文件目录及 `tex/.aux/` 输出约定，并在可用时加载 `yurie-thm`。该模式的成品写至 `.build/local/pdf/`。通用模式显式指定引擎与输出目录，不需要这个本地宏包。两种模式都支持将附加命令及参数逐份加在 `latexmk` 前。

## Check · 校验

The supplied PDFs can be checked independently of a rebuild. Python 3.9 or later with the standard library and Poppler’s `pdfinfo`, `pdffonts` and `pdftotext` are sufficient. An installed `python3 -B` may replace `uv run --no-project python -B`.

```sh
(cd output/pdf && shasum -a 256 -c SHA256SUMS)
uv run --no-project python -B check.py
```

The [checker](check.py) compares paired TeX expressions, environments, references and citations, tests the delivered [PDF digests](output/pdf/SHA256SUMS) and checks language, author metadata, font embedding and links. With `--build portable` or `--build local` it reads the corresponding final logs and compares the numbering of the rebuilt articles. It compares inline expressions as multisets within each file so that translated sentences can place a formula before or after the noun it qualifies.

上述校验检查两版数学表达式、交叉引用、文献键、PDF 摘要及匿名元数据。重建模式另检查最终日志和编号。行内公式在同一节源文件中按重数比较，允许翻译调整语序。数学论证仍须据正文审阅。

Both build modes were checked on the supplied sources. The four corresponding PDF pairs had identical extracted text, including the layout-preserving comparison. The portable build used no personal TeX tree. The two language editions agree on all 32 cited entries and 60 label values.

本次核对涵盖 11 组配对 TeX 文件。每种语言各有 1,119 个行内数学片段和 88 个行间数学环境，另有两版共用的图和文献。两种编译模式的最终日志均未报告缺字、盒子溢出或未解析的引用。

Only the files listed here and their local source dependencies belong to the review package. Generated scratch directories, logs and SyncTeX files are excluded.
