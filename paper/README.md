# Paper

Store paper source files and rendered drafts here.

The default example is `paper.qmd` (Quarto). `paper-latex.tex` is the optional
LaTeX version, and `references.bib` is their shared bibliography. Both read
generated results directly from `../output/`. Keep your existing results there.

Run `bash run_all.sh` from the project root to regenerate the analysis and
produce `paper/paper.pdf`. See the root README for installation and for
using the LaTeX alternative. The script compiles with `paper/` as its working
directory, so the relative paths work for both formats.

Do not name your LaTeX source `paper.tex` alongside `paper.qmd`: Quarto uses
that filename for an intermediate file. Use `paper-latex.tex` instead.
