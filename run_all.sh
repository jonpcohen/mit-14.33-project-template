#!/usr/bin/env bash
# Rebuild the analysis and paper. Run with: bash run_all.sh
set -euo pipefail
cd "$(dirname "$0")"

# Replace this function body with the command(s) you already use for your
# analysis. The uv check and command below are for the Python example.
run_analysis() {
  command -v uv >/dev/null 2>&1 \
    || { echo "ERROR: install uv, then run uv sync --locked (see README.md)." >&2; exit 1; }
  uv run --locked python code/analyze.py
}
PIPELINE="quarto"  # "quarto" for paper.qmd, "latex" for paper-latex.tex

# Check the paper tools before running the analysis.
case "$PIPELINE" in
  quarto)
    command -v quarto >/dev/null 2>&1 \
      || { echo "ERROR: install Quarto (see README.md)." >&2; exit 1; }
    [ ! -f paper/paper.tex ] \
      || { echo "ERROR: rename paper/paper.tex before using Quarto; it uses that filename during compilation." >&2; exit 1; }
    [ -f paper/paper.qmd ] \
      || { echo "ERROR: paper/paper.qmd is missing." >&2; exit 1; }
    ;;
  latex)
    for tool in latexmk pdflatex bibtex; do
      command -v "$tool" >/dev/null 2>&1 \
        || { echo "ERROR: install $tool with your TeX distribution (see README.md)." >&2; exit 1; }
    done
    [ -f paper/paper-latex.tex ] \
      || { echo "ERROR: paper/paper-latex.tex is missing." >&2; exit 1; }
    ;;
  *)
    echo "ERROR: PIPELINE must be quarto or latex." >&2
    exit 1
    ;;
esac

echo "==> [1/2] Running the analysis"
run_analysis

echo "==> [2/2] Compiling the paper ($PIPELINE)"
cd paper
case "$PIPELINE" in
  quarto) quarto render paper.qmd ;;
  latex) latexmk -pdf -interaction=nonstopmode -halt-on-error -jobname=paper paper-latex.tex ;;
esac
echo "==> Done. Wrote paper/paper.pdf"
