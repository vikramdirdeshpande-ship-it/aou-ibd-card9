#!/usr/bin/env bash
# Run this from inside the aou-ibd-card9/ directory to publish the repo.
# It refuses to proceed if any data file is staged.
set -e

echo ">> Setting your GitHub username..."
read -p "GitHub username: " GH_USER

# swap placeholder in README + CITATION
sed -i.bak "s/USERNAME/${GH_USER}/g" README.md CITATION.cff 2>/dev/null || \
  sed -i "s/USERNAME/${GH_USER}/g" README.md CITATION.cff
rm -f README.md.bak CITATION.cff.bak

git init -q
git add .

# ---- SAFETY GATE: block any data file from being committed ----
if git diff --cached --name-only | grep -E '\.(csv|tsv|parquet|bgz)$|\.(mt|ht|vds)/|cohort|firth_|carriers|tested_genes' ; then
  echo ""
  echo "!! ABORTED: a data-like file is staged (above). Remove it before pushing."
  echo "   All of Us data must never leave the Workbench. Fix .gitignore / unstage and retry."
  exit 1
fi
echo ">> Safety check passed: no data files staged."

git commit -q -m "Analysis code for CARD9 loss-of-function in IBD (All of Us Research Letter)"
git branch -M main

if command -v gh >/dev/null 2>&1; then
  gh repo create aou-ibd-card9 --public --source=. --push
else
  echo ">> gh CLI not found. Create the repo manually at github.com/new (name: aou-ibd-card9),"
  echo "   then run:"
  echo "   git remote add origin https://github.com/${GH_USER}/aou-ibd-card9.git"
  echo "   git push -u origin main"
fi
