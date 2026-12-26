# How much rain fell here?

In 2024 Morocco recorded a sixth consecutive year of drought. At Tagounite, near the desert edge in Zagora province, the national meteorological service reports 170 mm of rain in twenty-four hours that September. Anyone deciding how to restore an oasis needs to be able to work with both observations at once. [M22]

## A rainstorm in three accounts

Start with a seemingly easy assignment. A cooperative wants to use occasional storm runoff to support a new strip of date palms. Someone has photographed water standing between the dunes. How big was the storm, how often might it recur and how much of that water could actually reach the palms?

The Associated Press reported more than 100 mm in a day at Tagounite. A subsequent NASA article puts news reports alongside estimates from the Integrated Multi-satellitE Retrievals for GPM, generally known as IMERG. It summarises the Tagounite figure as 100 mm and describes roughly 32 to 100 mm over the Atlas Mountains on 5–8 September. The Moroccan annual climate report describes the extreme event on 6–9 September and gives that more specific 170 mm figure for a 24-hour accumulation at Tagounite. The press account is compatible with the national report. A lower bound can turn into a deceptively exact number in just one retelling. [M23] [M24] [M22]

It would be equally easy to report that the satellite missed 70 mm. The Atlas range is a region, the days used for the two descriptions differ, and the upper end of a regional summary need never have been the satellite value at the station. To estimate that error one would need the instrument coordinates, the starting and ending times and the corresponding grid estimates. To use it for a catchment one would need the rest of the storm as well.

The same Moroccan report gives a national precipitation deficit of 24.7% for 2024 and a much larger deficit, about 47%, for the 2023–24 agricultural water year. Those periods start and finish in different months. Neither number describes the water balance of the Tagounite grove. A national emergency and a local flood can figure together in a single budget when a dry year raises the cost of planting and a storm destroys the intake that would supply the trees. [M22]

### A map drawn backwards from the outlet

Before looking up a rainfall average, mark where a drop has to land to reach the proposed work. A roof supplies itself with an easily drawn outline. The field below a road may receive most of its runoff from a culvert kilometres away. A wadi entering a broad fan may split, lose water into its bed or cross a boundary that appears closed on an elevation grid. A grove could receive direct rain, floodwater and groundwater supplied in different seasons from different places.

Draw at least three outlines. The first encloses the planted area. The second follows the land draining to the proposed collection point, allowing for roads, berms, breaches and routes that open only at high flow. The third encloses the people, fields, crossings and water points downstream that would feel a change. The last outline will rarely follow an elevation contour. Walk the disputed connections with people who saw water move during a large storm. Map alternative routes when two accounts differ.

Once the outlines exist, the question about rain begins to separate into measurable parts.

| Decision | Useful quantity | Often needed alongside it |
|---|---|---|
| Buy seedlings | Probability of a usable start followed by sustained moisture | Soil profile and replacement stock |
| Size a water reserve | Largest cumulative deficit across a sequence | Demand and refill timing |
| Compare two intakes | Rain above each intake by storm | Observed losses along the flow path |
| Protect a crossing | Short bursts and upstream storm coverage | Flood marks and travel times |
| Estimate dependability | Years with enough delivered water | Missing years and failed structures |

For a planting decision a quiet fortnight after the first rain can be the most important observation of the year. For a crossing it could be the hardest ten minutes of the entire record. A single annual rainfall layer serves both projects mainly by telling us where to start looking.

## What a gauge actually collects

A gauge samples the rain entering a small opening. The water that should have gone in can be deflected by airflow at the rim. A blocked funnel can hold a storm until someone cleans it. In a tipping bucket, a calibrated volume triggers a tip and a pulse in the logger. During intense rain, some water can pass during the movement and be missed. A calibration at a slow drip can therefore be excellent while the instrument undercounts the burst that matters. Laboratory work described at a WMO and Japan Meteorological Agency workshop illustrates this rate dependence. [M25]

