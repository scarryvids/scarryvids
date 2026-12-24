#!/bin/bash
# Usage (inside the repo): bash studio/kozzetesz.sh /path/Video_neve.mp4 [branch, default videok; hosszu for long videos]
# Puts ONLY the newest video on the 'videok' branch (keeps the repo small) and prints its public URL.
set -e
b=${2:-videok}; [[ "$b" =~ ^(videok|hosszu)$ ]] || { echo "Branch must be videok or hosszu"; exit 1; }
f=$(realpath "$1"); n=$(basename "$f"); t=$(mktemp -d); u=$(git remote get-url origin)
[[ "$n" =~ ^[A-Za-z0-9_.-]+$ ]] || { echo "Use only ASCII letters, digits and _ in the file name"; exit 1; }
cd "$t"; git init -q -b $b; git config user.name Claude; git config user.email noreply@anthropic.com
cp "$f" "$n"; git add "$n"; git commit -qm "$n"; git push -q -f "$u" "$b"
echo "https://raw.githubusercontent.com/scarryvids/scarryvids/$b/$n"
