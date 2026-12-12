# Reuse and permission · 使用与许可

This is an anonymous review copy. No new public licence is granted here for the article, translations, figure, notes or accompanying source. Permission for redistribution, publication or a change of attribution is outside this review copy.

本目录用于匿名审阅。论文、译文、图、说明和配套源码未在此另授公开许可证。对外分发、发表和署名由权利人决定。

## Source · 来源

* The paper independently states the mathematical question, with a direct reference to [Brown’s published conjecture](https://arxiv.org/pdf/1512.06409v3#page=54). Access to the Atlas snapshot is unnecessary. The [bibliography](tex/reference.tex), [proof map](MAP.md) and [literature comparison](PRIOR.md) identify the underlying arguments. The diagram and the illustration are typeset from local mathematical descriptions.
* No source archive of a cited paper, scan, external illustration, Lean library, private research file, TeX package or standalone font file is bundled. The anonymous text contains references to published authors in their scholarly capacity.
* 数学推导由正文给出，题面和文献按版本引用。交换图与示意图直接以 TeX 绘制。未打包外部论文原文、外部图片、私有原稿、Lean 库、排版宏包或独立字体文件。

## Typesetting · 排版

The four PDFs use embedded font subsets. The external font distributions and their notices are available from the following sources.

| Typeface / 字体 | Source and terms / 来源与条款 |
| --- | --- |
| STIX Two Text and STIX Two Math | [STIX Two OpenType](https://ctan.org/pkg/stix2-otf), STIX Fonts Project Authors, [SIL Open Font License 1.1](https://openfontlicense.org/open-font-license-official-text/). |
| Libertinus Sans | [Libertinus](https://ctan.org/pkg/libertinus-fonts), Libertinus Project Authors, [SIL Open Font License 1.1](https://openfontlicense.org/open-font-license-official-text/). |
| Fandol Song, Hei and Kai | [Fandol](https://ctan.org/pkg/fandol), Fandol team. The distribution specifies GPL version 3 with the font exception in the last paragraph of [COPYING](https://mirrors.ctan.org/obsolete/fonts/fandol/COPYING). |

For the OFL distinction between embedding in a document and bundling font software, see the [official FAQ, §§1.11–1.15](https://openfontlicense.org/ofl-faq/). The supplied TeX uses packages from a separately installed TeX distribution. The portable build uses `amsthm`. No local theorem package is copied.

PDF 仅嵌入使用到的字形子集。字体软件的许可各自适用。TeX 宏包从独立安装的发行版读取，通用编译使用 `amsthm`，不复制本机定理宏包。