Choose an imaginary bucket recording 0.2 mm per tip. One tip during a five-minute period corresponds to 2.4 mm per hour if expressed as a rate. One tip in one minute corresponds to 12 mm per hour. Suppose a trace of rain almost fills the bucket before midnight and the next drop tips it after midnight. The file assigns 0.2 mm to the new day even if nearly all that water arrived yesterday. Summing the tips over the event largely resolves this timing problem. A second storm that overwhelms the mechanism can leave a bias in the total too.

A manual collector can provide an inexpensive independent total during a logger failure. Put it nearby, record the actual time it was read and keep the two originals. Check the calibration across flows, compare clocks after each visit, log obstructions and take a dated photograph of the surroundings. A windbreak planted as part of the project could alter the catch of the very gauge used to demonstrate increased rainfall. Move the gauge without an overlap and the change may be impossible to disentangle later.

### The minus sign in the Niamey archive

The AMMA-CATCH observatory offers an instructive case. Its long-term Niger catalogue describes five-minute measurements from thirty recording gauges around Niamey, beginning in 1990, with roughly 25 km spacing. Even in this valuable network an isolated shower can pass between instruments. A reader also needs an unusual instruction in the data description. Negative entries indicate missing data. Apart from the special missing flag of −9999.9, a negative entry can encode a bucket estimate for an entire gap, repeated at each time step. [M26]

For illustration, suppose twelve consecutive five-minute entries carry the same estimated value of −8 for a documented hour-long gap. A script taking absolute values and summing will invent 96 mm. One dropping all negative values and then summing everything else can quietly turn that hour into a dry one. Evenly inserting 8 divided by twelve in every interval conserves the volume while inventing a gentle hour. A ten-minute downpour is equally compatible with the total.

Keep the gap as an interval with an estimated 8 mm and an unknown distribution. Use it once in a seasonal total if its quality is adequate. If it crosses a daily boundary, retain the uncertainty in both days. For a five-minute extreme the largest interval in the gap is at least 8 divided by 12 and at most 8 mm, assuming exact volume and nonnegative rain. Those limits alone span a factor of twelve. The original observer may be able to narrow them. The catalogue describes this particular archive. Importing the same rule into a different network without checking its documentation could do as much damage as ignoring it here.

## What a half-hourly satellite field contains

IMERG combines observations from several satellites. Passive microwave instruments provide information related to the water and ice in clouds. They cross a given location intermittently. The processing brings estimates to a common basis, uses the movement of precipitation systems between observations and incorporates infrared information. Version 07 supplies half-hourly grids at 0.1 degree spacing. A value every thirty minutes does not guarantee a microwave sensor looked at that exact parcel of land every thirty minutes. A storm could form and decay between especially useful observations. [M27]

The units deserve a deliberate pause. NASA distributes rates and accumulations in different products and formats. Suppose three consecutive half-hour slots in a rate field are 0, 18 and 6 mm per hour. Their depth is 0.5 times the sum, or 12 mm. If a different file gives 0, 9 and 3 mm as already accumulated depths, the answer remains 12. Applying the half-hour multiplier twice loses half the storm. Check any scale factors and missing flags too. Store the raw field name and units next to the converted values. [M28]

IMERG also has different release stages. The Early and Late estimates serve users who cannot wait for the full retrospective processing. In version 07 the Late product includes a climatological adjustment tied to the Final run. Final uses month-specific adjustment incorporating gauge information. Additional satellite observations can also become available. A retrospective test using Final to reconstruct what an operator could have known at the time will flatter a warning procedure if later data or corrections mattered. Archive the version actually available when the decision was made. [M29]

### The storm inside a square

Near 30° north, a tenth of a degree is about 11.1 km north to south and 9.6 km east to west. The area is about 107 km². Half the spacing in each direction gives roughly 27 km². A hectare is 0.01 km². Dividing a grid into smaller pixels for a prettier overlay leaves the original evidence unchanged.

Suppose a 60 mm storm covers a 5 km² patch entirely within that larger cell, with no other rain. An instrument reporting the exact area mean would report only 2.8 mm. The volume inside the storm is 300,000 m³. The same total volume spread evenly across the cell would satisfy the grid measurement just as well. A gauge under the core and one outside could differ by 60 mm without either malfunctioning.

