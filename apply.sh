#!/usr/bin/env bash
# Run from inside your cloned repository: bash /path/to/apply.sh
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)/new-files"
test -d .git && test -d Configs && test -d Images || { echo "Run this in the root of the old repository"; exit 1; }
mkdir -p configs/cisco-ios assets/diagrams assets/screenshots
for f in Configs/*.md; do git mv "$f" configs/cisco-ios/; done
git mv Images/network_diagram.jpg assets/diagrams/
git mv Images/Rack-Setup-Front.jpg Images/Cabling-Rear.jpg assets/screenshots/
cp -R "$SRC"/. .
R1=configs/cisco-ios/Core-Router-R1.md
sed -E 's/^([[:space:]]*(password|enable secret) )[^[:space:]]+/\1<REDACTED>/' "$R1" > "$R1.tmp" && mv "$R1.tmp" "$R1"
git add -A
echo "Done. Review with: git diff --cached"
