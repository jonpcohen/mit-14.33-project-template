# Paper

[paper.qmd](paper.qmd) is the default Quarto example.
[paper-latex.tex](paper-latex.tex) is the LaTeX alternative. Both use
[references.bib](references.bib) and read generated results from
[`output/`](../output/) in the project root.

## Build with Quarto

Follow the [setup instructions](../README.md#getting-started), then run
`bash run_all.sh` from the project root. The script runs the analysis and
writes `paper/paper.pdf`.

## Build with LaTeX

Install a TeX distribution that provides `latexmk`, `pdflatex`, and `bibtex`.
MacTeX includes all three. On Debian or Ubuntu, install
`latexmk texlive-latex-extra texlive-fonts-recommended`. On Windows with
MiKTeX, install its `latexmk` package and [Perl](https://miktex.org/kb/fix-script-engine-not-found).

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and run
`uv sync --locked` from the project root. In [run_all.sh](../run_all.sh),
keep `cd paper` and replace the lines after it with:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -jobname=paper paper-latex.tex
```

Run `bash run_all.sh` from the project root. The script writes the same
`paper/paper.pdf`.

Keep the LaTeX example named `paper-latex.tex` if you use both routes. Quarto
uses `paper.tex` as an intermediate file when it builds `paper.qmd`.