For a 2 km² source area feeding an intake, suppose the storm covers it completely in one reconstruction and misses it entirely in another. Gross rainfall on that area ranges from zero to 120,000 m³. Assigning the cell mean gives roughly 5,600 m³. Even an exact cell average has failed to decide whether the intake saw anything. Real satellite retrievals add errors in amount and location, and a sensor's effective footprint need not coincide with the grid square. The example is the optimistic case in which the only thing lost is detail inside the cell.

## When two daily archives agree by construction

CHIRPS version 3 from the Climate Hazards Center combines a rainfall climatology, geostationary infrared observations and station data. Its land grid has 0.05 degree spacing and the archive extends back to 1981. Much of the underlying estimation is done at monthly and approximately five-day intervals, the latter called pentads. The preliminary release incorporates rapidly reported observations and is issued after the pentad ends. These timing details matter if a planting decision must be made on the first wet afternoon. [M30]

There are two daily forms of the final data. The variant labelled rnl uses a reanalysis called ERA5 to allocate a pentad total between days. The variant labelled sat uses IMERG Late version 07. The 2026 methods paper describes the ERA5-based daily series from 1981 and the IMERG-based series from 2001. For each, the daily shares in the source are applied to the same CHIRPS pentad amount. Where that source gives a zero total and CHIRPS gives rain, the paper describes an even allocation. The centre also warns that the local observation window is unknown for many contributing stations. A date is a consistent label with limitations for exact storm timing. [M30] [M31]

### Make five days of weather three ways

Take a five-day CHIRPS total of 30 mm. Give IMERG Late a total of 20 mm, all on day two. Give ERA5 a total of 15 mm split 3, 6, 3, 3, 0. Then try a case in which the allocation source detected nothing at all. Applying the published rule yields the following daily depths in mm.

| Day | Using IMERG shares | Using ERA5 shares | Zero source fallback |
|---|---|---|---|
| First | 0 | 6 | 6 |
| Second | 30 | 12 | 6 |
| Third | 0 | 6 | 6 |
| Fourth | 0 | 6 | 6 |
| Fifth | 0 | 0 | 6 |
| Total | 30 | 30 | 30 |

All three can agree perfectly with an observer who only knows the five-day total. A rule looking for one day with at least 15 mm would trigger only in the first column. A requirement for three consecutive days with at least 5 mm each would reject that same column. The last column has the greatest number of wet days despite coming from the case in which the allocation source saw the fewest. These are deliberately artificial inputs showing a property of the method. They say nothing about how often the fallback occurs at any particular station.

Suppose a runoff model also discards the first 8 mm of each day's rain as initial losses and routes half the remainder. The first column produces 11 mm of runoff, the second 2 mm and the last none. For 50 hectares those become 5,500 m³, 1,000 m³ and zero. The simple rule is itself questionable, since soil wetness carries across midnight and intensity matters. That is the point of trying it before trusting a model with more parameters. An apparently well-supported five-day volume can still leave the project's main output unconstrained.

Compare CHIRPS sat with IMERG Late for timing and part of the agreement is inherited. The same applies to CHIRPS rnl and ERA5. Averaging all four daily estimates gives the two allocation sources more votes without acquiring four independent witnesses. A nearby gauge can also have contributed to a blended product. Ask which stations were shared before calling a check independent. Where that cannot be established, report agreement with the local record and reserve a stronger claim for an unused network or a later trial.

## Four tests of which product to trust

### South of the Atlas

M. Rachdane and colleagues compared six products with observations from 33 gauges in Morocco from September 2000 through August 2020. They examined both station pixels and basin averages, at daily, monthly and annual scales. For event detection the GPM Final product led below 40 mm per day. At 40 mm and above the near-real-time Early and Late products did better. Even the leading products missed many events. CHIRPS and PERSIANN-CCS-CDR performed satisfactorily on the monthly and annual comparisons. The study used CHIRPS version 2. [M32]

Detection and estimation can reward different behaviour. A broad wet footprint may cover the right station on a day when the actual core was small. It can score a hit there and produce a serious false alarm at the next station. A product that smooths one large peak but gets a monthly basin volume right may be preferable for seasonal accounting and dangerous for identifying the road crossing to close. The 40 mm division summarises the study's findings. It is no physical boundary at which a new user should automatically switch algorithms.

