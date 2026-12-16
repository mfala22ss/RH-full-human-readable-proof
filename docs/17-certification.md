# Kimi's full Lean 4.35 certification of the compact proof

Kimi K3.1 Pro (Open Math) delivered this run on 17 December 2026 as `rh-certification.zip`. The user had
approved a full build. It is committed unchanged in
[`kimi-deliver/rh-certification/`](../kimi-deliver/rh-certification/README.md), with the zip itself and
the unpacked files. Claude Code checked it the same day. The recheck is in section 3.

## 1. The result in plain words

Kimi took the exact compact edition this project follows, commit `72fead1` of `lsernau/grh-lean`. It
compiled all of it from source with Lean 4.35.0, against the pinned Mathlib `56a00585`. Lean finished
all 9,843 build jobs with exit status 0. Kimi then asked Lean which axioms the final theorems depend on.
For all eight theorems Kimi checked, the answer was the three standard ones, `propext`,
`Classical.choice` and `Quot.sound`. There was no `sorryAx` (an unfinished proof) and no custom axiom.

So the Lean kernel accepts that these statements follow from Mathlib's definitions and the standard
foundations, with nothing assumed along the way:

$$
\texttt{riemannHypothesis} : \forall s\in\mathbb C,\ \zeta(s)=0,\ s\notin\{-2,-4,-6,\dots\},\ s\neq 1
\ \Longrightarrow\ \operatorname{Re}s=\tfrac12 ,
$$

and, for every modulus $N\ge 1$ and every Dirichlet character $\chi$ mod $N$,

$$
L(s,\chi)\neq 0 \ \text{ for } \operatorname{Re}s>\tfrac12 \ \ (\chi\neq 1 \text{ or } s\neq 1),
\qquad
0<\operatorname{Re}s<1,\ L(s,\chi)=0 \ \Longrightarrow\ \operatorname{Re}s=\tfrac12 .
$$

The first statement is Mathlib's own definition `RiemannHypothesis`
(`Mathlib/NumberTheory/LSeries/RiemannZeta.lean`, line 185 at the pinned commit). The other two are the
definitions in `src/Statements.lean`. Kimi's copies of both files are byte-identical to the pinned
sources.

## 2. What is in the archive

