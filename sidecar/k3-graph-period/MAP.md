# Claim and evidence map · 结论与证据对照

[Entry · 入口](README.md) · [English article](output/pdf/paper-en.pdf) · [中文论文](output/pdf/paper-zh.pdf) · [Prior work · 文献核对](PRIOR.md)

The article is a mathematical manuscript for review. All section, theorem and equation numbers below are common to the two language editions. Each proof can be read from this copy. The historical identifiers at the end record provenance only.

本稿供数学审阅。中英文版共用以下节号、定理号和式号。阅读证明与复算证书只需本目录。文末的版本号用于溯源。

## Proof · 证明

| Claim / 结论 | Article / 正文 | Evidence and limit / 依据与限度 |
| --- | --- | --- |
| What the coaction tests · 余作用的判定对象 | [§1](tex/introduction-en.tex) · [第 1 节](tex/introduction-zh.tex), [§2](tex/period-en.tex) · [第 2 节](tex/period-zh.tex) | Equations (1.1)–(1.5) specify the graph, two framings and finite linear span. Equation (2.4) compares coefficient spaces by a tensor intersection. 保留 Tate 特征。未假定有效系数空间已对取逆封闭。 |
| Three actual chains · 三条实际积分链 | Lemmas 2.1 and 3.1, [§3](tex/sector-en.tex) · [第 3 节](tex/sector-zh.tex) | Use the intersection in (2.6), the rational inverse of (3.3), the endpoints (3.4) and the Jacobian (3.5). 只分出两个单位区间。解消后按实正交区的绝对收敛排除正链碰到极分支。 |
| Uniform Hodge bound · 全图统一界 | Theorem 4.2, [§4](tex/filtration-en.tex) · [第 4 节](tex/filtration-zh.tex) | The pole divisor in (4.4) has no positive part. A ratio of top forms descends to a constant. 模型中只删实际极点。该界对每个至少三圈的输入图成立，一圈单位与不存在的二圈图另计。 |
| Survival and multiplicity · 非消失与重数 | Lemma 4.3, (4.6)–(4.7) | Strictness on the finite image of the actual Betti map excludes a nonzero sum of lower weight. Polarizability of geometric pure pieces and one rational highest line give multiplicity one. 只在纯分次上分裂，无须数值周期映射单射。 |
| Physical K3 · 物理标架的 K3 | Theorem 1.1, [§5](tex/modular-en.tex) · [第 5 节](tex/modular-zh.tex), [§6](tex/surface-en.tex) · [第 6 节](tex/surface-zh.tex) | Equation (5.2) is a framed identity. Equation (5.9) is an identity of rational forms. The residue in (6.4) and ten logarithmic factors in (6.5) give $T(Y)(-11)$. 权 $24$ 结论属于两个标架共同决定的最小子商。 |
| A witness for each finite cutoff · 每一有限截止的见证 | Lemmas 7.1–7.3, [§7](tex/triangle-en.tex) · [第 7 节](tex/triangle-zh.tex) | The ordered tuple (7.5) fixes the deletion. The seven-edge identity (7.6) and (7.2) give two more independent logarithmic coordinates per step. 每步对抽象最高权商作 $(-2)$ 扭转。未认同各图的链或其在周期环中的具体拷贝。 |
| Instability · 不稳定性 | Theorem 1.2, [§8](tex/obstruction-en.tex) · [第 8 节](tex/obstruction-zh.tex) | For $n=2h-3$, $w=4h-8$, quotient first by $E_{n-1}$ and only then take weight $w$. Equation (8.3) leaves precisely one line in the specified copy. 每个有限整数 $h\geq8$ 均有失稳见证。此论证不判定七圈截止或全圈并。 |
| Necessary condition · 必要条件 | Theorems 8.1 and 9.3, [§9](tex/extension-en.tex) · [第 9 节](tex/extension-zh.tex) | Assuming stability of the union, (8.4) requires the second direction in the very same copy. Conditions (8.5), (9.4) and the failure of log canonicity apply to one contributing graph. 单素数条件和删点交换只用于进一步限制高圈图，不参与定理 1.2。 |

In particular a possible expression for the missing direction at eight loops could involve terms above weight $24$ and graphs of unboundedly high allowed loop order. Each expression must be finite. No numerical value, numerical transcendence, independence of ordinary periods, or complete description of the lower extensions of the minimal object is asserted.

八圈图的缺失方向若能由物理振幅表示，单项权可以超过 $24$，允许跨图消项。每个表达式只含有限项，事前不设圈数上界。本文没有求出普通积分的数值，也没有判定数值超越性、独立性或最小对象全部低权扩张。

## Certificate · 证书

