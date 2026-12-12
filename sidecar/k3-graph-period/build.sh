#!/bin/sh
# Use one latexmk process for each entry, with an optional command prefix.
set -eu
cd "$(dirname "$0")"
mode=portable
case "${1-}" in
    --local) mode=local; shift ;;
    --portable) shift ;;
    -h|--help)
        printf '%s\n' 'Usage: sh build.sh [--portable|--local] [prefix and its arguments]'
        exit 0 ;;
esac
export TZ=UTC SOURCE_DATE_EPOCH=1797033600 FORCE_SOURCE_DATE=1
target=".build/$mode"
mkdir -p "$target/pdf"
if [ "$mode" = portable ]; then
    src="$target/tex"
    mkdir -p "$src" "$target/texmf"
    export TEXMFHOME="$PWD/$target/texmf"
    cp tex/*.tex "$src/"
    { printf '%s\n' '\def\PortableTheorem{}'; cat tex/style.tex; } > "$src/style.tex"
else
    src=tex
fi

typeset_entry() {
    name=$1
    shift
    report="$target/$name.out"
    if [ "$mode" = portable ]; then
        "$@" latexmk -norc -cd -xelatex -outdir=.aux -file-line-error \
            -interaction=nonstopmode -halt-on-error "$src/$name.tex" > "$report" 2>&1 ||
            { tail -n 50 "$report" >&2; return 1; }
    else
        "$@" latexmk -file-line-error -interaction=nonstopmode -halt-on-error \
            "$src/$name.tex" > "$report" 2>&1 ||
            { tail -n 50 "$report" >&2; return 1; }
    fi
    log="$src/.aux/$name.log"
    test -s "$log"
    if grep -Ein 'Overfull |Underfull |^!|Missing character|Warning:|undefined references|multiply defined|Error:' "$log"; then
        printf 'Check the final transcript in %s\n' "$log" >&2
        return 1
    fi
    grep 'Output written on' "$log"
    cp "$src/.aux/$name.pdf" "$target/pdf/$name.pdf"
}

for entry in paper-en paper-zh significance-en significance-zh; do
    typeset_entry "$entry" "$@"
done
printf 'PDF directory is %s/pdf\n' "$target"