There is newer evidence for CHIRPS itself. The version 3 paper uses monthly observations from 23 stations over 1982–2022 in Morocco's Tensift basin to compare monthly and annual behaviour. The authors report an improved representation of variability, discuss independent station information and account for the difficulty that the gridded estimates include a correction for gauges collecting too little. Comparing corrected and uncorrected series without documenting the difference can give the appearance of a wet bias. This test strengthens the case for reevaluating seasonal estimates. It leaves the short storm at Tagounite an open question. [M31]

### Desert stations in Algeria

H. Babaousmail and colleagues compared CHIRPS and CMORPH against twenty Algerian gauges across five climate classes for 1998–2016. The daily correlations were weak and the products overestimated amounts especially in the hot and cold desert classes. Agreement improved at monthly and annual scales. The small number of stations relative to the range of landscapes is itself informative. Twenty stations across five groups would average only four per group if evenly divided. An apparent national ranking can rest on very few sites resembling a particular oasis. [M33]

To transfer this result, sort candidate validation stations by elevation, slope exposure, distance to the sea, season of rain and surrounding surface. Repeat the score with one station removed at a time. If the ranking for desert sites reverses when the station closest to the mountains is withheld, say so. A uniform national correction for daily rainfall would conceal the uncertainty that matters most at the edge of the network.

### A missing day in Egypt

Mohamed Salem Nashwan and colleagues evaluated three products in Egypt from March 2014 to May 2018. Figure 11 of their paper is worth reading before adopting a long daily series for flood work. On 5 November 2015 a damaging flash flood hit northern Egypt. The authors compared rainfall fields against seven nearby stations and report that CHIRPS missed the event. IMERG and GSMaP captured a similar spatial pattern, with GSMaP closer to the available observations in that comparison. They explicitly recognised the lack of a dense ground network for judging the full field. [M34]

The products here were CHIRPS 2, IMERG Final 5 and gauge-adjusted GSMaP 7. It would be useful to replay this date with the current versions, preserving both old and new files. A retrospective improvement would tell us about a revised archive. It would say little by itself about what warning was possible that morning. One failure still belongs in a test collection because an event that disappears entirely can leave no trace in a list of storms selected from the failed product itself.

### Across an independent network

Denis Macharia and colleagues compared four products against six years of data from 596 Trans-African Hydrometeorological Observatory stations. Across the network the reported daily mean bias for CHIRPS was about 0.5 mm, or 15.5%, whereas the gauge-adjusted GSMaP value was about 0.02 mm, or 0.7%. Regional and temporal results varied. Applying a blanket daily subtraction of 0.5 mm to a dry Saharan location would be indefensible. Even the presence of hundreds of stations across Africa says little about the number on either side of a specific ridge. [M35]

These studies suggest an order of work. Identify events from sources outside the product under test. Preserve versions and times. Evaluate each product at the scale at which it will influence a decision. Check for local errors in places of similar terrain and season. Spend money on a new observation where disagreement changes a choice, especially where every product may share the same blind spot.

## Can the rainfall estimate catch the days that matter?

Imagine 1,000 days with complete independent gauge records, of which ten exceed a locally important threshold. The satellite identifies eight of those ten but adds 22 false alarms. Another product flags only four days, all of them real events. A third strategy simply assumes there is never an event.

| Score | Broad alerts | Cautious alerts | Never alert |
|---|---|---|---|
| Events caught | 8 of 10 | 4 of 10 | 0 of 10 |
| False alerts | 22 of 30 | 0 of 4 | No alerts |
| All days correct | 97.6% | 99.4% | 99% |
| Critical success index | 25% | 40% | 0% |

The last row divides hits by hits plus misses plus false alarms, often called the critical success index. Even this more useful measure leaves out the consequences. If a missed opportunity to operate a temporary intake costs $2,000 and dispatching a crew in vain costs $100, the broad alerts lose $6,200 over the exercise. The cautious alerts lose $12,000 and the permanent all-clear loses $20,000. The first two alternatives tie when the cost of a miss is 5.5 times the cost of a false alarm. Keep this financial example for recoverable operating choices. A flood threatening lives requires the responsible warning service and a separate safety assessment.

