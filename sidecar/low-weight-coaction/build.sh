#!/bin/sh
# Build each entry separately. Remaining arguments, if any, prefix each latexmk.
set -eu
cd "$(dirname "$0")"
mode=portable
case "${1-}" in
    --local) mode=local; shift ;;
    --portable) shift ;;
    -h|--help)
        printf '%s\n' 'Usage: sh build.sh [--portable|--local] [command and arguments to prefix each latexmk]'
        exit 0 ;;
esac
export TZ=UTC SOURCE_DATE_EPOCH=1797033600 FORCE_SOURCE_DATE=1
target=".build/$mode"
mkdir -p "$target/pdf"
if [ "$mode" = portable ]; then
    src="$target/tex"
    mkdir -p "$src"
    cp tex/*.tex "$src/"
    { printf '%s\n' '\def\PortableTheorem{}'; cat tex/style.tex; } > "$src/style.tex"
else
    src=tex
fi

for name in paper-en paper-zh significance-en significance-zh; do
    printf 'Building %s (%s)\n' "$name" "$mode"
    log="$target/$name.out"
    if [ "$mode" = portable ]; then
        "$@" latexmk -norc -xelatex -cd -outdir=.aux -halt-on-error -file-line-error \
            -interaction=nonstopmode "$src/$name.tex" > "$log" 2>&1 ||
            { tail -n 60 "$log" >&2; exit 1; }
    else
        "$@" latexmk -halt-on-error -file-line-error -interaction=nonstopmode \
            "$src/$name.tex" > "$log" 2>&1 ||
            { tail -n 60 "$log" >&2; exit 1; }
    fi
    transcript="$src/.aux/$name.log"
    if grep -Ein 'Overfull |Underfull |^!|Missing character|Warning:|undefined references|multiply defined|Error:' "$transcript"; then
        printf 'Inspect %s\n' "$transcript" >&2
        exit 1
    fi
    grep 'Output written on' "$transcript"
    cp "$src/.aux/$name.pdf" "$target/pdf/$name.pdf"
done
printf 'Built four files in %s/pdf\n' "$target"
