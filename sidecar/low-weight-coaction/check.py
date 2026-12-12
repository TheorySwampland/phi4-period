"""Check the paired sources, typeset cross-references, and four review PDFs."""

from __future__ import annotations

import argparse
import hashlib
import re
import subprocess
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent
SRC = BASE / "tex"
NAMES = ("paper-en", "paper-zh", "significance-en", "significance-zh")
DISPLAY = r"\\begin\{((?:equation|align|gather)\*?)\}(.*?)\\end\{\1\}"
INLINE = r"(?<!\\)\$([^$]*)(?<!\\)\$"
REFERENCE = r"\\(label|ref|eqref)\{([^}]+)\}"
CITATION = r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}"
ENVIRONMENT = r"\\(begin|end)\{([^}]+)\}"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(message)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def normalize(value: str) -> str:
    return re.sub(r"\s+", "", value)


def extract(text: str):
    inline = Counter(map(normalize, re.findall(INLINE, text)))
    displays = [(kind, normalize(body)) for kind, body in re.findall(DISPLAY, text, re.S)]
    references = Counter(re.findall(REFERENCE, text))
    citations = re.findall(CITATION, text)
    environments = re.findall(ENVIRONMENT, text)
    return inline, displays, references, citations, environments


def check_sources() -> None:
    units = sorted(p.name[:-7] for p in SRC.glob("*-en.tex"))
    require(set(units) == {p.name[:-7] for p in SRC.glob("*-zh.tex")}, "Unpaired TeX file")
    numbers = Counter()
    for unit in units:
        first, second = [read(SRC / f"{unit}-{lang}.tex") for lang in ("en", "zh")]
        left, right = extract(first), extract(second)
        for what, a, b in zip(("inline math", "display", "reference", "citation", "environment"), left, right):
            require(a == b, f"{unit} differs in {what}")
        for language, text in (("en", first), ("zh", second)):
            includes = re.findall(r"\\input\{([^}]+)\}", text)
            if unit == "significance":
                require("example" in includes, "Missing graph illustration")
            if unit == "cancellation":
                require("average" in includes, "Missing face illustration")
            for name in includes:
                require((SRC / (name + ".tex")).is_file(), f"Unresolved input in {unit}-{language}")
        numbers["inline"] += sum(left[0].values())
        numbers["display"] += len(left[1])
    bib = re.findall(r"\\bibitem\{([^}]+)\}", read(SRC / "reference.tex"))
    require(len(bib) == len(set(bib)), "Duplicate bibliography key")
    for lang in ("en", "zh"):
        main = read(SRC / f"paper-{lang}.tex")
        ordered = re.findall(r"\\input\{([^}]+)\}", main)
        require(ordered[0] == "style" and ordered[-1] == "reference", "Missing shared material")
        parts = [name.removesuffix(f"-{lang}") for name in ordered[1:-1]]
        require(parts == ["intro", "frame", "toric", "face", "cancellation", "tate", "extension",
                          "wheel", "conclusion"], f"Unexpected reading order in {lang}")
        article = "\n".join(read(SRC / f"{name}.tex") for name in ordered[1:-1] + ["average"])
        cite_keys = {key for group in re.findall(CITATION, article) for key in group.split(",")}
        require(cite_keys == set(bib), f"Citation inventory differs in {lang}: {cite_keys ^ set(bib)}")
        refs = re.findall(REFERENCE, article)
        labels = [key for kind, key in refs if kind == "label"]
        require(len(labels) == len(set(labels)), f"Duplicate label in {lang}")
        require(not {key for _, key in refs} - set(labels), f"Unresolved label in {lang}")
    print(f"{len(units)} paired TeX units, {numbers['inline']} inline and {numbers['display']} displayed "
          f"math occurrences per language, {len(bib)} cited sources")