Check the timing just as hard. If all eight hits arrive twelve hours after the intake would have needed to open, there are no usable hits at all. For a retrospective archive, calculate how the score changes when allowing a neighbouring day. A sharp improvement suggests an issue worth tracing to midnight, gauge reading time or motion of the storm. It gives no permission to pick the most favourable day after the fact for an operational score.

### An onset date has a cost

In ten villages near Niamey, a 2004–2009 field survey of pearl millet sowing found that 73% of 1,551 cases were sown during or just after a two-day wet spell with at least 10 mm. Some villages also sowed without concurrent or preceding rain. The figure describes decisions in particular communities facing the risks of planting too early and waiting too long. It is useful evidence for which weather patterns to test. It cannot supply a universal sowing instruction. [M36]

For a local evaluation, reconstruct the first two-day accumulation of 10 mm after the agreed earliest planting date. Count how often it was followed in the next twenty days by a run of seven days with less than 1 mm each. Also try other lengths, inspect soil wetness and compare with observed emergence and replanting. Label this later dry run a retrospective failure indicator. It cannot be included in the information supposedly available on planting day unless it comes from a forecast issued then.

A tiny example exposes the trap. A shower gives 12 mm across days one and two, followed by eleven dry days. A second start on days fourteen and fifteen gives 14 mm followed by regular showers. An algorithm searching for a start with no long dry spell ahead chooses the second date every time. To the person standing in the first wet field the future sequence is still hidden. Compare alternatives such as splitting seed between dates or preserving a replanting reserve using forecasts as they were issued and with the price of late maturation included.

According to RECA Niger's summary of the multidisciplinary working group's bulletin, by 20 June 2026 the seasonal cumulative rain was above the previous year's value at 76% of monitored stations, yet above the 1991–2020 normal at only 41%. Ten-day amounts had ranged from 1.5 mm at Tanout Brigade to 136 mm at Kolo. The same bulletin describes continuing sowing and crops at different stages. An operator reading only that conditions improved at three quarters of stations might infer a widespread surplus. Changing the reference year changes the story before a single additional raindrop falls. [M37]

## What counts as recovery from drought?

A gridded record beginning in 1981 starts in an especially consequential period for the Sahel. Sharon Nicholson, Andreas Fink and Chris Funk used 602 gauge records to construct a history extending from 1854 through 2014. Their analysis points to a major change around 1968, incomplete recovery from the droughts of the 1970s and 1980s by the end of their study, and stronger recovery in the east than the west. They separately examined different phases of the West African rainy season. The span of the reconstruction does not imply that all 602 gauges operated throughout it. [M38]

One can illustrate the reference problem with three hypothetical thirty-year means. Suppose an early period receives 500 mm, a dry period 360 mm and a more recent period 420 mm. From the dry period forward there is a gain of 17%. Relative to the early period a deficit of 16% remains. Now suppose the early 500 mm fell in fifty wet days and the recent 420 in thirty. The average wet day has intensified from 10 to 14 mm. A rising annual trend, an incomplete recovery and stronger individual rainfall can all be true of the same place.

G. Panthou and colleagues compared regional daily data with a much smaller area in Niger where five-minute observations were available. Their study reports increases in annual maximum intensities averaging about 2% to 6% per decade since 1990 for durations between five minutes and an hour in that local record. The subdaily analysis covered 27 years. Extending those fitted rates into the coming fifty years or moving them to southern Morocco would go well beyond the evidence. [M39]

A separate satellite analysis by Christopher Taylor and colleagues found a tripling in the frequency of extreme Sahelian storms in 35 years of observations from 1982. They characterised large organised storm systems using their cold cloud properties and checked relationships with rain gauges and precipitation radar. The frequency of intense systems was only weakly related to the longer recovery in total rainfall. Counting particular storm systems is a different operation from finding each gauge's wettest hour. One large system can affect many gauges while missing a particular small catchment entirely. [M40]

### A reserve that fails on the same average

