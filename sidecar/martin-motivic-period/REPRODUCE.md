# Reproduction

## Integrity

Run the checksum check from the directory containing this file. The manifest covers the three PDFs, their three TeX sources and four review documents. It omits itself.

```sh
shasum -a 256 -c MANIFEST.sha256
```

## Standalone build

Each PDF needs only its own TeX file and a TeX installation. Both papers have inline bibliographies. The one-page significance statement is in Chinese only. A full TeX Live 2025 installation includes the required packages and fonts. The tested toolchain used XeTeX 0.999997, latexmk 4.87 and xdvipdfmx 20250410. The common font family is Libertinus. The Chinese edition uses xeCJK with Fandol Song and Kai. If the font files are absent from a newer installation, the [Fandol distribution](https://ctan.org/pkg/fandol) is archived on CTAN.

These shell commands build the two papers and the significance statement in sequence, leaving the supplied PDFs untouched. They use the original file names, relative output names, UTC and a fixed build timestamp.

```sh
set -eu
export TZ=UTC SOURCE_DATE_EPOCH=1797033600 FORCE_SOURCE_DATE=1
for document in en/martin-motivic-period-en zh/martin-motivic-period-zh zh/significance-zh
do
    (
        stem=$(basename "$document")
        cd "$(dirname "$document")"
        mkdir -p build
        latexmk -norc -xelatex -no-shell-escape -interaction=nonstopmode \
            -file-line-error -halt-on-error -outdir=build \
            "$stem.tex"
    )
done
```

Each paper defines its default theorem environments with amsthm. No personal class, local macro package, external data, bibliography database, network request or numerical computation is needed.

## Verification

Each of the three sources was built separately in a clean directory with an empty personal TeX tree. For the two papers the resulting XDV files were byte-identical to those from the working build. A second conversion of the three XDV files with the same relative names reproduced the supplied PDF bytes. Changing the output path changed the font subset identifiers during testing. A different TeX installation may also change pagination or binary output.

| Check | English | Chinese |
| --- | --- | --- |
| PDF pages, A4 | 17 | 16 |
| Main theorem | 1.1 on page 1 | 1.1 on page 1 |
| Linear theorem | 2.4 on page 4 | 2.4 on page 4 |
| Torus lemma | 3.1 on page 7 | 3.1 on page 6 |
| Endpoint lemma | 5.1 on page 11 | 5.1 on page 11 |
| Bibliography | 12 entries on page 17 | 12 entries on page 16 |

The final logs had no TeX errors, unresolved citations or references, missing characters, or overfull or underfull boxes. The Chinese builds include a fontspec information message about the CJK script tag in Fandol Song. The font was embedded and Chinese text was checked by extraction and selected visual inspection. PDF metadata has no author field. Each paper contains the same 14 external links to scholarly sources. The significance statement links to three distinct source locations.

The source comparison checked all 56 labels and the order of cross-references and citations. The 41 numbered and 20 unnumbered displays agree after allowing for translated text and punctuation. Mathematical checks included the graph-size factor in (2.8), the index shift in (3.7), the sign in (4.5), and the two frame comparisons in (5.9) and (5.14). This is a typesetting and consistency check, separate from mathematical review.

With Poppler installed, the following commands compare the extracted text of each supplied PDF with its rebuild.

```sh
for document in en/martin-motivic-period-en zh/martin-motivic-period-zh zh/significance-zh
do
    (
        stem=$(basename "$document")
        cd "$(dirname "$document")"
        pdfinfo "build/$stem.pdf"
        pdffonts "build/$stem.pdf"
        pdftotext -layout "$stem.pdf" "build/supplied.txt"
        pdftotext -layout "build/$stem.pdf" "build/rebuilt.txt"
        cmp "build/supplied.txt" "build/rebuilt.txt"
    )
done
```
