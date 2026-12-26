# Lower confidence bounds on hidden entropy production from one labeled Markov jump trajectory

Chris Blaschke (Ax0s) · Preprint, not peer reviewed · [Paper (PDF)](paper/hidden-entropy-bounds.pdf) · [All versions on Zenodo](https://doi.org/10.5281/zenodo.25513259) · [All our research](https://github.com/chrisblaschke/research)

A detector records every label change and its time, but misses jumps between states with the same label. How much can one record tell us about entropy production during that run, or about the average over many runs?

One record can give a stronger lower bound for **this run** than for **the average**. Imagine a machine that either runs a motor or stays still for the whole experiment. When the motor runs, even a very long recording cannot tell us how often the machine stays still. If the motor runs only one time in ten, the average rate is just a tenth of the motor’s rate.

The paper gives separate confidence bounds for both quantities. They measure how much more likely a hidden path is than its reverse, not how much heat the motor releases. They do not recover the machine's true average rate.

## Results

### At a fixed time (Theorem 1)

The hidden process is a finite, time-homogeneous Markov jump chain. Each state has a fixed label in a finite alphabet and is unchanged by time reversal. At a fixed time $T$, the path entropy $S_T$ is the log ratio of the forward path density to the reversed path density under the same generator started from the law at time $T$. For a stationary start, write $\sigma=\mathbb E S_T/T$.

Before observing the record, fix $0<h<T$, $\theta\ge 1$, $0<\alpha<1$ and a list of $M$ bounded measurable scores on label windows of length $h$. Include zero. Each score must have range width at most $R$ and expectation at most $\sigma$ **for every stationary model and label map**. Average each score over all window starts from $0$ to $T-h$, including overlaps. Let $V$ be the largest of these averages and set

$$
b(x)=\frac{(1+\theta)x+\theta+\log\theta+Rh}{T}+\frac{R^2h}{8\theta}.
$$

Each lower bound holds with probability at least $1-\alpha$ over runs, **separately**, not jointly or conditional on the observed record:

- **This run, any starting law:** $S_T/T\ge V-b(\log(M/\alpha))$. Do not round a negative bound up to zero: path entropy can be negative.
- **Mean, stationary start:** $\sigma\ge\max(0,\alpha V-b(\log M))$. Also $\mathbb E V\le\sigma+b(\log M)$. Stationary mixtures are allowed.

Neither bound needs a mixing time, a rate cap or a bound on the number of hidden states.

### Long records (Theorem 3)

For a stationary ergodic label law, consider sequences of stationary finite models whose label laws converge to it in total variation on every fixed time interval. Let $c$ be the infimum, over those sequences, of the limit inferior of their entropy rates.

If $0<c<\infty$, the sharp levels at fixed confidence $1-\alpha$ are **$c$ for the run and $\alpha c$ for the mean**. Lists and parameters can be chosen as a function of $T$ without knowing the label law so that the bounds converge in probability to those levels. No uniformly valid label-only lower bound can beat its level by any fixed positive amount with probability tending to one.

In [Petkov's five-cycle example](https://hexagonmath.org/pdf/2611.00658v1) the labels look the same forwards and backwards. Petkov found the exact minimum over finite models. Section 4 shows that allowing approximations leaves that minimum unchanged and gives a bounded score using excursion counts. At 95% confidence the two levels are about **3.702 and 0.185 nats per unit time**, respectively.

### Earlier results on the mean

The factor $\alpha$ for one stationary start appears in three earlier preprints:

- Weiqi Jiang, [Two Fundamental Scales of Dissipation Inference](https://doi.org/10.5281/zenodo.25137841) (13 December 2026): fully timed jumps and the resting-state argument above.
- Weiqi Jiang, [Confidence Bounds on Dissipation from Independent Trajectories](https://doi.org/10.5281/zenodo.25311349) (17 December 2026): sampled records with hidden states and an unknown noisy detector.
- Xu Cao and Wenxuan Xiao, [How Much Dissipation Can a Single Trajectory Certify?](https://doi.org/10.5281/zenodo.25332687) (17 December 2026): sampled records, including explicit bounds under Poisson sampling, state limits and repeated looks at the data.

The two later papers also select records and repair hidden flows to construct stationary comparison models. Our mean bound treats continuously recorded deterministic labels. The run bound concerns a different quantity: the signed entropy of the realized path.

## What this paper does not claim

- Hidden activity can produce entropy without changing any label. The sharp levels are limits on what a record can certify, not estimates of the actual generator's rate.
- The paper gives no uniform time to reach those levels and no guarantee for a stopping time chosen from the data. It does not cover missed label switches, noisy readout or states that change under reversal.
- The general score search has no demonstrated practical running time. There is no experimental validation.

## Verify

Run from the repository root with Bash and Python 3.10 or later. The checks use only the standard library and take about a second. The runner uses [uv](https://docs.astral.sh/uv/) offline if available, otherwise `python3`.

```sh
bash verify/run_all.sh
```

[The script](verify/check.py) checks the fitted-chain inequality (Lemma 2) in 1,185 cases on two and three states. It simulates Theorem 1 on two fully visible three-state cycles, integrating scores between label changes. These seeded examples do not establish worst-case coverage or prove the theorems.

Two deliberately broken bounds fail at 5% nominal error. Dropping the last term in $b$ gives about 19% error in 400 simulated runs. Clipping the run bound at zero gives 25% error in a two-state calculation.

## Build the paper

With pdfLaTeX and latexmk installed, build the [LaTeX source](paper/hidden-entropy-bounds.tex) from the repository root:

```sh
cd paper
latexmk -pdf -halt-on-error hidden-entropy-bounds.tex
```

## Versions

- [1.0.1](https://doi.org/10.5281/zenodo.25581222) · 23 December 2026 · Credits the three earlier preprints omitted from 1.0.0. Theorems, constants and checks unchanged.
- [1.0.0](https://doi.org/10.5281/zenodo.25513260) · 21 December 2026 · Initial preprint and finite checks.

## Cite

Use [CITATION.cff](CITATION.cff) for the current preprint, or cite the DOI of the version you used.

## License and AI disclosure

The [paper](paper/LICENSE) is licensed under CC BY 4.0 and the [checks](LICENSE) under MIT. AI systems developed the proofs, wrote code, drafted the manuscript and checked finite examples. No human expert has reviewed the proofs. Chris Blaschke takes full responsibility for the work.