Suppose the dependable source for a nursery is a store with a capacity of 1,000 m³, full at the outset. Annual demand is 800 m³. Compare two four-year sequences of water delivered from runoff after losses. Let inflow arrive before the year's demand and spill everything above capacity. Both sequences deliver an average of 900 m³ a year. Ignore evaporation and conveyance after storage to make this test favourable.

| Year | Steady inflow | Variable inflow | Shortage in variable case |
|---|---|---|---|
| First | 900 | 1,600 | 0 |
| Second | 900 | 200 | 400 |
| Third | 900 | 200 | 600 |
| Fourth | 900 | 1,600 | 0 |

The steady case meets every demand. In the variable case the first surplus spills, leaving 200 in storage after use. The next year has only 400 available and the year after only 200. Delivered supply exceeds demand in the four-year average while a total of 1,000 m³ goes unmet. With these timings, surviving the first three demands requires a full capacity of at least 2,000 m³ after the first refill. Empty initial storage or evaporation makes the test harder.

If simulations shuffle years independently, they may break up the very clusters of dry years that matter most. Start with the original sequence, work through each possible start year where enough subsequent data exist and report the worst observed block. Resample whole seasons or multi-year blocks as a sensitivity test and compare results across block lengths. A short archive has very few independent long droughts to draw from. Add a deliberate failure of the largest refill and make the response explicit, such as a smaller nursery or an alternative source already under agreement.

## What happened in the crucial half hour?

Consider 36 mm falling in thirty minutes centred on noon, uniformly for simplicity. The true maximum half-hour intensity is 72 mm per hour. The fixed slots ending at noon and half past noon each contain 18 mm. The largest recorded half-hour rate is then only 36 mm per hour. For the same reason a storm spanning the usual daily observation time can set no daily record at all while breaking a rolling twenty-four-hour record. The hydrological literature reviews the dependence of these errors on the ratio of sampling interval to duration of interest. No average correction can restore the timing of an individual missing burst. [M41]

Now put the same 36 mm over twelve hours instead. In a crude soil test suppose that once rain starts the surface can accept 6 mm per hour, with no initial storage or change through time. The slow storm at 3 mm per hour produces no excess. The half-hour storm leaves 33 mm in excess of the assumed infiltration capacity. Over 10 hectares that is 3,300 m³ before storage in depressions, reinfiltration or losses along channels. A uniform daily rate of 1.5 mm per hour would miss this excess entirely.

Actual infiltration can start high, collapse under crusting, recover through cracks or be reduced by a wet profile. Repeat the test on contrasting surfaces and after different antecedent weather. If a proposed device works only when the soil accepts exactly 6 mm per hour, another decimal place on the catchment rainfall mean will add little confidence.

### Frequency depends on how much ground must be wet

An intensity–duration–frequency curve relates a rainfall rate to a chosen duration and likelihood of exceedance. A further dimension is the area over which the depth must average that much. In southwestern Niger, Panthou and colleagues used the recording network to study annual maxima for durations from one to twenty-four hours and scales from a point to 2,500 km². Their method treated temporal scaling and reduction with area separately. It is an unusually useful local precedent for asking both questions together. The published range does not include five-minute design values. [M42]

A simple calculation shows why the order of operations matters. Take two equal halves of a catchment. In storm A the western half gets 80 mm and the eastern half gets 10. In storm B the halves reverse. Both basin means are 45 mm. Take the maximum from each half first, then average, and the fictional basin maximum becomes 80 mm. That invented storm is 78% larger than either observed basin mean. Preserve the original dates and times when moving from a rainfall map to a distribution of basin extremes.

For annual extremes an event with a constant 1% chance of being exceeded each year is often called a hundred-year event. With independent years the probability of one or more exceedances over a thirty-year project is one minus 0.99 raised to the thirtieth power, about 26%. Conversely there is about a 74% chance that a thirty-year record will contain no such exceedance. A short record that never flooded does little to establish safety. If annual probabilities change, multiply the different annual probabilities of no exceedance before subtracting from one, and reconsider independence where events cluster.

## Derna and two very different reconstructions

