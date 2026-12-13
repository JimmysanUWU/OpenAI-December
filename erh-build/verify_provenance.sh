#!/usr/bin/env bash
# Checks that every .lean file in this folder is byte-identical to openai/math at the reviewed commit.
set -euo pipefail
COMMIT=0a7d702ba75db81ba09de7600adeefcd637588c1
HERE="$(cd "$(dirname "$0")" && pwd)"
TMP="$(mktemp -d)"
git clone -q --filter=blob:none --no-checkout https://github.com/openai/math.git "$TMP/oai"
cd "$TMP/oai"
git sparse-checkout init --no-cone
{ sed 's#\.#/#g; s#^#/lean/#; s#$#.lean#' "$HERE/FILES.txt"; echo /lean/ComparatorChallenges/ExtendedRiemannHypothesis.lean; } > .git/info/sparse-checkout
git checkout -q "$COMMIT"
fail=0
while read -r m; do
  f="$(echo "$m" | tr . /).lean"
  cmp -s "$HERE/$f" "lean/$f" || { echo "DIFFERS: $f"; fail=1; }
done < "$HERE/FILES.txt"
cmp -s "$HERE/ComparatorChallenges/ExtendedRiemannHypothesis.lean" lean/ComparatorChallenges/ExtendedRiemannHypothesis.lean || { echo "DIFFERS: challenge file"; fail=1; }
n_here=$(find "$HERE/OAI" -name '*.lean' | wc -l)
echo "files listed: $(wc -l < "$HERE/FILES.txt"), files present: $n_here"
[ "$fail" = 0 ] && echo "PROVENANCE OK: all files match openai/math@$COMMIT" || { echo "PROVENANCE FAILED"; exit 1; }
