# Building the UK Supplement Price Index

Edition 1 · Basket fixed on 9 December 2026 · October 2026 = 100

## Which packs qualify?

We selected 20 categories, starting with multivitamins, fish oil, vitamin D, vitamin C and magnesium. The [Food Standards Agency consumer survey](https://www.food.gov.uk/sites/default/files/media/document/food-supplements-consumer-research.pdf) informed that starting set. We added seven vitamin and mineral categories and eight other categories. Each selected pack needed an identifiable seller, product, size, serving and usable history.

We hold the seller, product identifier, pack size, serving count, ingredient form, stated strength and barcode where available constant. Each quantity is one pack. UK-facing offers in sterling can include imports. A generally available discount on one pack counts when the feed reflects it. Delivery, multibuys and subscriptions are excluded.

## When do we count an observation?

We use dated [PerDose observations](https://perdose.co.uk/data/). Current offers must be in stock and checked within seven days. For historical month-ends we use the last recorded stock and price event on or before the cutoff. An unchanged observation may be older. We assume that the pack specification held during the historical period.

If a pack is missing, unavailable or ambiguous, we withhold the whole level for that date. We never fill the gap by choosing another seller or increasing the other weights. Interim checks stay outside the monthly series.

## Calculation

Let C(t) be the sum of the 20 single-pack observations in integer minor units. We calculate with unrounded totals.

- Index level for month t = 100 × C(t) / C(October 2026).
- Monthly change (%) = 100 × (C(t) / C(previous calendar month) − 1).
- Annual change (%) uses the same month one year earlier. Both closes must be complete.

Only displayed results are rounded to two decimal places. The CSV fields give the ISO month-end date, unitless index, percentage change from the previous month (blank at the base or after a gap) and number of matched packs. A change calculated from rounded index levels may differ slightly.

For an artificial example, let a basket of 20 tokens start with five points each. If one token drops to four points and the others stay fixed, the level falls from 100 to 99. The example uses arbitrary points.

## What can affect the result?

The [fixed-quantity approach](https://www.bls.gov/opub/hom/cpi/calculation.htm) gives each pack a base share proportional to its cost. We have no household expenditure or sales weights. Three sellers account for 17 of the 20 observations. Retrospective selection may favour products that remained available. A month-end can miss a promotion that expired earlier in the month.

## Maintenance

Review membership annually and investigate any change in size or formula. Record the reason and effective date of each replacement. Price both baskets over a complete overlap month and link the new series at that level. If an overlap is unavailable, start a separate series. Date corrections and retain earlier releases in version history.