The September 2023 flood in Derna, Libya, demonstrates how much can remain uncertain even after a disaster receives international attention. Libya's National Meteorological Centre reported 414.1 mm at Al-Bayda from 8 in the morning on 10 September to 8 the next morning, as relayed by the World Meteorological Organization. That station lay outside the Wadi Derna basin. It provides powerful evidence about what the storm could do in the region. Assigning it to every square kilometre draining to the city would be an extraordinary assumption. [M43] [M44] [M45]

Two research teams published reconstructions in 2025. Moshe Armon, Yuval Shmilovitz and Elad Dente report calibrated daily precipitation inside the catchment below roughly 200 mm. Their estimates for daily rainfall using a method based on the distribution of ordinary events as well as extremes gave maximum return periods below eighty years. They simulated a flood volume at the upstream dam of around 39 million m³, spanning 31 to 55 million in their reported range, and a peak around 1,400 m³ per second at the upstream dam site. Part of their calibration used the estimated collapse time and upstream storage capacity. [M44]

Ayman Mokhtar Nemnem and colleagues analysed six series in the basin covering 8–13 September. They report cumulative rainfall of 308 to 432 mm with a mean of 350 mm across the six locations. They extrapolate a published frequency relationship at Derna to infer a return period exceeding a thousand years for the storm precipitation. Their hydrological simulation produced a basin runoff volume of 160 million m³ and a peak of 4,000 m³ per second at Bu Mansour before failure. The team compared precipitation products at a station at Roaya-Sirte, well away from the basin. Agreement there cannot establish accuracy in the headwaters. [M45]

| Question | Armon and colleagues | Nemnem and colleagues |
|---|---|---|
| Rain quantity quoted here | Daily values inside catchment | Cumulative depths at six locations |
| Frequency approach | Local daily extreme estimates by pixel | Extrapolated published frequency fit |
| Simulated volume | 39 million m³ at upstream dam | 160 million m³ across watershed |
| Simulated upstream peak | About 1,400 m³ per second | About 4,000 m³ per second |

Nemnem and colleagues also describe 350 mm within 24 hours, although they discuss cumulative amounts over a longer data window. Much of the rain could have fallen in one day. Recover the hourly series and agree on the 24-hour cutoffs before comparing totals. Avoid averaging the two recurrence intervals. They refer to quantities whose spatial and temporal definitions must first be matched. A third trap is to regard a simulated agreement on timing as independent validation if that timing helped set the parameters. Resampling six rainfall series can describe their spread but cannot detect a common bias in the product that generated them.

### A volume check before judging the models

Armon's upstream hydrograph covers 453 km² out of a basin of 575 km². Dividing 39 million m³ by 453 million m² gives a runoff depth of about 86 mm. Nemnem's 160 million m³ divided by a 560 km² watershed gives 286 mm. The ratio falls from 4.10 for the raw volumes to 3.32 for the equivalent depths. The two domains still represent different parts of the drainage system. [M44] [M45]

The Nemnem study delineates about 560 km². For a scale check only, suppose its six-location average of 350 mm represented that whole area. Rainfall volume would be 196 million m³. A simulated 160 million m³ leaving as runoff corresponds to about 82% of that gross volume, leaving the equivalent of roughly 64 mm for all other terms combined. A 50 mm change in the basin average alone would change the incoming volume by 28 million m³. Neither station precision to a tenth of a millimetre nor the number of digits in the model output resolves this uncertainty. [M45]

An independent comparison would request the same basin mask, storm start and end times, pre-storm soil and reservoir states, water entering each reservoir before failure, downstream contributions and the times at which the volumes are evaluated. Run each rainfall field through the other team's loss and routing assumptions. Where that is impossible, calculate mass balances for common subcatchments and check timing against reports withheld from calibration. Volume passing the upstream site and runoff generated across the whole watershed need separate labels. Without those steps, treating the headline fourfold difference as error in rainfall alone is unjustified.

There is a substantive point of agreement. Both investigations identify a major destructive role for dam failure even while differing over how extreme the incoming water was. That is reason enough to consider the consequences of failure independently of the preferred return period. For a restoration scheme, the relevant lesson begins with cumulative storage across the catchment, downstream exposure and who has responsibility when several small works fill together. These reconstructions cannot provide a spillway dimension for another valley. [M44] [M45]

