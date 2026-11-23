#!/usr/bin/env bash
# Run with: bash run_all.sh
set -e  # Stop if a command fails.
cd "$(dirname "$0")"  # Run from the folder containing this script.

# 1. Run the analysis. Replace this line with your own analysis commands.
uv run --locked python code/analyze.py

# 2. Build paper/paper.pdf.
cd paper
if [ -e paper.tex ]; then
  echo "Move or rename paper/paper.tex before running Quarto, which uses that filename during the build." >&2
  exit 1
fi
quarto render paper.qmd
