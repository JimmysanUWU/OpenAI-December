#!/bin/sh
# Round 33: which Lean stacks carry which paper's vocabulary.
# Note: grep "Quaternion" only; the symbol ℍ is also Mathlib's upper half plane (modular forms), so it is not counted.
# Usage: tools/lean_route_audit.sh /path/to/openai-math/lean
L=${1:?lean dir}/OAI/NumberTheory
echo "files: EllipticRank $(find $L/EllipticRank -name '*.lean'|wc -l)  RankCircuits $(find $L/RankCircuits -name '*.lean'|wc -l)  BSD $(find $L/BSD -name '*.lean'|wc -l)  BSD/RADCOM $(find $L/BSD/RADCOM -name '*.lean'|wc -l)"
echo "imports of OAI.NumberTheory.BSD from EllipticRank/RankCircuits: $(grep -rl 'import OAI.NumberTheory.BSD' $L/EllipticRank $L/RankCircuits | wc -l)"
printf "%-22s %8s %8s %8s %8s\n" term EllRank RankCirc RADCOM BSDrest
for k in 'Quaternion' 'Haar\|haar' 'Bose' 'Witt' 'Momentum\|momentum' 'Frobenius' 'unitary'; do
  printf "%-22s %8s %8s %8s %8s\n" "$k" $(grep -rl "$k" $L/EllipticRank|wc -l) $(grep -rl "$k" $L/RankCircuits|wc -l) $(grep -rl "$k" $L/BSD/RADCOM|wc -l) $(grep -rl "$k" $L/BSD --exclude-dir=RADCOM|wc -l)
done
echo "dependency chain:"; grep -n "upper_of_arithmetic\|public theorem upper" $L/EllipticRank.lean
grep -n "EllipticRH\|def Arithmetic" -A2 $L/RankCircuits/Arithmetic.lean | head -12
grep -n "EllipticRank.upper" $L/BSD/RADCOM.lean
