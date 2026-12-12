# Use and permission · 使用与许可

This is an anonymous review copy. It does not grant a public licence for the article, translations, figures, notes, code or data. Rights and permissions for external distribution, publication and attribution remain with the respective rights holders. The source files needed to reproduce the results are included for review. No public release is made here.

本目录供匿名审阅和复算。论文、译文、图、说明、代码与数据未在此另授公开许可。对外分发、发表及署名须由相应权利人决定。附上复算所需源码不代表已经公开授权。

## Mathematical source · 数学来源

* The question is restated with reference to [Brown's public formulation](https://arxiv.org/pdf/1512.06409v3#page=53). The [bibliography](tex/reference.tex), [prior-work comparison](PRIOR.md) and [proof map](MAP.md) distinguish published inputs and the mathematical arguments in this edition. The two diagrams are drawn directly in TeX from the edge list and the local operation.
* The two original algebra programs and their JSON records are reproduced from the fixed research version identified in [the map](MAP.md). The supplementary program checks the positive coordinates and tree supports with the same labelling. No third-party source tree, paper scan, figure, private statement file or proof assistant library is included. No additional public licence accompanied the two research programs in that snapshot.
* 题面按公开文献独立陈述。八圈图和双三角形示意图由边表直接绘制。两份原有程序及相应数据按固定版本保留，补充程序使用同一标号。本目录不附外部论文原件、外部图片、私有题面文件或证明库。原研究程序未附单独的公开许可证。

## Dependency · 依赖

The TeX distribution, fonts and symbolic algebra software are external dependencies. Only the font subsets used by the documents are embedded. No standalone font, package or executable is redistributed.

| Dependency | Source and terms / 来源与条款 |
| --- | --- |
| STIX Two Text and Math | [STIX Fonts Project Authors](https://ctan.org/pkg/stix2-otf), [SIL Open Font License 1.1](https://openfontlicense.org/open-font-license-official-text/). |
| Libertinus Sans | [Libertinus Project Authors](https://ctan.org/pkg/libertinus-fonts), [SIL Open Font License 1.1](https://openfontlicense.org/open-font-license-official-text/). |
| Fandol Song, Hei and Kai | [Fandol team](https://ctan.org/pkg/fandol), GPL version 3 with the special font embedding exception at the end of the supplied [COPYING](https://mirrors.ctan.org/obsolete/fonts/fandol/COPYING). |
| SymPy | [SymPy 1.14.0](https://pypi.org/project/sympy/1.14.0/), [BSD licence](https://github.com/sympy/sympy/blob/1.14.0/LICENSE). |

The [OFL FAQ](https://openfontlicense.org/ofl-faq/) discusses embedding in documents. The font notices, including the final exception in Fandol's COPYING, were checked against the installed distribution. The portable build uses standard `amsthm`. The optional local theorem package is not distributed.

PDF 仅嵌入使用到的字形子集。已对照字体发行包的许可证和嵌入例外。通用模式不依赖个人定理宏包。TeX 宏包、字体文件和符号代数软件由使用者所在环境单独提供。