The archive is a bundle of evidence (Kimi's layout). It is not a complete workspace.

| Part | What it is for |
|---|---|
| `README.md`, `VALIDATION.json` | Kimi's summary of the result, the pins and the scope limits |
| `logs/build.log` | The successful `lake build`: 9,843 jobs, "Build completed successfully", exit 0, with GNU `time -v` figures |
| `logs/axioms.log` | `#print axioms` for the five exported theorems in `src/Main.lean` |
| `logs/global-axioms.log` | `#print axioms` for the core theorems `New.grh`, `New.zeros_on_line` and `New.zeta_zeros_on_line` |
| `logs/initial-quota-failure.log`, `logs/resumed-quota-failure.log` | Two earlier attempts that stopped because the disk quota was full |
| `logs/cache-get.log` | The download of Mathlib's prebuilt files (`lake exe cache get`, 9,031 files) |
| `compiled/` | The compiled `Main.olean`, `Main.ilean` and `New/Main.olean` |
| `source/` | The Lean files the result depends on, plus Mathlib's two L-series files |
| [`scripts/`](../kimi-deliver/rh-certification/scripts/run-build.sh) | The build and axiom-report scripts, and the Python checker for the axiom logs |
| `environment.json`, `dependency-verification.json`, `axiom-validation.json` | The toolchain, the nine dependency revisions and the parsed axiom results |
| `SHA256SUMS`, `logs/checksums.txt` | Checksums for every file |

One thing the table hides: the build itself took three attempts in the same workspace. The first two
stopped at a 16 GiB disk quota. Kimi cleared archive files (934,543,360 bytes), and the quota was then
raised to 32 GiB. The third attempt completed the build. Modules compiled in the failed attempts were
reused, which is normal Lake behaviour. ESTABLISHED by count in section 3: every module still appears as
compiled in one of the three logs.

## 3. Claude Code's recheck (17 December 2026)

| Check | Result |
|---|---|
| Kimi's `SHA256SUMS`, checked in place in this repo | 27 / 27 OK |
| `source/` against the local checkout at `72fead1` | `Main.lean`, `New/Main.lean`, `Statements.lean`, `QuadField.lean` and `PrintAxioms.lean` byte-identical |
| `source/mathlib/` against the local Mathlib at `56a00585` | `RiemannZeta.lean` and `DirichletContinuation.lean` byte-identical |
| SHA-256 of `lake-manifest.json` | `1390a02c…573590ae` in Kimi's files and in the local checkout |
| Last lines of `build.log` | "Build completed successfully (9843 jobs)", `Exit status: 0` |
| Lean version recorded inside `compiled/New/Main.olean` | 4.35.0, commit `eb6cafb7` |
| Modules reachable from `Main` (counted from the imports at `72fead1`) | 794 |
| Of these, shown compiled or replayed in the final log | 672 (629 compiled, 43 replayed) |
| The other 122, shown compiled in an earlier attempt's log | all 122 (every one of the 794 appears as compiled in some log) |
| `sorry` in the final build log | none |
| Lines starting `error:` in the final build log | none; two `info` lines quote an internal `linarith` message, not a build error |
| Errors in the two failed attempts | 46 "system error 122" (disk quota exceeded), 5 "failed to write ... .olean", 2 "build failed"; none is a Lean error in a proof |
| `sorry`, `axiom`, `native_decide`, `implemented_by` in `src/` at `72fead1` | none |
| `Challenge.lean` | The `sorry` template for the comparator tool. Its five statements are `sorry` on purpose. The build does not use it. |
| Axiom logs | 8 reports, each `[propext, Classical.choice, Quot.sound]` |
| Hidden Unicode (format or private-use characters) or embedded instructions in the text files | none found |
| Paths in the logs | They name the Open Math workspace. The same paths are already public in the phase 6 and 7 logs here. |

The injection-scanner skill's `scan_document.py` is not on this machine. The Unicode and phrase scan
above was run with a short Python script instead.

### What Claude Code could not check

- **The kernel run itself.** Claude Code did not rerun the full build. That would take about an hour on
  4 cores and more than 16 GiB of disk. The local checkout has built only 125 of the 794 modules. The
  `.olean` files in the archive cannot be loaded without the other 793 modules' compiled files, so the
  `#print axioms` lines are Kimi's output, accepted as logged.
- **Mathlib's prebuilt files.** Kimi took Mathlib's compiled files from the official cache. It did not
  rebuild Mathlib from source. This is standard practice, but it trusts the cache server.
- **A second checker.** `lean4checker`, which replays the finished environment through the kernel again,
  was not run.

### Slips in Kimi's README

1. It gives the manifest hash as `1390a02c1729c30da719573590ae`. That is the first 16 and last 12
   characters of the true hash with the middle dropped, and no ellipsis. The full value
   (`1390a02c1729c30db51ee0b19ea7199a129ed899ac571a48956da719573590ae`) is correct in
   `VALIDATION.json`, `environment.json` and `run-build.sh`.
2. It calls `riemannHypothesis` "the exact Mathlib predicate of that name". Strictly, it is a theorem
   whose type is that predicate, `RiemannHypothesis`.
3. Our earlier note, not Kimi's README, said the build was waiting on memory: about 24 GB needed, about
   15 GiB available. The logs show the limit was disk. The machine has 15.6 GiB of memory, and peak
   memory use during the successful build was 9,197,728 KiB, about 8.8 GiB.

## 4. Why this counts as "verified", and what that word covers

ESTABLISHED, on the logs above. The proof was already machine-checked: independent kernels had accepted
this same commit with the same three axioms ([docs/12](12-verification.md) section 1). Kimi's run is a
further reproduction, under Lean 4.35.0 on a separate machine. It is the step Kimi itself had said was
missing.

Earlier on 17 December, Kimi called the proof "unverified globally, not disproved". That was a statement
about Kimi's own evidence. Its twelve section companions checked pieces of the proof, and Kimi had not
yet built the whole project or asked for the axioms of the final theorems. This run closes both gaps.
Kimi can now say, from its own evidence, what the other kernels had already reported: the whole compact
development compiles, and its final theorems rest only on the standard axioms.

What "verified" means here, precisely:

| Covered | Not covered |
|---|---|
| Every proof step in all 794 modules was checked by Lean's kernel | That Lean's kernel and compiler are free of bugs (trusted, as for any Lean proof) |
| No unfinished proof (`sorryAx`) and no extra axiom behind the eight final theorems | That Mathlib's cached build matches Mathlib's source (trusted cache) |
| The zeta statement is Mathlib's own `RiemannHypothesis` | That the Dirichlet statements in `Statements.lean` say what a number theorist means (read by eye: they do, see section 1) |
| The run used the exact pins: commit, Lean, Mathlib and nine dependencies | That a human understands the argument: no referee has read it ([docs/04](04-getting-it-reviewed.md)) |
| | That the readable proof in this repository is correct: those are Kimi's grades, reviewed by Kimi |

Kimi's own scope note agrees. Its README says the run "proves machine acceptance of this particular Lean
development at the exact pins above. It does not independently reconstruct all deep mathematics ... or
constitute independent referee approval."

## 5. Reproducing it

From a clone of `lsernau/grh-lean` at `72fead1`, with Lean 4.35.0 installed through elan:

```bash
cd grh-compact
lake exe cache get          # Mathlib's prebuilt files
lake build                  # needs more than 16 GiB of free disk
lake env lean scripts/PrintAxioms.lean
```

Then compare the output with `logs/axioms.log`. Kimi's own scripts in [`scripts/`](../kimi-deliver/rh-certification/scripts/run-axioms.sh) expect its workspace
layout (`.scratch/rh-certification/...`), so they need their paths edited before they will run anywhere
else.

## Glossary

| Term | Meaning |
|---|---|
| Kernel | The small core of Lean that checks every proof step |
| `lake build` | Lean's build command; compiles every module |
| `.olean` | A compiled Lean module |
| `#print axioms T` | Lists every axiom theorem `T` depends on |
| `propext`, `Classical.choice`, `Quot.sound` | The three standard axioms of Lean and Mathlib: propositional extensionality, the axiom of choice, quotient soundness |
| `sorryAx` | The axiom Lean inserts for an unfinished proof; its absence means no step was skipped |
| EDQUOT / system error 122 | Linux "disk quota exceeded" |
| Replayed | Lake reusing a module compiled in an earlier attempt and repeating its warnings |