def check_build(directory: Path) -> None:
    data = []
    source = directory.parent
    if source != SRC:
        for part in SRC.glob("*.tex"):
            expected = read(part)
            if part.name == "style.tex":
                expected = "\\def\\PortableTheorem{}\n" + expected
            require(read(source / part.name) == expected, f"Stale portable source for {part.name}")
    for name in NAMES:
        log = read(directory / f"{name}.log")
        problems = re.findall(r"^.*(?:Overfull |Underfull |^!|Missing character|Warning:|undefined references"
                              r"|multiply defined|Error:).*$", log, flags=re.M | re.I)
        require(not problems, f"{name} log: {problems[:3]}")
        require("Output written on" in log, f"Incomplete log for {name}")
        if source != SRC:
            files = read(directory / f"{name}.fls")
            require("amsthm.sty" in log and "yurie-thm.sty" not in files, "Local package in portable build")
        aux = read(directory / f"{name}.aux")
        if name.startswith("paper-"):
            labels = re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux, flags=re.M)
            cites = re.findall(r"^\\bibcite\{([^}]+)\}\{([^}]+)\}", aux, flags=re.M)
            require(labels and cites, f"No references in {name}.aux")
            data.append((labels, cites))
    require(data[0] == data[1], "Translated articles have different label or bibliography numbers")
    print(f"Four final logs clean, {len(data[0][0])} cross-reference numbers agree")


def poppler(tool: str, *args: object) -> str:
    return subprocess.check_output([tool, *map(str, args)]).decode("utf-8")


def check_pdfs(root: Path, delivered: bool) -> None:
    if delivered:
        expected = {filename: digest for digest, filename in
                    (line.split() for line in read(root / "SHA256SUMS").splitlines())}
        require(set(expected) == {name + ".pdf" for name in NAMES}, "Unexpected checksum inventory")
    urls = {}
    for name in NAMES:
        path = root / f"{name}.pdf"
        if delivered:
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            require(digest == expected[path.name], f"Checksum mismatch for {name}")
        info = dict(line.split(":", 1) for line in poppler("pdfinfo", path).splitlines() if ":" in line)
        title = re.search(r"\\newcommand\{\\TitleText\}\{([^}]+)\}", read(SRC / (name + ".tex")))
        require(title is not None and info.get("Title", "").strip() == title[1], f"Wrong title in {name}")
        require(not info.get("Author", "").strip(), f"Unexpected PDF author in {name}")
        require(info.get("Metadata Stream", "").strip() == "no", f"Extra metadata stream in {name}")
        require(info.get("Creator", "").strip() == "XeLaTeX", f"Unexpected PDF creator in {name}")
        require("A4" in info.get("Page size", ""), f"Unexpected page size in {name}")
        pages = int(info["Pages"])
        if name.startswith("significance-"):
            require(pages == 2, f"Page count of {name} has changed")
        fonts = poppler("pdffonts", path).splitlines()[2:]
        require(fonts and all(line.split()[-5] == "yes" for line in fonts), f"Unembedded font in {name}")
        text = poppler("pdftotext", "-layout", path, "-")
        require("??" not in text and "\ufffd" not in text, f"Unresolved or missing text in {name}")
        require("动机图周期" in text if name.endswith("-zh") else "motivic graph periods" in text,
                f"Unexpected extracted language in {name}")
        if name.startswith("paper-"):
            require(("参考文献" if name.endswith("-zh") else "References") in text, "Bibliography missing")
        links = poppler("pdfinfo", "-url", path)
        urls[name] = {s.split()[-1] for s in links.splitlines()[1:] if s.strip()}
        require(urls[name] and all(u.startswith("https://") for u in urls[name]), f"Non-web link in {name}")
        print(f"{name}  {pages} pages, {len(fonts)} embedded fonts, {len(urls[name])} distinct web links")
    for pair in ("paper", "significance"):
        require(urls[pair + "-en"] == urls[pair + "-zh"], f"URL difference in {pair}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", choices=("local", "portable"),
                        help="check a fresh build instead of the supplied PDFs and their hashes")
    args = parser.parse_args()
    check_sources()
    if args.build:
        directory = BASE / ".build" / args.build
        check_build((SRC if args.build == "local" else directory / "tex") / ".aux")
    else:
        directory = BASE / "output"
    check_pdfs(directory / "pdf", not args.build)


if __name__ == "__main__":
    main()
