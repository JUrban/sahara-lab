# How long could the ground go without a rain day?

In one July, Niamey reports just two rain days. They could have come back to back. They could have been spaced nearly evenly. Neither uncertainty stops us from proving that somewhere that month there were at least ten consecutive days without a counted rain day. Stretch the question to two weeks and the answer changes. The same observations allow both a yes and a no.

## Ask the question the data can answer

A farmer choosing when to risk seed, a grazier asking about a water point, and the operator of a small roof tank care about different kinds of interruption. Water already in the soil can outlast a break in rain. A brief trace can end a statistician's dry spell while adding almost nothing to a tank. A heavy storm can run off a crusted surface before much reaches the roots. There is value in keeping these three questions separate.

- How many consecutive days could pass without a **counted rain day** at the reporting station?
- How many consecutive days could pass without enough rain at the plot to make a material contribution to the particular use?
- How long could the user manage without a new contribution, given the stock left in the system at the start of that interval?

This chapter answers the first question within the limits of published monthly counts. The others require measurements and a model of the service. For every window we calculate the shortest and longest that its longest interruption could have been. Twice saying “longest” may sound awkward. Imagine a stack of calendars. Each calendar respects all the monthly counts. Circle the longest gap on each sheet. Compare the smallest circle in the stack with the largest. Every real calendar consistent with the counts has to fall somewhere between them.

The term “dry day” below is a shorthand for a day outside the published rain-day count. The threshold and observation convention would have to be checked before comparing it across networks. A familiar climate index, consecutive dry days, uses daily precipitation below 1 mm in the European Climate Assessment index dictionary. The dictionary even distinguishes versions that treat a spell crossing a year boundary differently. We cannot infer a 1 mm threshold from the Niger tables. Our windows stop at their edges. [E95]

## Why a day in July matters

Wildemeersch and colleagues used a long monthly series for Niamey airport spanning 1905–1996 and a much shorter daily series for Sadoré spanning 1989–2010. The long monthly series did not show a significant fall in annual rain in the analysis. The daily series raised concerns about interruptions in supply to crops. The authors also followed root-zone water and crop performance under different land treatments. Each record had a different job. A century of totals could not tell the investigators what happened to a seedling between storms. [E96]

A wider analysis by Porkka and colleagues examined daily precipitation over agriculturally relevant parts of the Sahel in 1981–2017. Annual rainfall rose over about 56% of the area analysed. Only about 10% of that area of study met a more demanding test of improvement in at least two of three within-season indicators with none deteriorating. The denominators in both percentages cover the study region. The indicators concern the length of the rainy season and interruptions during sensitive stages. Neither percentage is a probability of success for a particular restoration technique. [E97]

Those studies begin from daily observations or daily estimates. Here the practical difficulty is what to do while waiting for such a record. A planner can discard an impossible claim, identify a risk that every compatible calendar contains, and distinguish both from an unresolved question. The exercise also reveals where an additional trip to the archive would actually change a decision.

## Work through one summer

The national yearbook gives Niamey the following pattern in 2022. The regional publication's Table 2 also reports July at 10.3 mm on two days and August at 244.6 mm on fourteen days. Shared upstream records remain possible. [E73] [E74] [E83]

| Month | Days | Counted rain days | Depth, mm |
|---|---:|---:|---:|
| July | 31 | 2 | 10.3 |
| August | 31 | 14 | 244.6 |
| September | 30 | 7 | 13.8 |
| Whole window | 92 | 23 | 268.7 |

July has 29 dry days to allocate. Two counted days separate at most three dry runs, including one before the first rain and one after the last. Nine days per run would absorb only 27. At least one run must reach ten days. One arrangement achieves that minimum with ten dry days, a rain day, ten dry days, a rain day and nine dry days.

August can begin with a rain day. The remaining fourteen spaces between or after its rain days can accommodate seventeen dry days without requiring a long gap. September can likewise start with a rain day and spread its dry days among the following spaces. No run need exceed ten in that construction. Ten is therefore the smallest possible maximum for all three months together.

At the other extreme put both July rain days first and all fourteen August rain days last. The last 29 days of July and the first 17 of August make **46 consecutive dry days**. A run starting in August and ending in September can reach 17 plus 23, or 40. A run spanning all three months would have to pass through August without meeting one of its fourteen rain days. That is impossible. Forty-six is the largest possible maximum.

