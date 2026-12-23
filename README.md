# Lower confidence bounds on hidden entropy production from one labeled Markov jump trajectory

Chris Blaschke, Ax0s · Preprint 1.0.1 · December 2026

[Version 1.0.1](https://doi.org/10.5281/zenodo.25581222) · [All versions](https://doi.org/10.5281/zenodo.25513259) · [Read the paper](paper/hidden-entropy-bounds.pdf) · [LaTeX source](paper/hidden-entropy-bounds.tex) · [Finite checks](checks/check.py)

A detector records all label switches but misses jumps between states with the same label. What can one record tell us about entropy production during that run? What can it tell us about the average over runs?

Theorem 1 gives separate lower confidence bounds for the two quantities. The bound for the run permits any starting distribution. The mean bound requires stationarity. Both use overlapping windows at a fixed horizon, without a supplied mixing time. Entropy here is a log path likelihood ratio, not measured heat.

For a stationary ergodic label law, let **c** be the least limiting stationary rate among finite models approximating the law in total variation on every fixed interval. When this number is positive and finite, Theorem 3 gives sharp long-record levels at confidence 1 − α: **c for the run and αc for the mean**. These are not estimates of the actual generator's rate.

The two levels differ because a source may rest forever with some probability. If it contains a motor of rate v with probability w and is otherwise still, its mean rate is wv. Yet with probability w its whole record looks exactly like the motor's. More recording does not remove this ambiguity.

## Earlier results on the mean

The factor α for the mean appears in three earlier preprints, which version 1.0.0 did not cite:

- Weiqi Jiang, [Two Fundamental Scales of Dissipation Inference](https://doi.org/10.5281/zenodo.25137841) (13 December 2026), for records in which every jump is timed. It gives the resting-state argument above.
- Weiqi Jiang, [Confidence Bounds on Dissipation from Independent Trajectories](https://doi.org/10.5281/zenodo.25311349) (17 December 2026), for sampled records from hidden states and an unknown noisy detector.
- Xu Cao and Wenxuan Xiao, [How Much Dissipation Can a Single Trajectory Certify?](https://doi.org/10.5281/zenodo.25332687) (17 December 2026), for sampled records, with explicit bounds for a Poisson sampling clock. They also treat a fixed limit on the number of states and repeated looks at the data.

The two later papers also select records and repair the hidden flows to build a stationary comparison model, as our proof does. Our mean bound is a counterpart for labels recorded continuously. The run bound covers a different quantity, the signed log ratio of the realized path, from any starting distribution.

## Example

In [Petkov's five-cycle example](https://hexagonmath.org/pdf/2611.00658v1), the label law is unchanged by time reversal. Petkov found the exact minimum over finite models. Section 4 shows that the relaxed minimum is the same, about 3.702 nats per unit time, and gives a bounded score using excursion counts.

The general score search has no demonstrated practical running time. There is no experimental validation.

## Changes in 1.0.1

This version corrects the account of earlier work in the abstract, introduction, proofs and references. The theorems, constants and checks are unchanged from [version 1.0.0](https://doi.org/10.5281/zenodo.25513260).

## Run the checks

With [uv](https://docs.astral.sh/uv/) and Python 3.10 or later installed, run from the repository root:

```sh
uv run --offline --no-project checks/check.py
```

No third-party Python packages are required, so `python3 checks/check.py` works too. The script checks the fitted-chain inequality for 1,185 cases on two and three states. It runs seeded simulations of Theorem 1 on two three-state cycles, integrating the score between label changes. Every state is visible in these simulations. They are smoke tests, not estimates of worst-case coverage.

The script also rejects two deliberately broken bounds at a nominal 5% error. Dropping the last penalty term gives about 19% error in 400 simulated runs of a strongly driven cycle. Clipping the realized endpoint to zero gives 25% error in a two-state calculation. The other constants are proved in the paper, not tested tightly here.

## Build the PDF

With a TeX distribution including pdfLaTeX and latexmk:

```sh
cd paper
latexmk -pdf -halt-on-error hidden-entropy-bounds.tex
```

## Disclosure and licenses

AI systems developed the proofs, drafted the manuscript and checked finite examples. No human expert has reviewed the proofs. The executable checks are not formal verification or peer review.

The [paper](paper/LICENSE) is licensed under CC BY 4.0. The [checks](LICENSE) are MIT-licensed. See [CITATION.cff](CITATION.cff) for citation metadata.
