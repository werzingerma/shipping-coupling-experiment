# Study plan · before implementation

One public operation: `quote(channel, method, subtotal_cents) -> (fee_cents, label)`. Prices are invented, integer cents. Inputs are valid channels, supported methods and nonnegative integer subtotals. The shop and the staffed counter must agree on price. Labels are intentionally different. No persistence, network, taxes or discount stacking.

| Method | Fee | Shop | Counter |
|---|---|---|---|
| standard | 490 below 5000, otherwise 0 | Standardversand | STD |
| express | 990 | Expressversand | EXP |
| pickup | 0 | Abholung | ABH |

## Competing boundaries

A. One module per channel, price decisions repeated. B. One per method, including both labels. C. Common pricing policy with one presenter per channel. Each package includes its own entry point. Keep clients and contract identical.

## Six separate requests, each applied to the baseline

| ID | Change | Prediction |
|---|---|---|
| E01 | Move free standard shipping to 6000, inclusive. | A repeats the edit. |
| E02 | Lower express to 890. | B and C localize it. |
| E03 | Replace all three shop labels with delivery descriptions. | B spreads copy changes. |
| E04 | Add bike delivery for 690 with Fahrradkurier and RAD. | C needs policy and presenters. |
| E05 | Relaunch express at 1290, Morgen bis 12 Uhr and E12. | B keeps the bundle together. |
| E06 | Add 100 per shipment to standard and express, even on waived base fees. Pickup stays free. | C can implement this once. |

No new helper abstractions or restructuring during a request. Count edited, added and removed production Python files inside each design, including dispatch. Also count changed lines via Git numstat (all source lines, including whitespace and comments), directed internal module import edges via the AST, and joint touches of file pairs across requests. An import edge is counted once per source/target module. Different groupings imply different file counts; no single score measures cohesion.

Verify all outputs against an independent table of expected prices and labels. Test threshold neighbors, waived shipping, both channels and all applicable methods. For each changed production file, repeat the request with just that file reverted or omitted. Capture pricing disagreements, uniformly wrong prices, stale labels and errors. A failed trial is a possible incomplete edit, not a bug probability.

The six requests are deliberately constructed examples with equal weight. Compare repricing against a bundled relaunch. Check how changing the request mix alters the conclusion. No inference about programmer effort or naturally occurring commit frequencies.