Pooling the three months before calculating the minimum leads to the wrong answer. There are 69 dry days and 24 places around the 23 counted days. That crude division requires only a three-day gap. It lets the analyst move rain days out of August into July. The yearbook may have lost the dates. It still tells us which months held those days.

## A rule for any sequence of months

Take a consecutive block of complete months anywhere in the window. Count W rain days and D other days in that block. At most W + 1 gaps can hold the D days. If the proposed limit is L days, then D must be at most L times (W + 1). This must hold for every block, including each individual month and the window as a whole.

Divide D by W + 1 and round upward. Take the largest answer over all blocks. This gives a lower bound. A useful extra fact is that we can always arrange a calendar that reaches this bound when monthly counts are the only constraints. Here is how to check that claim.

### Build a calendar with the shortest possible longest gap

Start with no dry days carried in. Within the next month, assign as many dry days as possible before the first rain day without breaking the limit L, taking account of dry days that run on from the previous month. Insert that rain day. Assign up to L more dry days before the next rain day. Continue until all that month's counted rain days have places. Put its remaining dry days at the end.

This choice leaves as little dry carry for the next month as possible. If there are no counted days this month, everything adds to the carry. In symbols, entering with c dry days and processing a month with d dry days and w counted days gives the smallest trailing run

**new carry = max(0, c + d − L × w).**

If this exceeds L the calendar cannot meet the proposed limit. Why does the block calculation catch every such failure? Look back to the last time the carry was zero. Since then it has accumulated the sum of the dry days less L times the rain days. If that sum now exceeds L, we have a consecutive block with D greater than L times (W + 1). That block would already have forced a larger lower bound. Conversely, when every block passes, the construction proceeds through all the months. This proves the lower endpoint is attainable.

If every day is counted, zero is the answer. If no day is counted, the full window is the answer. The method needs neither a fitted rainfall distribution nor a guess about the day a storm crossed a gauge.

### Build a calendar with the longest possible interruption

Any dry run has a first month and a last. Every month strictly between them must have no counted days. For every block satisfying that condition, count its dry days. In a block of more than one month, push all the first month's rain days to its beginning and the last month's rain days to its end. All the dry days in the block now touch. For a single month put all its rain days together at one edge. The largest of these counts gives the exact upper endpoint.

A calendar attaining an endpoint is a mathematical witness. It can contain implausible clusters. No meteorological law or neighbouring station record has been used to rule such calendars out. The interval between the two endpoints has no probability attached to it. Its midpoint has no special standing. It would be particularly misleading to draw a random day pattern uniformly from the permitted calendars and call that a forecast.

## The three-month test

Take July through September in each of seventeen years at four stations. This common window allows an easy comparison. It is a deliberate simplification across a long gradient in season length and does not represent a local planting calendar. We use the national counts in chapter 54, including the convention that a dash receives zero counted days. Where a dash means missing observation the resulting bound is conditional on an assumption that should be replaced. [E71] [E72] [E73] [E74]

For a chosen interruption length, a result is **forced** when even the most evenly arranged compatible calendar has a gap at least that long. It is **excluded** when even the most clustered compatible calendar falls short. The remaining results are unresolved. The first table counts forced cases by station. There are seventeen windows per row.

| Station | At least 7 days | At least 14 days | Largest lower bound |
|---|---:|---:|---:|
| Agadez | 7 | 1 | 30 |
| Maradi aéroport | 1 | 0 | 7 |
| N’Guigmi | 5 | 1 | 31 |
| Niamey | 1 | 0 | 10 |

The 68 windows give 14 forced and 54 unresolved results for a seven-day threshold. At fourteen days the split is two forced and 66 unresolved. No window excludes either threshold. Even the smallest upper endpoint, at Maradi in 2010, reaches 30 days. These are counts of information states under a particular reading of the table. It would be indefensible to report that only two of 68 seasons had a fortnight-long interruption.

Look closely at the two apparent exceptions.

- Agadez in 2019 reports 51.6 mm on five July days and 134.4 mm on fourteen August days. There is a dash in September. Reading the latter as zero produces a lower bound of 30 days. The seventeen dry days of August could join those thirty, so the upper bound reaches 47. The original September log is a high-priority check.
- N’Guigmi in 2020 has the timing dispute in chapter 54. Its national July count is credited as zero, followed by seven and fifteen. That gives 31 to 55 days. The regional amounts strongly challenge the premise of an empty July. Moving the amounts cannot supply the missing daily record. Leave the case visibly disputed. [E90] [E91]

