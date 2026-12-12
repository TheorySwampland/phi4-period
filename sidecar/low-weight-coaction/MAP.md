# Claim and proof map · 结论与证明对照

**The proof is given in the two articles.** The identifiers below distinguish a derivation, a reading of that derivation and a formal verification. All steps needed for the result are in the articles or their cited mathematical references. None of the historical files is a build dependency.

**结论以两版论文给出的数学证明为依据。** 下列标识区分原推导、对原推导的审读与形式化核验。正文及所引数学文献包含证明所需的全部内容。重现排版不依赖历史文件。

## Theorem · 定理

| Result / 结论 | Proof / 证明 | Boundary / 边界 |
| --- | --- | --- |
| Theorem 1.1 / 定理 1.1 | $W_5A=\mathbb Q\,1$ and $W_6A=W_7A=V\cap W_7A=\mathbb Q\,1\oplus\mathbb Q\,\zeta^{\mathfrak m}(3)$, by §§2–9 | All loop orders and finite sums. 允许任意圈数和有限跨图消项。权指 Hodge 权。 |
| Theorem 1.2 / 定理 1.2 | A $K_4$ subdivision detects the second direction of $W_7A_G$, by Lemmas 2.3, 3.3, 3.4 and 8.2 | The fixed functional allows all relative classes. 这里不主张单个规范振幅的循环表示就是 $A_G$。 |
| Equation (9.1) / 式 (9.1) | The upper triangular matrix of the single zeta extension has quotient character $(\mathbb L^{\mathrm{dR}})^3$ | The de Rham coefficient is placed first. 只翻转因子，不归一化 Tate 特征标。 |
| Equation (9.2) / 式 (9.2) | Independent translations of finitely many odd zeta extensions exclude one factor $\zeta^{\mathfrak m}(2)$ times a nonzero polynomial in those zetas | Motivic exclusion. 未断言高权类的数值不能等于 $\zeta(2)$。 |
| Equation (1.2) / 式 (1.2) | The unrestricted inclusion $\Delta_LV\subseteq\mathcal O(C_{0,0})\otimes V$ is the original question | **Open in this work.** 未证明全权闭性、一般降圈或乘法闭性。 |

## Argument · 论证

The two articles have matching section, theorem, equation and reference numbers. The column for the origin uses the file names of a fixed research draft. The links in the first column point to the complete independent proofs in this directory.

两版正文使用相同的章节、定理、公式和参考文献编号。中列给出固定研究稿中的文件名和行号。首列的链接均指向本目录内的完整证明。

| Section / 章节 | Origin / 对应推导 | What is checked / 核查要点 |
| --- | --- | --- |
| §2 [EN](tex/frame-en.tex) · [中](tex/frame-zh.tex) | Brown §§7.3, 7.5, 9.1–9.2 and `weight-seven.md` 12–22 | The coefficient test is unchanged on embedding into the Hopf algebra of the rigid category. Strictness applies to a finite image. 在完整实现中检验标架关系，跨图消项不产生遗漏。 |
| §3 [EN](tex/toric-en.tex) · [中](tex/toric-zh.tex) | `toric.md` 21–122 | The same polar divisor is removed on common refinements. Direct limits give representatives for connected matroids. 多分支的相对尺度有紧支撑因子。对三边香蕉图直接核算限制矩阵 $-I_3$。 |
| §4 [EN](tex/face-en.tex) · [中](tex/face-zh.tex) | `face.md` 5–85 | Diagram (4.3) compares the actual towers. Normal logarithms survive coefficient restriction, and ordinary pullback is used for integration. 权过滤与 Hodge 过滤的比较分开证明。共同放大时误差在角点仍一致。 |
| §5 [EN](tex/cancellation-en.tex) · [中](tex/cancellation-zh.tex) | `weight-four.md` 12–53, 98–104 | The last three columns suffice on $W_4$. Scalar averaging precedes the finite-limit argument. 只对标量权函数取平均。整个比较行给出实现态射，不由个别数值等式倒推动机等式。 |
| §6 [EN](tex/tate-en.tex) · [中](tex/tate-zh.tex) | `small.md` 3–45 | The two simple cores are $K_4$ and the four-spoke wheel. The quotient of the complex of correspondences realizes the inclusion of the ordinary tails. 整个截段及全部限制映射进入混合 Tate 复形，扩张随之保留。 |
| §7 [EN](tex/extension-en.tex) · [中](tex/extension-zh.tex) | `weight-seven.md` 12–22 | The connecting map (7.4) is injective by minimality and real Frobenius. 秩一计算只在 $\mathrm{MT}(\mathbb Q)$ 中使用。 |
| §8 [EN](tex/wheel-en.tex) · [中](tex/wheel-zh.tex) | `weight-seven.md` 24–59 | The proof uses the recursive boundary products and induction for graphs with at most five edges. It separately bounds the exceptional support. 绝对上同调引用 Bloch–Esnault–Kreimer。只在二维上界成立后用 Apéry 定理分离系数。 |
| §9 [EN](tex/conclusion-en.tex) · [中](tex/conclusion-zh.tex) | `weight-seven.md` 57–61 and consequences of the proof | The graph criterion, optimal descendant degree five and the polynomial exclusion are derived here. 次式单调性、串并联的图论刻画和奇 zeta 扩张的作用均有既有来源。 |

