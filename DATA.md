# Reading the Sahara Lab data

The downloadable tables live in [docs/data](docs/data/). Read CSVs as UTF-8. A few have an initial byte order mark, so Python readers can use `encoding="utf-8-sig"` throughout. The decimal separator is a point. Preserve leading zeros when displaying chapter, proposal and study numbers. Thousands separators on web pages are for display.

## Follow one claim into the files

1. Open [proposal 02](docs/ideas/02.html) and look up proposal 2 in [proposals.csv](docs/data/proposals.csv). The letter describes the scope of the intervention. For the proposed test of that idea, find 2 in [studies.csv](docs/data/studies.csv).
2. In [study-items.csv](docs/data/study-items.csv), filter on the same proposal, multiply each quantity by its rate in USD, then sum the subtotals. These illustrative prices need local verification. They cover a study only.
3. Split the study's `reference_keys` on spaces. Look up each key in [references.csv](docs/data/references.csv) or [references.csl.json](docs/data/references.csl.json). The evidence notes explain what each reference contributes. The short guide has [its own evidence table](docs/data/guide-evidence.csv) with access notes.
4. Look for an observation that would reverse the decision. For example, where regrowth is being protected, a count of protected shoots alone cannot reveal losses in adjacent fields or restrictions on herders.

The Markdown chapters use the same research keys as the website. A reference can occur in multiple chapters. A URL may appear under several keys. Some papers were available only as abstracts or excerpts. Published measurements, transcriptions, the author's assumptions and modelled results carry different levels of uncertainty.

## Main table families

All file names below are relative to [docs/data](docs/data/). An asterisk groups tables with the same prefix.

| Files | How to read them | Important qualification |
| --- | --- | --- |
| `stations.csv`, `station-*.csv`, `stations.geojson` | Join station identifiers to sources, normal periods, monthly rainfall in mm, temperatures in °C and pairwise comparisons. | A weather station represents a point. Check the baseline period before comparing two series. |
| `roof-*.csv` | Compare annual limits, monthly collection and delivered service in litres by roof area, collection yield, timing and initial tank contents. | A mean month hides gaps between storms. Potability is outside the model. |
| `replay-*.csv` | Trace each station and year through source data, timing assumptions, tank balances, dry-gap limits and sensitivity checks. | Monthly totals and counts of rainy days allow many daily sequences. A constructed sequence is one possibility. |
| `niger-rain.csv`, `niger-alerts.csv`, `niger-coincidence.csv` | Follow station-year rainfall and simultaneous demand for support at different cutoffs. | The artificial comparisons are conditional on the observed sample. |
| `niamey-*.csv` | Compare published and day-weighted means in m³/s, monthly volumes in m³ and annual totals in km³. | Check differences between publication editions and the length of each month. |
| `annual-ledger.csv`, `finance-scenarios.csv`, `niger-items.csv`, `niger-rates.csv`, `niger-renewal.csv` | Separate establishment, scheduled care, real or assumed labour, service life and discounted values. | Identify the currency in each column. Local FCFA cost schedules and illustrative USD budgets serve different purposes. |
| `tree-allocations.csv`, `outages.csv`, `two-outages.csv` | Compare monthly demand in m³/ha and stress deliveries over outage dates. | A favourable annual balance can conceal an empty tank in the hottest month. |
| `avdat.csv`, `avdat-comparison.csv` | Match treatment and control by slope and season. Runoff share divides by seasonal rainfall. Relative change divides by the matched control. | Small experimental plots give no direct farm delivery estimate. See [chapter 56](research/56-avdat.md). |
| `egypt.csv`, `water-bounds.csv` | Use table, place and grade together. P, S and T denote primary, secondary and tertiary treatment. Source volumes are in millions of m³. Model thresholds are in m³/year. | Bounds count possible qualifying stations under stated allocations. The data cannot identify a qualifying town or establish safe reuse. See [chapter 74](research/74-critical-day.md). |
| `gum.csv`, `power.csv`, `shade.csv` | Reproduce the labour constraint, electricity comparison and change in the share of shaded waiting time in chapters 75, 76 and 78. | The gum margin omits other costs. The carbon comparison depends on what would use the electricity. The shade result depends on whose time is counted. |
| `packages.csv`, `portfolios.csv` | Three study IDs per package. Sum package USD budgets for any non-empty subset. The high case applies a common 20% increase. | The 255 combinations describe options, each with its own scope. No probability is assigned to the high case. |

The terrace series used on the landing page is in [docs/assets/zmerten.csv](docs/assets/zmerten.csv). See [rights and credits](RIGHTS.md) for attribution and modification notes. The editable data, calculation code and independent tests are in [data](data/), [tools](tools/) and [tests](tests/).

## Reproduce one scenario

A 25 ha grove at 15,000 m³/ha per year needs 375,000 m³ delivered annually. For a peak of 150% of average, a source at 50% of average, 75% delivery and a 10% available share, the annual source threshold is 375,000 × 1.5 ÷ (0.50 × 0.75 × 0.10) = 15,000,000 m³. Select all three grades in the [water tool](docs/water.html).

For a group of n stations with a combined volume V and threshold T, at most the smaller of n and floor(V/T) can qualify. If V reaches n × T, at least one must qualify. Otherwise all can be just below threshold or lower. These bounds assume no individual capacity limit beyond the group total. Summing the group bounds gives **16 to 162** out of 518. Splitting each group's volume evenly gives **46**. These are three different statements about the same incomplete information.

