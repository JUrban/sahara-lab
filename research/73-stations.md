# How many towns could a national water total hide?

The question sounds easy. If a treatment system handles more than five billion cubic metres a year and a small woodland requires a few hundred thousand, there should be enough for hundreds of towns. There is a piece of missing information in that division. A town cannot put its roots in the national average.

## A bounded question about Egyptian stations

The Egyptian Central Agency for Public Mobilization and Statistics publishes an annual water and sanitation bulletin. For 2023/24 it reports 518 wastewater treatment stations handling a combined 5,607.5 million cubic metres. The count is of stations. A city can have several. The statistical year is part of the definition, even when a catalogue displays a later publication date. [E98] [E99]

A narrower question can be asked without a map of outlets. Within the published groups, how many individual stations could exceed a specified annual volume threshold? This is a question about information lost to aggregation. We will give an interval. An interval beginning above zero in the arithmetic supplies no assurance that any particular project has permission, a suitable water quality or a viable route to land.

Three decisions make this exercise reproducible. We use treated volumes in the source, excluding any extra collected quantity that did not appear in that column. We allow at most one hypothetical project per station. We keep the printed groups separate. Pooling two stations into a shared supply may be a good local decision. It would answer a different question about conveyance, cost and reliability.

## Reconstructing the population

Table 8 distinguishes two operators. Table 20 breaks the holding company's observations down by governorate and treatment class. Table 23 provides finer location detail for the New Urban Communities Authority. Keeping the city detail for the second authority gives a stronger constraint than collapsing both tables to national totals. The groups are therefore not equal geographical units. [E98]

| Operator and level | Number of stations | Treated million m³ | Place detail used |
| --- | --- | --- | --- |
| Holding company, primary | 50 | 228.3 | Governorate |
| Holding company, secondary | 398 | 4,442.7 | Governorate |
| Holding company, tertiary | 33 | 204.6 | Governorate |
| New communities, primary | 1 | 21.9 | City or reported locality |
| New communities, secondary | 12 | 149.9 | City or reported locality |
| New communities, tertiary | 24 | 560.1 | City or reported locality |

These six rows give 481 plus 37 stations and 4,875.6 plus 731.9 million cubic metres. The published national collected quantity is 6,282 million. Substituting it for the treated quantity adds 674.5 million cubic metres in the first step, before anyone has agreed to supply a project. No inference about the fate of that difference is necessary for excluding it here. [E98]

The CSV retained with the book contains 45 groups from Table 20 and 28 from Table 23. A group is one combination of place, operator and class with at least one station. One combination with three stations in North Sinai has a printed value of 0.0 million cubic metres. We retain all three stations and use the printed zero. The measured value may have been rounded. A zero in this calculation means that no positive amount can be allocated from that printed cell under the model. In particular it says nothing about whether an installation exists.

The English labels in the original include ‘binary’ and ‘triple’. We use the conventional terms secondary and tertiary for the corresponding categories, coded S and T. P stands for primary. The three filters in the website range from a count using every listed station to a count restricted to T. This is a way of seeing how much the result depends on the population examined. A class label cannot establish compliance for irrigation. Water quality and permitted use need their own evidence at the outlet, along the route and at the point of use.

## A threshold before a station count

Take 25 hectares and a gross annual rate of 15,000 cubic metres per hectare. This is the woodland scenario used elsewhere in the guide. It implies 375,000 cubic metres a year at the project boundary. Suppose, purely to expose the sensitivity, a tenth of each station's reported output could be made available after existing obligations. With full delivery, no peak adjustment and an even supply, the required station total is 3.75 million cubic metres per year.

Keep the gross rate fixed and ask for 50% more than the daily average in the most demanding period. The source would have to provide the equivalent of 5.625 million cubic metres a year at that constant rate. The whole year's volume has not grown by half. We have expressed the critical rate in familiar annual units to compare with the available table. The calculation assumes that the average source flow can be relied on in that period. Chapter 74 removes some of that comfort.

### A governorate without a plant list

For the holding company's secondary stations in Dakahlia the printed group is 54 stations with a combined 226.4 million cubic metres. At a 5.625 million threshold, forty stations could each be allocated exactly the threshold, leaving 1.4 million for the other fourteen. Forty-one would require 230.625 million. Forty is an upper bound. [E98]

How many have to qualify? The group average is approximately 4.19 million. An equal split would have all 54 fall short, so zero is a possible answer. It is also possible, without individual capacity data, for one station to hold most of the volume. There is no basis here for assigning each station its group's average and then labelling the resulting answer a census.

Now use a 3.75 million threshold. If all 54 stations fell strictly short of that threshold they would together handle less than 202.5 million. The reported total is higher. At least one must meet or exceed it in this arithmetic. All 54 could meet it. The gap between one and 54 is large because we have deliberately refrained from inventing individual plant shares.

### A general rule that can be audited

Let a group contain N stations and a printed volume V. With non-negative individual allocations, no individual upper capacities and a positive threshold Q, its largest possible qualifying count is the smaller of N and the whole number of times Q fits into V. Put exactly Q at each of those stations and distribute the remainder. If every station qualifies, some may receive more than Q.

The smallest count is one where V is at least N times Q and zero otherwise. For the zero case an equal split is enough to demonstrate the claim. For the one case a single unconstrained outlet could hold the entire total. This last construction can be physically implausible. It describes the limit of what can be deduced without more information. A verified capacity ceiling could force more of the volume into the remaining outlets. The threshold is inclusive. A station exactly at the threshold counts.

Add these minima and maxima across disjoint groups. Because the individual flow assignments within one group place no constraints on any other in this model, the extremes can be achieved simultaneously. The bounds are exact for the simplified problem with the printed amounts. They are not statistical confidence limits. No probability distribution has been assumed.

## Three answers to the same incomplete register

| Test for all 518 stations | Lower bound | Equal split within each group | Upper bound |
| --- | --- | --- | --- |
| Average, 3.75 million | 48 | 358 | 443 |
| Peak, 5.625 million | 34 | 123 | 365 |
| Stressed, 15 million | 16 | 46 | 162 |

The middle column is the result of an extra assumption. Its position inside the interval does not make it the most likely answer. The equal-split count falls by 235 stations between the first two rows. Many stations lie in groups whose average crosses the threshold. In an individual register some would already have been below the first threshold and some could remain above the second. The apparent precision of the middle column is a product of the imputation.

An instructive alternative is to repeat the upper calculation using the national total alone. At 5.625 million the volume would allow 996 complete units before imposing the station count. The national count then limits the result to all 518. Keeping the published grouping reduces that ceiling by 153. No new hydrological measurement has been added. We simply preserved a fact that the national division discarded.

## Which records are worth obtaining next?

Start with the groups that make the decision uncertain. A group containing one station contributes no ambiguity to this particular count. If the threshold and source volume are accepted, it either qualifies or it does not. A large group spanning both possibilities can be worth much more investigation. Ask the utility for individual totals, permit conditions, documented prior commitments, design capacity and an account of any changes during the year. Annual values split by station would remove one layer of uncertainty. They would still leave the critical hour unanswered.

A sensible finance committee might be considering only three candidate settlements. For that decision, asking for three discharge histories and three route assessments will probably yield more than reconstructing the national register. A different committee seeking to choose among regions could use the grouped bounds to identify where a more detailed survey has a chance to change the shortlist.

The question of access needs a separate map. Treatment can improve water already used by someone else. It can reduce a pollution burden and alter a return flow at the same time. A treated volume must survive both a quality check and a claim check. If every outlet in the table has prior obligations covering its entire flow, the number of immediately available woodland sites could still be zero.
