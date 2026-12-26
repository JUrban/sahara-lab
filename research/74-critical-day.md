# When the hottest day and the weakest flow coincide

Two utility managers offer exactly the same annual treated volume. The first can deliver throughout the month in which trees need water most. The second can offer half its ordinary flow in that month. Would a committee looking at last year's annual statistics even know to ask which manager it was talking to?

## Follow the rate through the supply chain

Chapter 73 counted stations that could meet an assumed annual volume in Egypt. This experiment asks what would happen if a project had to operate without drawing down a buffer on a difficult day. The inputs are still the annual groups in the Egyptian bulletin. The peak and shortfall are stipulated stresses. There is no daily flow series hidden in the source. [E98]

Consider four quantities that often appear in separate reports. The operator estimates what share is available to this project after existing obligations. The pipeline operator estimates what share of that allocation arrives. The grower estimates how high peak gross demand rises relative to the year-round daily mean. A service log gives the source's flow on the critical day relative to its own daily mean. State where each fraction is measured so that losses are counted once.

For a proposed area, multiply hectares by annual gross demand per hectare and the peak multiplier. Divide by the available fraction, the delivery fraction and the dry-period flow fraction. The result is the threshold for annual source output that would support that particular day under those assumptions. The conversion from an annual volume to a mean daily rate cancels because both sides use the same period. If the daily figure on one side covers only irrigation days and the other covers all days, the cancellation is invalid.

| Step for a 25 ha grove | Annual equivalent in million m³ | Interpretation |
| --- | --- | --- |
| Annual gross demand | 0.375 | Project boundary |
| Peak 1.5 times daily mean | 0.5625 | Demand rate |
| Delivery of three quarters | 0.750 | Rate before conveyance |
| Source at half normal flow | 1.500 | Allocation at normal flow |
| One tenth available | 15.000 | Full station output at normal flow |

Using an illustrative 365-day year, the grove asks for about 1,027 cubic metres on an average day and 1,541 on a peak day. A station with 15 million cubic metres a year averages about 41,096 per day. Half the flow, a tenth allocated, then three quarters delivered gives about 1,541. Any additional uncounted loss makes this exact match fail. Equality leaves no design margin.

## The same register under three supply assumptions

The values below come from the individual group arithmetic described in Chapter 73. The source classes are successive filters on the population. All rows use a 25 ha requirement, the higher woodland rate and an assumed 10% allocation.

| Treatment categories counted | Average rate | Higher demand | Higher demand with losses and weak flow |
| --- | --- | --- | --- |
| All printed classes | 48 to 443 | 34 to 365 | 16 to 162 |
| Secondary and tertiary | 45 to 424 | 32 to 354 | 14 to 157 |
| Tertiary alone | 19 to 43 | 16 to 39 | 7 to 21 |

The first change raises demand at the critical time. The second reduces both delivery efficiency and critical source flow. Under the broadest filter, those last two adjustments remove 203 stations from the mathematical upper limit. No station has been observed to close. The question being asked of the same annual observations has changed. Testing an outlet under the broad filter does not signify that its water is suitable. A proposed use must meet its own quality and regulatory requirements.

### How often is the bad day shared?

An annual table cannot identify whether the lowest outlet flow occurred during the period of highest demand. Treating them as coincident can reveal fragility. It can also overstate the difficulty if maintenance is always scheduled in a cool period. The most useful next data are timestamped, matched measurements. Compare the hours when the utility was allowed to release water and able to do so with those when the receiving service actually needed it.

Suppose a station with 10 million cubic metres of annual output has the same 10% allocation and 75% delivery. It supplies about 2,055 cubic metres per ordinary day under the uniform assumption. At half flow this falls to 1,027. Against the peak request the shortfall is about 514 a day. Seven such days consume about 3,596 cubic metres of usable initial storage, ignoring all storage losses. If the flow returns to normal while demand stays high, the daily surplus is about 514 and it takes another seven days to recover.

Interrupt the recovery on its fourth day and the next shortfall begins with only three days of recovered volume. The tank size needed for an isolated event can therefore be inadequate even if the second event is no worse than the first. Chapter 36 provides a full calendar method. The annual threshold above is deliberately a screen for an unbuffered day. Storage, a backup source or an interruptible planting changes the problem and its price.

### Move the target before buying another pump

Take the same 10-million station on the assumed difficult day and solve for area instead. At the stated demand rate and peak factor its 1,027 cubic metres per day support the equivalent of about 16.67 hectares. Reducing the permanently irrigated area from 25 to 15 would leave a physical cushion in this particular calculation. A larger area might still offer seasonal use if it can be withdrawn from service without creating a future obligation to keep perennial vegetation alive.

An equally credible response is to improve the delivery route. The difference between 75% and 100% delivery is a theoretical bound on what fixing all losses in that segment could accomplish. It could increase the 16.67 ha rate ceiling to about 22.22 ha. Even a perfect route would miss 25. A project that promises to close the whole gap by lining channels should explain where the additional water would come from and what existing beneficiaries of seepage would lose.

## A reproducible set of 1,152 questions

The interactive page changes seven assumptions. Each combination is also in the downloadable CSV. Four areas, four available shares, three class filters, two delivery factors, three gross demand rates, two peak multipliers and two source-flow factors give 1,152 combinations. They are an enumeration. The share of these rows that pass a proposed target would be determined by the choices of values and would have no direct probability interpretation.

- Areas are 5, 15, 25 and 40.5 hectares. The last matches the town illustration after the illustrative reserve. The reserve is not deducted again from these four demands.
- Available fractions are 5%, 10%, 20% and 50%. The largest tests a generous assumption. Zero available water would immediately rule out all positive areas without any division.
- The class filters are the three in the table. Delivery factors are full or 75%. Demand rates at the receiving boundary are 7,500, 15,000 and 22,500 cubic metres per hectare per year.
- The peak equals the ordinary rate or 1.5 times that rate. Critical supply equals the ordinary rate or half of it. The model assigns every station in a row the same conditions solely to make comparisons possible.

The calculation preserves printed tenths of a million cubic metres. The Python version works in rational numbers and the browser uses scaled whole-number comparisons. A tiny change in one rounded cell could move an integer count at a boundary. This sensitivity and the absence of individual daily records matter more than decimal places in an estimated footprint.

## A procurement test

Before committing to the design, ask the two managers for separate accounts of treated flow, legal availability, rejection for quality, pipeline interruption and the route to the intended plots. Specify who can certify the observations. Ask the users at the far end to keep their own record of missed service. A missing measurement belongs in a separate category from a day of zero delivery. A high-volume period lost to unsuitable quality may coincide with high demand.

Then ask for a smaller plan, one that buys more storage and one that reduces the permanent obligation. Price the same end service, including annual replacement and loss of alternative use. If the proposed benefit is comfortable waiting rather than timber, the comparison should include a maintained shelter. Chapter 78 shows why it is important to count the people waiting outside it.