## Version · 版本

* Atlas problem 8, snapshot `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`, uses the repaired statement of 8 October 2026. The public mathematical reference is [Brown, Definition 9.6 and Conjecture 2](https://arxiv.org/pdf/1512.06409v3#page=54). The file at the checked upstream revision has Git blob `a6b01edc8c4007f8b44813342f75140e6f4dea80` and SHA-256 `1455f02e01c61e19c859148009e3bb84e7e4294e1fe67cb3f5c2c0bb66bf4404`. The copy with expanded links has SHA-256 `57e164670f457405898fad01292466c7d6770c06ebc2843ee50d059a8806db5c`. The mathematical statement agrees.
* Main derivation / 主推导固定在 `1e3d7446c79e71860adb8d74793af4e043fea199`。其中五份低权文件的 Git 对象如下。原研究稿均按候选证明处理，本文给出经逐节审读和改写的完整推导。
* The independent reading used for comparison, `phi4-update.md`, has SHA-256 `bdefa1e1e5ab1edd40ca8bb2a5c0a25382223658b5bc863b73d4c10261c41572`. Its questions about the filtered comparison, the variance of the face complex and the relative tetrahedron bound are addressed in §§4, 6 and 8.
* The problem register at `04c8d54a0360cb69a1a367f75580c1c4d5343076` classified the earlier work as partial. Its initial assessment covered `61b68b0d115766fa3a829090a804fdc70be2d3f4` and did not verify a proof. The later scope comparison and survey had SHA-256 digests `b28494bb97a1571afa743bba1423cbec08b0ea2efd9b634c4fc1c2cbd37e73b0` and `b5439619aada5ee652d8405ff297cb6373f709a160ade37157d9563bdda104b5`, respectively. 这些记录用来辨认问题和文献范围，不作为定理的依据。
* The earlier report at `57a549629788cb534299abb5bd03a0473756a24b` recorded particular wheel evaluations. Its `banana-reduction.md` gives the independent blowup check used in §3. 旧稿有关四辐轮和乘积族的规范提升未用作前提。
* The comparison with `f310b42bfd5fb22e1e06d8cb82f4966294e0f6b5` found no change to the five files. The separate zigzag argument is unnecessary here. The note on effective coefficients in `source.md` at `efe4ef763166cebe8b61e10a96684888904b298d` agrees with §§2 and 9. The five low-weight files were also unchanged at `977977c7a99011cc3464bd175798600b702075c9`. Later higher-weight and restricted-family calculations play no role.
* No priority claim is made. [Prior work](PRIOR.md) records the comparison with the literature. 上述对象号供有相应历史材料的读者校勘，无须取得这些历史材料才能审阅正文。

| File | Git blob |
| --- | --- |
| `toric.md` | `83536c89e8a255363cee0f7ea121e870d83f12c5` |
| `face.md` | `cb55d278981f20683036bc04ecc9483b121981fc` |
| `weight-four.md` | `3710bf31f428361fb7dff6cd1ef2fd5a63250e37` |
| `small.md` | `a7cba80b611a0ed16f416b3292245819b00f57a4` |
| `weight-seven.md` | `753d9a97526d91dfbf1291524b51ce7ca25f186e` |

## Formal status · 形式化状态

| Level / 层次 | Recorded evidence / 可用证据 |
| --- | --- |
| Mathematical argument / 数学论证 | The articles contain proofs of Theorems 1.1 and 1.2. Independent scholarly review remains appropriate. 论文给出推导，未声称已通过外部同行评审。 |
| Lean statement / Lean 题面 | The problem record at `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b` reports `Blocked` on 26 November 2026. 所缺的是完整实现范畴中的图相对上同调、两个标架与常数余作用。 |
| Lean compilation / Lean 编译 | No compiled proof of any theorem of this paper is claimed or distributed. 本文各定理均未据 Lean 编译认定。 |
| Comparator | No acceptance for the paper or the full problem is recorded. The two passing reviews concern the description of the missing definitions. 两次通过的是对形式化阻塞说明的复核。 |

The [reproduction entry](README.md) checks typography, source correspondence and the identities of the four review files. It makes no mathematical certification claim.