| Program and exact record | Scope / 计算范围 |
| --- | --- |
| [modular.py](certificate/modular.py) · [modular.json](certificate/modular.json) | Sparsity of the specified graph, forest polynomials, three branches, reductions through edge eleven and the terminal quartic identity. 记录因子次数、项数及符号，程序本身检验多项式相等。 |
| [quartic.py](certificate/quartic.py) · [quartic.json](certificate/quartic.json) | Support of the geometric singular locus via ideal membership, the Hessian ranks, fourteen lines and the $20\times20$ matrix of determinant $-7$. 交数规则和伴随、Gysin 论证由第 6 节给出。 |
| [sector.py](certificate/sector.py) · [sector.json](certificate/sector.json) | Additional checks for this edition. The 3,785 trees reproduce (5.1) term by term. The program checks the two Jacobians, the eleven terms of the last resultant and the three counts $63,73,183$ at the prime two. 补充证书复用边表及森林函数，另按全图生成树比对。 |

[Replay](certificate/replay.sh) regenerates all three JSON records with assertions enabled. The result of each comparison was byte-for-byte equality. The mathematical proof supplies the chain comparison, filtration arguments and induction for all $h$.

三项记录均已逐字节复算。程序只检验有限代数事实，未机器证明半代数链、实现范畴、过滤严格性或无穷递推。

## Formal status · 形式化状态

| Scope | Mathematical status / 数学状态 | Lean compilation / Lean 编译 | Comparator acceptance / Comparator 验收 |
| --- | --- | --- | --- |
| Theorems 1.1, 1.2 and 4.2 | Written proofs for review · 纸面证明待审 | None · 无 | None · 无 |
| Theorems 8.1 and 9.3 | Necessary consequences with the hypotheses shown · 依所列假设的必要条件 | None · 无 | None · 无 |
| Atlas 8, unrestricted span | Unresolved here · 本文未解 | No solution · 无解答编译 | None · 无 |

The formalization record at revision `b3540d760ea505fa79580a1fc5e605c572bbb276` for this problem records a blocker dated 2026-11-26. Both recorded reviews concern the missing definitions of the full relative realization, the two framings and the constant coaction. A pass for that description does not verify any solution. No Lean compilation or theorem replay was run for this edition.

题面复核的通过项只针对定义缺口的描述。上述书面证明、精确代数脚本、Lean 编译、Comparator 验收分属不同的证据范围。本目录不含 Lean 工程。

## Provenance · 固定版本

The statement checked on 2026-12-12 was the 2026-10-08 text of Problem 8 at revision `2488fbb697a7dd542e85dccd35baa1ad87614cc2`, unchanged at `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`. Its Git blob is `a6b01edc8c4007f8b44813342f75140e6f4dea80` and the exact text has SHA-256 `1455f02e01c61e19c859148009e3bb84e7e4294e1fe67cb3f5c2c0bb66bf4404`. The two reference copies with expanded links have matching SHA-256 `57e164670f457405898fad01292466c7d6770c06ebc2843ee50d059a8806db5c`. The source snapshot is access-controlled. The public mathematical formulation is [Brown, Definition 9.6 and Conjecture 2](https://arxiv.org/pdf/1512.06409v3#page=53).

早期工作稿保留了前三边分区和最后的有理换元，也指出中间的相对标架传递尚有缺口。下列各版本按数学内容列出。版本标识只供持有原稿者查对，独立副本无须访问这些历史记录。

| Revision | Material used / 采用的内容 |
| --- | --- |
| `57a549629788cb534299abb5bd03a0473756a24b` | Earlier positive-sector and final-coordinate calculations, `modular-simplex-route.md` and `modular-framing-route.md`. 早期报告不作为完整 K3 证明。 |
| `7bb1d65cd1b5d5c73623843442b963d002a40f37` | `modular.md`, `quartic.md` and `logarithmic.md`. Both original scripts and both original records are unchanged. 三分区、纯分次与曲面核验。 |
| `977977c7a99011cc3464bd175798600b702075c9` | `star.md` and the first form of `obstruction.md`, with the unweighted comparison in `completion.md`. 三价点界、八圈障碍与单素数判据。 |
| `1b3f5c48148bf03b6a267619e410b138a3e5773a` | `five.md`, `triangle.md` and the refined `obstruction.md`. 交换、双三角形递推及同一张图上的限制。 |
| `eeb7233507bd666a863f55e7826308c2dce6a1cb`, `e0902c134746c6cc1f186989e3602c0ec87081b4` | Checked subsequent revisions. They add other sufficient tests and a different normalization. The arguments used above are unchanged. 未把后续研究路线作为本稿前提。 |
| `9de9c748590391e023f2aaa69a4d0aa5217fea71` | Subsequent three-arm and seven-loop calculations were checked for scope. They do not change the sources of the proofs here. 新版未判定七圈全部低层系数。本文不依赖这批计算或其在研结论。 |

A separate written check of the core derivation, including the finite-cutoff extension, has SHA-256 `cf718a9b9c1735c9a753bc4d3fa0bc6db6d77c5efa0110db8a53269ac6cef7cf`. It is a reading of the proof, without a formal verification or a claim of publication priority. The simultaneous condition in §8 is written here with the same argument at variable $h$. The article does not rely on any low-weight classification.

另有纸面核对记录覆盖核心推导和有限截断的推广。本文第 8 节把八圈的同图限制按相同论证写到一般 $h$。全文不依赖低权分类，也不据检索结果主张优先权。
