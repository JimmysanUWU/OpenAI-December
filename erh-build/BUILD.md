# Building and checking OpenAI's Lean proof of RH, GRH and ERH

This folder is a minimal Lean project containing exactly the files OpenAI's ERH proof needs:
1,081 files from `openai/math` at commit `0a7d702` (listed in `FILES.txt`) plus the challenge file
`ComparatorChallenges/ExtendedRiemannHypothesis.lean`. It depends on Mathlib only.

Why not use OpenAI's own `lean/` folder: their `lakefile.lean` runs code when Lake reads it (it clones 11
extra packages and applies patches), and pulls about 40 dependencies the ERH proof never imports.
Comparator assumes the lakefile is trusted, so we use our own 20-line `lakefile.toml` instead.

Pinned: Lean `v4.34.1`, Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612` (same as OpenAI's manifest).

## What you need
- **Linux** (Comparator's sandbox, `landrun`, uses the Linux Landlock feature, kernel 5.13 or newer).
  On Windows use WSL2 (Ubuntu). On a Mac use a Linux VM; see "Without Linux" at the end for the weaker fallback.
- About **15 GB free disk** (Mathlib cache about 6 GB, the ERH build a few GB more, tools 1 GB).
- **16 GB RAM** recommended. More cores make the build faster.
- `git`, `curl`, and Go 1.26 or newer (only to build `landrun`).

Expected time: Mathlib download 5-15 min; Comparator then builds the 1,081 files and replays the proof
in the Lean kernel: roughly 1-4 hours on an 8-core machine.

## 1. Install Lean's toolchain manager (elan)
```sh
curl https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh -sSf | sh -s -- -y --default-toolchain none
source ~/.elan/env
```

## 2. Get this folder and Mathlib's prebuilt files
```sh
git clone https://github.com/JimmysanUWU/OpenAI-December.git
cd OpenAI-December/erh-build
./verify_provenance.sh          # optional: should end with "PROVENANCE OK"
lake exe cache get              # downloads Mathlib's compiled files; must end without errors
```
Do **not** run `lake build` here before Comparator. Comparator's guarantee assumes the solution files
have not been compiled outside its sandbox in this folder.

## 3. Build the three tools (once)
```sh
mkdir -p ~/lean-tools && cd ~/lean-tools

# Comparator and lean4export, at the release matching Lean 4.34, compiled with Lean 4.34.1
git clone https://github.com/leanprover/comparator.git
cd comparator
git checkout v4.34.0
echo 'leanprover/lean4:v4.34.1' > lean-toolchain
lake build lean4export comparator
cd ..

# landrun, from source
git clone https://github.com/Zouuup/landrun.git
cd landrun && go build -o ~/lean-tools/bin/landrun ./cmd/landrun && cd ..

mkdir -p bin
cp comparator/.lake/build/bin/comparator bin/
cp comparator/.lake/packages/lean4export/.lake/build/bin/lean4export bin/
export PATH="$HOME/lean-tools/bin:$PATH"
```
(I tested this exact tool build on Lean 4.34.1 and checked that Comparator correctly rejects one of its own test cases.)

## 4. Run the check
From `OpenAI-December/erh-build`, as a normal (non-root) user:
```sh
export PATH="$HOME/lean-tools/bin:$PATH"
lake env comparator comparator-erh.json 2>&1 | tee comparator-erh.log
echo "exit code: ${PIPESTATUS[0]}"
```
If your system uses systemd, Comparator's authors recommend this wrapper, which also blocks UNIX sockets
inside the sandbox:
```sh
systemd-run --property=RestrictAddressFamilies=~AF_UNIX --user --pty -E PATH="$PATH" \
  --working-directory "$(pwd)" -- bash -c 'lake env comparator comparator-erh.json' 2>&1 | tee comparator-erh.log
```
Warnings from `landrun` about Landlock ABI versions (UDP, UNIX sockets) are normal on older kernels.

## 5. Reading the result
- **Pass:** the last line is `Your solution is okay!` and the exit code is 0. That certifies that
  `riemannHypothesis` (Mathlib's `RiemannHypothesis`), `generalized_riemann_hypothesis` (primitive Dirichlet
  characters) and `extended_riemann_hypothesis` (every number field) are proved, with exactly the statements
  in the challenge file, using no axioms beyond `propext`, `Quot.sound`, `Classical.choice`, and accepted by
  the Lean kernel.
- **Fail:** a line starting `uncaught exception:` and a non-zero exit code. The message says which check
  failed: statement mismatch (`theorem statement do not match`), an extra axiom, a kernel rejection, or a
  build error. A build error in an OAI file is also a fail for our purposes; save the log.
- Please send me `comparator-erh.log` (or its last 50 lines) either way.

## Optional: a second, independent kernel
Comparator can also replay the proof in the independent `nanoda` kernel. Follow the nanoda section of
Comparator's README, then set `"enable_nanoda": true` in `comparator-erh.json` and run step 4 again.

## Without Linux (weaker)
Comparator ships `scripts/fake-landrun.sh`, which runs everything without a sandbox:
`COMPARATOR_LANDRUN=$HOME/lean-tools/comparator/scripts/fake-landrun.sh lake env comparator comparator-erh.json`.
The statement, axiom and kernel checks are the same, but a malicious proof file could in principle tamper
with the build while it compiles. Treat a pass this way as strong evidence, not a certificate.
