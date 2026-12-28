# What the numbers mean

## Three cuts through one decision table

A shop module knows every shop label and all fees. A counter module knows all counter labels and the same fees. This makes changes to one channel local, while repeating each pricing decision. B makes each delivery method a unit of release. C separates channel vocabulary from the common price schedule. In all three designs a small package entry point dispatches the request. The [original plan](protocol.md) predates the code.

**Cohesion depends on which responsibility we name.** In B, express price and wording serve one product launch. From the perspective of a copywriter editing the whole shop, the three shop labels belong together instead. The examples below illustrate this choice. No file count is a direct measure of conceptual cohesion.

## Static edges and co-change

The baseline contains 2, 3 and 4 directed import edges for A, B and C respectively. A's two are from the entry point to the channel modules. C adds two imports of tariff. B dispatches to three methods. Only explicit internal relative imports count. This deliberately narrow measure ignores common business knowledge, call frequency and dependencies outside the package.

A's counter and shop change together in five requests. Given a counter edit this is 5/5, given a shop edit 5/6. The denominator matters. In B, bike and dispatch have 1/1 in both directions. The single observation is the introduction of bike delivery. Neither number establishes a general law. These six branches are independent interventions, not a reconstruction of normal development history.

## Two useful reversals

Shop copy (E03) touches three files in B and one in C. Both replace exactly three lines. The express relaunch (E05) touches one file in B and three in C. Count each of the six requests once and the total is 10 each. Give E03 one extra vote and B/C become 13/11. Give E05 the extra vote instead and they become 11/13. This is a weighting exercise, not extra observations.

The blanket surcharge (E06) fits in C's tariff file. It still needs two edits inside it. The price could be factored further. The bike option (E04) needs a new module and registration in B. Leaving out the new module makes the import fail before any quotes can run. Keeping the dispatch file unchanged leaves the new method unreachable.

## Controlled omissions

Every changed file is restored to its baseline contents once, or dropped if it is new, with everything else at the requested revision. This also includes single-file requests, where the omitted version is the baseline. Each trial runs the new expected values. [Trial data](../results/trials.json) records all failures, plus examples where the same valid order gets two prices. A missing method gives KeyError and is counted as a wrong output. A failed package import is recorded separately (zero calls).

| Design | Omission trials | Two different prices | Import failures |
|---|---:|---:|---:|
| A | 11 | 8 | 0 |
| B | 10 | 0 | 1 |
| C | 10 | 0 | 0 |

All 31 omissions are caught by the oracle. In E01, omitting the new counter rule in A creates four price disagreements, at 5000, 5001, 5500 and 5999 cents. Omitting the new tariff in C produces eight wrong outputs at those same amounts across both channels. A pure equality check would miss all eight. Other omissions leave stale labels or missing options. A whole-file omission cannot detect a forgotten expression inside an otherwise edited file.

## Limits

These are hand-built packages with short functions. There is no random sample, measured developer time, long-lived history or controlled human study. E04 genuinely expands the supported input domain. The test vectors cover boundaries and illustrative totals rather than every integer. Deliberate duplication in A and fixed package layouts influence the outcome. A configuration table, a generated catalog or a different API could move those costs again.

## Reading

The [Wiki article](https://werzingerma.github.io/#/software-architecture/1/3) places this study in context. [Stevens, Myers and Constantine](https://bitsavers.trailing-edge.com/pdf/ibm/IBM_Systems_Journal/382/stevens.pdf) distinguish relations across modules from binding within them. [Fowler](https://www.martinfowler.com/ieeeSoftware/coupling.pdf) explains change dependencies hidden by duplication. The directed counts are inspired by [Zimmermann et al.](https://www.st.cs.uni-saarland.de/edu/softmine2007/Papers/zimmermann05a.pdf). This is a controlled illustration of the idea, not a replication of ROSE.
