"""Compare the editions, PDF metadata and certificates. No network access is used."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
from collections import Counter

ROOT = Path(__file__).resolve().parent
TEX = ROOT / "tex"
LANG = ("en", "zh")
DOCS = ("paper", "significance")
DISPLAY = re.compile(
    r"\\\[(.*?)\\\]|\\begin\{(equation\*?|align\*?|gather\*?|multline\*?)\}"
    r"(.*?)\\end\{\2\}", re.S
)
LOG_WARNING = re.compile(
    r"Overfull |Underfull |^!|Missing character|Warning:|undefined references|"
    r"multiply defined|Error:|Emergency stop|Fatal error", re.I | re.M
)
UNWANTED = re.compile(
    r"file:/{2}|/(?:Users|home|private/tmp|tmp)/[^ \n]+|[A-Za-z]:\\Users\\|"
    r"\b(?:TODO|FIXME)\b|[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}"
)


def check(condition, reason):
    if not condition:
        raise SystemExit(str(reason))


def read(path):
    return path.read_text(encoding="utf-8")


def run(*args):
    return subprocess.check_output(args).decode("utf-8")


def compare_sources():
    pairs = sorted(x.name[:-7] for x in TEX.glob("*-en.tex"))
    check(pairs == sorted(x.name[:-7] for x in TEX.glob("*-zh.tex")), "Unpaired file")
    inline = displays = refs = cites = 0
    for name in pairs:
        a, b = [read(TEX / f"{name}-{language}.tex") for language in LANG]
        for pattern in (r"\\(begin|end)\{([^}]+)\}", r"\\label\{([^}]+)\}",
                        r"\\(?:eqref|ref)\{([^}]+)\}", r"\\cite(?:\[[^]]*\])?\{([^}]+)\}",
                        r"\\bibitem\{([^}]+)\}", r"\\arxiv\{([^}]+)\}"):
            check(re.findall(pattern, a) == re.findall(pattern, b), (name, pattern))
        display_a = DISPLAY.findall(a)
        check(display_a == DISPLAY.findall(b), f"{name} display difference")
        displays += len(display_a)
        check(a.count("\n") == b.count("\n"), f"{name} alignment")
        for i, (x, y) in enumerate(zip(a.splitlines(), b.splitlines()), 1):
            mx, my = (Counter(re.findall(r"\$([^$]*)\$", line)) for line in (x, y))
            check(mx == my, (name, i, mx - my, my - mx))
            inline += sum(mx.values())
        refs += len(re.findall(r"\\(?:eqref|ref)\{", a))
        cites += len(re.findall(r"\\cite(?:\[|\{)", a))
    for path in TEX.glob("*.tex"):
        check(not UNWANTED.search(read(path)), f"Check {path.name} for identifying material")
    print(f"{len(pairs)} paired files, {inline} inline expressions, {displays} displays, "
          f"{refs} cross-references and {cites} citation calls per edition")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_manifest():
    manifest = ROOT / "SHA256SUMS"
    rows = read(manifest).splitlines()
    seen = set()
    for row in rows:
        key, filename = row.split("  ", 1)
        path = ROOT / filename
        check(not Path(filename).is_absolute() and ".." not in Path(filename).parts, "Invalid path")
        check(path.is_file() and digest(path) == key, f"Digest mismatch in {filename}")
        check(filename not in seen, f"Repeated entry for {filename}")
        seen.add(filename)
    expected = {str(p.relative_to(ROOT)) for pattern in
                ("*.md", "*.py", "*.sh", "tex/*.tex", "certificate/*.py",
                 "certificate/*.json", "certificate/*.sh", "output/pdf/*.pdf")
                for p in ROOT.glob(pattern)}
    check(seen == expected, f"Manifest file list differs by {sorted(seen ^ expected)}")
    print(f"{len(rows)} SHA-256 records agree")


def check_record():
    data = {name: json.loads(read(ROOT / "certificate" / f"{name}.json"))
            for name in ("modular", "quartic", "sector")}
    m, q, s = (data[n] for n in ("modular", "quartic", "sector"))
    check(s["tree_count"] == 3785 and s["degree_three_vertices"] == [1, 2, 6, 8],
          "Graph data")
    check(s["terms_A_p_q_r_k"] == [285, 430, 180, 174, 644] and
          m["forest_terms"] == [644, 430, 180, 174], "Forest data")
    check([r["term_counts"][-1] for r in m["reduction"]] == [2162, 498, 102, 85, 52, 29],
          "Determinant support")
    check(m["last_sign"] == 1 and m["eleventh_sign"] == -1 and
          s["jacobian_sign_with_inversion"] == 1, "Orientation data")
    check(q["hessian_ranks"] == [[2], [2], [2, 3], [2, 3], [3], [2, 3]] and
          q["lines"][7] == ["c", "b - d"] and q["determinant"] == -7, "Surface data")
    check(s["prime_two_counts"] == [63, 73, 183] and s["star_tree_count"] == 639, "Prime test")
    matrix = q["matrix"]
    check(len(matrix) == 20 and matrix == list(map(list, zip(*matrix))), "Intersection form")
    print("Stored graph, determinant and surface data agree with the article")


def check_pdf(path, key):
    info = run("pdfinfo", path)
    fields = {k.strip(): v.strip() for line in info.splitlines() if ":" in line
              for k, v in [line.split(":", 1)]}
    check(fields.get("Title") and fields.get("Subject") and not fields.get("Author"),
          f"{key} metadata")
    check(fields["Creator"] == "XeLaTeX" and fields["Encrypted"] == "no", key)
    check(fields["Custom Metadata"] == fields["Metadata Stream"] == "no", key)
    text = run("pdftotext", "-layout", path, "-")
    urls = set(re.findall(r"Annotation\s+(\S+)", run("pdfinfo", "-url", path)))
    check(not UNWANTED.search(info + text + "\n".join(urls)), f"{key} local or personal data")
    check(all(u.startswith(("https://arxiv.org/abs/", "https://doi.org/",
                            "https://www.numdam.org/item/")) for u in urls), (key, urls))
    check("??" not in text and "\ufffd" not in text, f"{key} text issue")
    check(("参考文献" if key.endswith("zh") else "References") in text, f"{key} bibliography")
    check(not re.search(r"[\u4e00-\u9fff]", text) if key.endswith("en")
          else len(re.findall(r"[\u4e00-\u9fff]", text)) > 400, f"{key} language")
    fonts = run("pdffonts", path).splitlines()[2:]
    check(fonts and all(row.split()[-5:-3] == ["yes", "yes"] for row in fonts),
          f"{key} font embedding or subsetting")
    print(f"{key} has {fields['Pages']} pages, {len(fonts)} embedded subsets, "
          f"{len(urls)} distinct external links, no author field")
    return urls


def check_build(aux, key):
    log = read(aux / f"{key}.log")
    check(not LOG_WARNING.search(log) and "Output written on" in log, f"Inspect {key}.log")
    data = read(aux / f"{key}.aux")
    labels = dict(re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]*)\}", data, re.M))
    bibliography = dict(re.findall(r"^\\bibcite\{([^}]+)\}\{([^}]+)\}", data, re.M))
    cited = {k for group in re.findall(r"\\citation\{([^}]+)\}", data) for k in group.split(",")}
    check(set(bibliography) == cited, f"{key} bibliography mismatch")
    if key.startswith("paper"):
        for name, value in (("physical", "1.1"), ("finite", "1.2"), ("necessary", "8.1"),
                            ("filter", "9.3")):
            check(labels["thm:" + name] == value, f"Check theorem number {name}")
    return labels, bibliography


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", choices=["local", "portable"],
                        help="check this build and its logs in place of the supplied files")
    build = parser.parse_args().build
    compare_sources()
    check_record()
    if build:
        target = ROOT / ".build" / build
        aux = (TEX if build == "local" else target / "tex") / ".aux"
    else:
        check_manifest()
        target = ROOT / "output"
    for doc in DOCS:
        links, labels = [], []
        for language in LANG:
            key = f"{doc}-{language}"
            links.append(check_pdf(target / "pdf" / f"{key}.pdf", key))
            if build:
                labels.append(check_build(aux, key))
        check(links[0] == links[1] and len(links[0]) == (15 if doc == "paper" else 4),
              f"{doc} links disagree")
        if build:
            check(labels[0] == labels[1], f"{doc} numbering mismatch")
            print(f"{doc} has {len(labels[0][0])} matching labels and "
                  f"{len(labels[0][1])} cited entries. Final transcripts are clean.")


if __name__ == "__main__":
    main()