Dropping the disputed N’Guigmi window leaves one forced fortnight in 67 windows. Treating the Agadez September as unverified as well leaves no forced fortnight in the other 66. All 66 still allow such a gap. A planning office could resolve both source questions and would still have very limited evidence about the frequency of two-week interruptions.

## Follow the long season through New Year

Repeat the exercise from July through the following June. This choice keeps the long interval spanning December and January inside the same window. The 2008–2024 series supplies sixteen complete windows at each station. Every leap day is counted. A window beginning in July 2024 would require six further months and is left out.

At Agadez the last three months of the 2008 rainy-season window have eleven, eleven and five counted days. October through April then have none credited. Between the end of September and the beginning of May lie 212 consecutive days from those seven months alone. May 2009 has three counted days. With the September rains grouped at the very start and May's grouped at the very end, the 25 dry September days and 28 dry May days can join the middle. The maximum reaches 265 days. The calendar-year convention would have cut this long stretch into two pieces. [E71]

The following table asks a deliberately severe question. Could a period without a counted day reach 180 consecutive days? Each station has sixteen chances to answer.

| Station | Forced | Unresolved | Excluded |
|---|---:|---:|---:|
| Agadez | 13 | 1 | 2 |
| Maradi aéroport | 12 | 2 | 2 |
| N’Guigmi | 13 | 2 | 1 |
| Niamey | 5 | 6 | 5 |
| All windows | 43 | 11 | 10 |

For this question the monthly counts have much greater resolving power. Forty-three windows force at least 180 days, and ten exclude it. Moving the threshold to 240 days leaves seven forced, twenty unresolved and 37 excluded. This is a useful distinction for services that have to bridge a long off-season. It says very little about short interruptions during germination. The two uses call for different observation budgets.

Suppose a young planting requires an assumed 25 litres a day from a store until it is self-sufficient. If there can be no new deposit during the interval, surviving 180 days takes 4,500 litres for that planting alone. A 4,000-litre reserve cannot do it even if full at the beginning, with zero other demands, leakage or evaporation. A 5,000-litre reserve covers 200 such days on paper. That still fails the 212-day lower bound in the Agadez example. The latter amounts to at least 5,300 litres under the assumed duty. The 265-day upper endpoint corresponds to 6,625 litres.

Those quantities test a necessary condition. A day on which a tenth of a millimetre enters a rain register may bring far less than one day's use to a roof and will rarely refill a tank. Passing the dry-gap test can coexist with failing the monthly volume replay. A manager should retain the more restrictive evidence and check the full sequence at daily resolution before putting living assets at risk.

## What to purchase with the next monitoring grant

An office might buy more years of annual data, a second monthly gauge, a logger at the roof, or measurements of water that actually reaches the root zone. Start by asking which decision changes at the two endpoints.

For a nursery that suspends sowing after an interruption of fourteen days, the 2022 Niamey interval of ten to 46 days spans the action threshold. Ask for dated observations and the actual sowing date. A full daily series for the station would settle the meteorological count at the station once definitions were fixed. It might still leave a question about the distance to the nursery. A simple record of the nursery's receipts, use, missed requests and overflow would test the service more directly.

For the fictional Agadez planting with a full 5,000-litre reserve and a 25-litre daily obligation, both ends of the 2008–09 interval fail the 200-day test. First verify the months with absent counts. If they really were empty, a finer arrangement of the September and May dates cannot rescue that particular design. Reduce the assumed duty only with biological evidence or arrange another source that has its own dependable operating record.

A seasonal warning can then be paired with the measurement programme in chapter 14. Record the date, place, instrument status, depth, whether the reading was absent or zero, the start and end of any missing interval, and which definition supplied the count. Record soil water, crop or tree condition and actual access alongside it. Keep the failed plot in the sample after it fails. Otherwise the driest interruption can remove its own evidence.

## Reproduce and challenge the bounds

The dry-gap download reports the window, total calendar days, counted days, credited depth and both endpoints. The browser computes the same bounds from the publication's monthly inputs. The test suite independently enumerates every placement of rain days on a small calendar with months of two, three, four and three days. Its 4,096 possible day strings yield 240 different vectors of monthly counts. Grouping by those counts and taking the minimum and maximum observed longest run checks both formulas against every small example, including all-dry and all-wet months.

On the actual windows a second check constructs a calendar attaining each lower bound and tests each possible boundary for the upper bound. These checks can detect a wrong formula or an indexing error. They cannot repair missing observations. The central lesson for a field proposal is that an honest interval can sometimes decide a question. When it does not, it can still identify which records would be worth finding.
