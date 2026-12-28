# Shipping · Coupling and cohesion

[![Replay shipping changes](https://github.com/werzingerma/shipping-coupling-experiment/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/werzingerma/shipping-coupling-experiment/actions/workflows/tests.yml)
[German field report](https://werzingerma.github.io/#/software-architecture/1/3/versand) · [Study plan](docs/protocol.md) · [Findings and limitations](docs/results.md) · [Reproduce](docs/reproduction.md)

**A €55 basket, two different shipping fees.** Change the free-shipping threshold in the shop but forget the counter and one channel charges €4.90 while the other charges nothing. The two modules have no direct import between them.

Three implementations return the same fee and label for the same request. [A](shipping/a) groups by sales channel. [B](shipping/b) groups by delivery method. [C](shipping/c) shares one tariff between two presenters. Each branch changes exactly one requirement from [baseline-v1](https://github.com/werzingerma/shipping-coupling-experiment/tree/baseline-v1). Main retains the baseline plus the replay tools.

## Run locally

```sh
git clone https://github.com/werzingerma/shipping-coupling-experiment.git
cd shipping-coupling-experiment
uv sync --locked
uv run python -m shipping c shop standard 5500
uv run pytest -q
uv run python -m analysis.replay
uv run python -m analysis.summary
```

The CLI takes integer cents and prints a (fee, label) pair. Use Python 3.13 and a full clone. See [the reproduction notes](docs/reproduction.md) for individual branches and counterexamples.

## How many production files changed?

| Independent change · open diff | A · Channel | B · Method | C · Tariff |
|---|---:|---:|---:|
| [E01 · Free from €60](https://github.com/werzingerma/shipping-coupling-experiment/compare/baseline-v1...E01) | 2 | 1 | 1 |
| [E02 · Lower express fee](https://github.com/werzingerma/shipping-coupling-experiment/compare/baseline-v1...E02) | 2 | 1 | 1 |
| [E03 · Replace shop labels](https://github.com/werzingerma/shipping-coupling-experiment/compare/baseline-v1...E03) | 1 | 3 | 1 |
| [E04 · Add bike delivery](https://github.com/werzingerma/shipping-coupling-experiment/compare/baseline-v1...E04) | 2 | 2 | 3 |
| [E05 · Express relaunch](https://github.com/werzingerma/shipping-coupling-experiment/compare/baseline-v1...E05) | 2 | 1 | 3 |
| [E06 · Delivery surcharge](https://github.com/werzingerma/shipping-coupling-experiment/compare/baseline-v1...E06) | 2 | 2 | 1 |
| Total file touches | 11 | 10 | 10 |

![Files changed per request, grouped by design](results/touches.png)

B and C tie on total touches. For a relaunch B keeps fee and both labels together. For shop-wide copy changes C keeps all the shop wording together. **Which decisions change as a unit?** The answer changes which boundary is useful.

## Evidence

- [1,188 complete quote checks and 31 deliberately incomplete edits](results/trials.json)
- [File changes and line churn](results/changes.csv) · [Summary](results/summary.csv)
- [Imports](results/imports.csv) · [Joint changes](results/pairs.csv) · [Omissions](results/omissions.csv)

All prices and requests are synthetic. Counts describe these implementations and this workload. They are not estimates of engineering effort or the likelihood of an incident.
