# UK Supplement Price Index

How much did the cost of buying the same 20 supplement packs change in a month? In November 2026, the basket cost **4.74% less** than in October. Only three pack prices changed. Two fell and one rose.

| UK month-end | Index level | Change from previous month | Matched packs |
| --- | ---: | ---: | ---: |
| 31 October 2026 | 100.00 | Base | 20 of 20 |
| 30 November 2026 | 95.26 | −4.74% | 20 of 20 |

**How to read this.** October is set to 100. Each pack contributes one unit to the basket, so a change in a more expensive pack can have a larger effect. A fall in the index can coexist with unchanged prices for most packs.

[Download the series](index.csv) · [Read the methodology](METHODOLOGY.md) · [Check the calculation](basket.py)

## Scope

This small, deliberately selected panel covers UK-facing online sellers. It cannot estimate national inflation or average household spending. We release complete month-ends from the base onwards. We withhold individual offers, pack identities, basket totals and seller-level results.

## Check the maths

Run `python3 basket.py` with Python 3.10 or newer. It tests a fictional basket, including the missing-observation rule. The public CSV lets you check the rounded movement. Rebuilding the observed levels requires the private observations.

## Attribution and citation

[Protokols](https://www.protokols.co.uk/) funds the research and sells supplements. Edition 1 excludes its products. We transformed [PerDose UK price and stock observations](https://perdose.co.uk/data/) into a fixed-basket series. Source data attribution under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Protokols selected the basket and calculated all index levels.

> Protokols Research (2026). UK Supplement Price Index, edition 1, October–November 2026. https://github.com/protokols-research/uk-supplement-price-index

For corrections, open an issue with the observation date and the calculation in question. Please keep commercial records out of public issues.
