# Research project title

Replace this text with a one-sentence description of the research question.

## Reproducing the project

The included example generates a synthetic retail panel with a fixed random
seed and builds a short paper. It needs no downloaded data. Results go in the
existing `output/` directory, and paper sources and the PDF stay in `paper/`.

To try the example, use a separate copy of this repository. Run these steps
from that copy, leaving your existing research project in its own folder.

1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and
   [Quarto](https://quarto.org/docs/get-started/).
2. Install a TeX distribution for PDF output. If you do not already have one,
   run `quarto install tinytex`.
3. From the project root, run `uv sync --locked`, then `bash run_all.sh`.
   The finished paper is `paper/paper.pdf`.

Open the PDF and find the mean posted price ($5.98). In `code/analyze.py`,
change the formatting for `mean-price` from `.2f` to `.1f`. Predict what
will appear in the PDF, then run `bash run_all.sh` again. Check your answer
against both `output/mean-price.txt` and the rebuilt PDF. Restore `.2f`
when you finish.

Python 3.11 or newer and Matplotlib are declared in `pyproject.toml`; `uv.lock`
records the resolved package versions. Quarto and TeX are separate software
installations, not Python packages. The script runs the analysis and then
builds the paper. It stops if a command fails. Do not use an
older PDF as evidence that a failed run completed.

**LaTeX alternative:** install a TeX
distribution containing `pdflatex`, `bibtex`, and **`latexmk`** (required; there
is no fallback). MacTeX includes these tools; on Debian/Ubuntu install
`latexmk texlive-latex-extra texlive-fonts-recommended`. On Windows, use
MiKTeX's package manager to install `latexmk`, and install
[Perl separately](https://miktex.org/kb/fix-script-engine-not-found).
Check `latexmk --version`, `pdflatex --version`, and `bibtex --version`.
In `run_all.sh`, keep `cd paper` and replace everything after it with:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -jobname=paper paper-latex.tex
```

This builds the same `paper/paper.pdf`.

### Add the workflow to an existing project

Keep working in the repository you already use. Open the linked files on
GitHub and use **Raw** to copy the source you need.

1. Copy [paper.qmd](paper/paper.qmd) into your project's `paper/` directory if
   you need a starter. Set the title, author, and abstract. Replace the example
   body above the References heading with your Google Docs draft. Replace or
   remove the sample appendix. Use your own
   `paper/references.bib` or remove the `bibliography:` line until it is ready.
2. Have your analysis write one result to `output/` and link it in the
   paper. For example, `\stat{mean-age}` reads `output/mean-age.txt`.
   Build and check that the number appears before linking more results.
3. If you already have a master script, add the paper build after the
   analysis (from the project root, `(cd paper && quarto render paper.qmd)`).
   Otherwise, copy [run_all.sh](run_all.sh) and replace the example analysis
   line under step 1 with your existing commands in order.
   Use the environment your project already uses. The example's
   `pyproject.toml`, `uv.lock`, and `code/analyze.py` belong to the synthetic
   example.

Each run should overwrite every result the paper reads. Then complete the
following reproduction documentation for your project.

Document the software requirements, working software/package versions, and the
single command needed to reproduce the analysis from the documented inputs. A
master script can call separate cleaning, analysis, and output scripts. Until the
project has a one-command workflow, list the scripts in the exact order they
should be run and explain any manual steps.

Explain how to set up the software environment and run the analysis within it.
For Python projects using external packages, use a project-specific virtual
environment or equivalent managed environment. Keep the environment directory
out of Git and record the dependencies needed to recreate it.

For data obtained outside the code, document the provider/dataset, source link,
release/version or vintage where available, retrieval date, and instructions for
obtaining the same files, including download selections or filters, expected
filenames, and where to place them. Explain any access restrictions. A linked
data README, such as `data/raw/README.md`, can hold these details. For sources
that revise their data, identify the release or saved extract used as precisely
as possible.

If your package manager generates a lockfile, keep it in Git and document how to
install from it. A lockfile records the exact package versions selected by the
tool. For a simple Python project using pip, a pinned `requirements.txt` plus the
Python version and installation command is a reasonable starting point.

Identify the final outputs, where they are saved, and which scripts produce them.
Clear filenames or a short description can suffice. Note any special operating
system/software requirements or substantial runtime, storage, or download needs.

## Meeting preparation and project decisions

On your project's GitHub page, select **Issues → New issue** and choose
**Meeting preparation** to prepare for a 1-on-1 meeting, or **Project decision or question**
to document a consequential question or decision. The templates contain the
prompts to complete.

## Weekly research code review

The [audit setup guide](tools/research-audit/README.md) explains how to enable
optional weekly code reviews through December 4, 2026, on your computer using an existing Codex, Claude Code, or
Gemini CLI login. Reviews examine the pushed default branch and post a brief
GitHub issue; they do not run the analysis. The latest local report is saved
at `.audit/latest.md`, which is ignored by Git.

## Repository structure

| Directory | Purpose |
|---|---|
| `code/` | Scripts used to acquire, clean, analyze, and visualize data |
| `data/raw/` | Original source data; ignored by Git unless explicitly allowed |
| `data/derived/` | Data created by the project's code; ignored by Git unless explicitly allowed |
| `output/` | Generated figures, tables, and other results |
| `paper/` | Paper source files and rendered drafts |
| `tools/research-audit/` | Weekly code review tool, setup instructions, and review rubric |

## Working practices

- Keep the `main` branch in a usable state.
- Use GitHub issues to record consequential tasks, questions, and decisions.
- Use short-lived branches to test important alternatives, then record the conclusion in the related issue.
- Commit small, coherent changes with descriptive messages.
- Never commit passwords, API keys, restricted data, or personally identifiable information.
- Preserve original input data and make cleaning steps reproducible in code.
  Save derived data separately and make their creation reproducible from a fresh session.
- Generate final tables and figures from code and save them to files. Keep key
  reported numbers traceable to the generated results.
- Update this README whenever the reproduction steps or directory structure change.