## Design for less rain and a harder test on wet days

The IPCC's African assessment projects a decrease in mean annual precipitation over North Africa at global warming levels of 2°C and above with high confidence, especially toward the northwest. In West Africa it discusses both intensification of heavy precipitation and drought risk, including studies of delayed onset in the western Sahel. A continental average does little to settle how a specific storm track, mountain slope or short planting season will change. [M46]

Elizabeth Kendon and colleagues compared an African model able to represent organised convection more directly with a coarser 25 km model using a parameterisation. The finer configuration gave larger future increases in extreme three-hour precipitation. It also showed lengthening dry spells in the wet season over western and central Africa that were weaker or absent in the coarser configuration. This is evidence that the way a model represents storms can affect both ends of the distribution. A pair of configurations is a small sample of future climates. [M47]

Try four deliberately chosen stresses on a hypothetical season. Start with twenty events of 10 mm and one of 40, or 240 mm total. For an upper-bound collection exercise a receiving basin starts empty before each event and can retain at most the equivalent of 12 mm from each. Everything above that overflows. Assume all incoming depths have already been translated to the same receiving area.

| Sequence | Total arriving | Maximum captured | Overflow |
|---|---|---|---|
| Twenty small and one large | 240 mm | 212 mm | 28 mm |
| Remove four small events | 200 mm | 172 mm | 28 mm |
| Keep sixteen small and double the large | 240 mm | 172 mm | 68 mm |
| Only twelve small and double the large | 200 mm | 132 mm | 68 mm |

The third season keeps the original total while capture falls by 19% and overflow more than doubles. The last gives less useful supply than either simple change alone. An extra 5 mm of storage buys just 5 mm of additional capture in each case because only one event exceeds capacity. If the smaller events arrive close together, the empty-before-each assumption fails too. These are stress tests, with no assigned probability. They expose why the best response could include both a smaller planting commitment and greater attention to overflow.

## What this comparison leaves unresolved

The site comparisons here come from published evaluations. I have not rerun the current grids against the original station files. The invented storms and sequences isolate errors that are possible even when some averages are exactly right. They cannot estimate the prevalence of those errors. In particular the Egyptian failure and the Moroccan product ranking predate both current processing systems. The strongest test of the proposed approach would be to repeat the comparisons on independent observations, including unremarkable dry seasons as well as memorable floods.

For the Tagounite event I would first request the gauge series, calibration history and observation times from the Moroccan service. Hold out nearby stations that did not feed the gridded products. Compare grid values with the same accumulation windows wherever possible. Then calculate the area-weighted rain over each plausible drainage outline, carrying cells cut by the boundary in proportion to overlap. Publish how much the resulting volume changes when the outline shifts and when the rainfall source changes. If changing the outline dominates, the next dollar belongs on the ground tracing channels.

## The observations worth paying for

Return to the cooperative near the dunes. One practical first season would pair a recording gauge on the main contributing ground with a second near the planted land, manual totals maintained by local observers, and a simple record of water level and sediment at the intake. Seek permission for instruments, agree who receives the observations and arrange service before the wet season. Where significant flooding is possible, use remotely read or safely sited equipment and rely on local authorities for warnings. No record is worth asking a person to approach a flooding channel.

A pilot budget might allow $900 for each installed recorder, $100 for each of four manual collectors, $1,200 for a level recorder and a surveyed reference, and $250 a month for local observation and servicing over two years. Add $1,000 for spare parts and data checks. That makes $10,400 before travel, permissions, communications and specialist surveys. These are assumptions for comparing commitments. Remoteness can dominate the actual quote. A missed season with no one paid to maintain a blocked instrument costs at least a year of evidence.

Two years can reveal whether the donor slope drains the way the map predicts, whether the intake silts up, which satellite misses local events and how quickly water reaches the roots. They may yield no major storm at all. Preserve the long regional records for drought and rarity, and let the short local record test the route from rain to usable water. If that route is still uncertain, buy a smaller reversible planting trial. A photograph of water between dunes is excellent evidence that water reached those dunes once. The cooperative needs to know what reaches its trees in the years between photographs.
