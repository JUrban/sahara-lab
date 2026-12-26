# When a greener map hides a loss

A district can grow more leaves, lose useful trees and increase the walk to the grazing reserve in the same decade. Three surveys can document those changes honestly. Trouble starts when a fourth person puts a single green tick next to the district on a map.

## Two ledgers from Senegal

Imagine reading an annual report that announces a 36% rise in a measure of greenness. Someone asks for field confirmation. It exists. Biomass measured on the ground rose by about 34%. A second check finds that woody plants produced 103% more leaf biomass. It seems reasonable to announce recovery. Then a botanist reports that 11 of the 16 woody species being tracked were becoming less abundant.

These are results of the same Senegalese research programme, reported together by Martin Brandt and colleagues. The study also reported a precipitation increase of about 40%. The correspondence between rainfall, leaves and the satellite series makes biological sense. The species result deserves as much attention as the rain. A change in the abundance of a few productive species can overwhelm the signal from the disappearance of others in a measure of total foliage. [E07]

The first task in reconciling the two reports is to read the methods closely. There were 23 sites with biomass observations from 1987 through 2013. There were 41 sites for the comparison of woody species abundance between 1983 and 2013. The second survey used categories of abundance for trees and shrubs, at places near the biomass sites. Neither the period nor the group of places is identical. A graph with two coloured lines labelled 1987–2013 would imply a common annual series that the abundance survey never collected. [E07]

| Quantity in the Senegal study | Timescale or basis | What a planning committee can infer |
|---|---|---|
| Satellite vegetation trend, +36% | 1987–2013 | A regional signal worth explaining |
| Measured biomass, +34% | 23 sites | Ground evidence for more plant material |
| Woody leaf biomass, +103% | Part of the biomass calculation | An important source of the increase |
| Declines in 11 of 16 species | 41 sites, 1983 and 2013 | A reason to investigate composition |

The percentages in the first three rows overlap. Adding them would count part of the same biological response several times. Dividing 34 by 40 and calling the answer a rainfall efficiency would mix percentage changes in different variables and leave the starting values out. Dividing 11 by 16 gives a proportion of the species examined. It does not estimate a percentage of individuals lost or imply 11 extinctions.

Stefanie Herrmann and Gray Tappan used another combination of evidence at selected sites in central Senegal. They put botanical inventories next to repeat photographs and local accounts. They found losses of large trees and species richness, more dominance by shrubs and a shift towards species able to withstand drier conditions. Standing under a missing large tree's successor is a useful way to appreciate the difference. A low shrub can maintain a bright leaf signal while offering little of the midday shade that once allowed people and livestock to rest there. The shade example is a possible consequence to investigate locally. [E08]

This suggests a specific request before funding assisted regeneration. Ask different users to name a small set of functions they want to recover and the species or structures that provide them. For a route to market, measure the hours during which shade actually intersects a stopping place. For a fodder reserve, weigh accessible material that animals eat during the difficult weeks. For a culturally important tree, record both productive adults and the young generation. Keep the plot inventory broad enough to find surprises outside the priority list.

## The tree that stands in for a missing shrub

The opposite measurement error is possible. In Dantiandou district in western Niger, researchers followed 29 sites from 1996 to 2017. Most of the observed decline in woody plants was a loss of shrubs. The change in trees was statistically inconclusive. The team used land-use maps to scale its site observations up to the district. Those estimates suggest agricultural land went from 342 to 155 shrubs per hectare and rangeland went from 1,567 to 250. [E09]

On those rounded endpoints the declines are about 55% and 84% respectively. Both the endpoint densities and the relative declines belong to the land-use categories. Applying 84% to every rangeland village would discard the spatial information that made the study valuable. A project counting only larger tree crowns might miss the main ecological change altogether.

The study found no significant trend in annual rainfall or soil moisture over its study period. The authors point to changing cultivation, fallow periods and pressure on wood among the possible explanations. A field test would need dates of clearing and harvesting, access to the sites and a record of what users did when fuel sources changed. A neighbour may travel farther to gather the same number of bundles after closure. The number of bundles delivered to town might never show that change. [E09]

Mali's Gourma and Niger's Fakara provide another caution. Cécile Dardel and colleagues compared seasonal satellite observations with weighted field measurements. The regressions explained about 59% of variability in the Gourma during 1984–2011 and 38% in the Fakara during 1994–2011. Much of the Gourma greening occurred on sandy soils recovering with more favourable rainfall. These are associations across differing time windows. They offer little reason to use the first region's conversion between image values and field production at the second. [E10]

A field team choosing sample locations should therefore cross the line between good ground and poor ground. One approach is to prepare strata from soils and land use before opening a map of plant response. Inside each stratum choose locations with known probabilities, allowing for the size of the habitat. Keep a second set of deliberately selected high-risk locations such as the path beside a village and the area below a spillway. Publish their observations as watch points. Mixing the two sets without documenting how they were chosen can make rare failures look widespread, or make convenient, successful plots stand in for the whole district.

## What a satellite records

The normalized difference vegetation index, NDVI, uses the contrast between red and near-infrared reflectance. Subtract the red value from the near-infrared value and divide by their sum. Live foliage often absorbs strongly in red and scatters near-infrared light. Water, bare soils, shadows and the structure of the plant canopy can all affect what returns to the detector. In a dryland pixel with little vegetation, soil brightness can dominate the result. A soil-adjusted vegetation index is one useful comparison. It has its own assumptions. [E12] [E13]

Suppose a project downloads raw integer values from the surface reflectance bands of Landsat Collection 2 Level-2. At a hypothetical clear pixel the red band reads 12,000 and near infrared reads 20,000. Enter those integers straight into the ratio and the result is 0.250. The analyst argues that dividing one band by the other cancels any scale factor. For a strictly multiplicative factor that would be correct. These bands also have an additive offset. [E14]

| Operation | Red | Near infrared |
|---|---:|---:|
| Stored value | 12,000 | 20,000 |
| Multiply by 0.0000275 | 0.330 | 0.550 |
| Then subtract 0.2 | 0.130 | 0.350 |

The actual ratio in this exercise is 0.220 divided by 0.480, or about 0.458. Subtraction cancels the shared offset in the numerator. Addition doubles it in the denominator. The two estimates differ by enough to confuse many field classifications. This example applies to the specified reflectance product. An already scaled data service, a precomputed NDVI product or a different sensor needs its own metadata. Applying the correction twice creates a different error. [E13] [E14]

A second problem arises even with perfectly scaled numbers. Consider a 30 by 30 metre pixel in which a row of planting basins occupies 90 square metres. Only a tenth of the ground changed. The reflectance in a simplified linear mixture is an area-weighted average in each band. The index must be calculated after mixing those reflectances.

Suppose bare soil has red and near-infrared reflectances of 0.20 and 0.25, and leaf cover has values of 0.05 and 0.45. Their separate indices are about 0.111 and 0.800. The mixed pixel has red reflectance of 0.185 and near-infrared reflectance of 0.270. Its index is about 0.187. Weighting the individual indices directly gives 0.180. In this example both methods see change, but they give different magnitudes. Strong shadows and other surface types could complicate this simple model further.

A survey of a line of small structures can use higher-resolution interpretation or field sampling to identify the actual treatment. For a landscape question, include the gaps between structures in the area. A pit that produces well can occupy a field that produces poorly. Publish yields per cultivated patch and per field, including the space that had to stay bare to supply water. This is the image equivalent of the catchment accounting in chapter 13.

### Write down the season before looking for a gain

A map made in the early dry season can separate woody vegetation retaining leaves from grasses that have already dried. A map at peak growth may better describe total seasonal greenness. A photograph of the dry-season browse line can reveal what stock can reach. Some species shed leaves early, retain them unusually late or follow a different annual cycle. A district managed for one of these species needs a calendar based on its local behaviour.

C. J. Tucker and colleagues used 50-centimetre imagery and a trained model to locate about 9.9 billion individual woody crowns across a large swath of African drylands. Their methods are instructive. They favoured early dry-season scenes. About 94% of the images in the selected mosaics came from November, December or January. About 87% came from 2010–2020. A mosaic assembled from many dates is a powerful inventory. Assigning all of its trees a single birthday would be a serious mistake. [E11]

The model used crown shape, spectral characteristics and shadow information. The authors found the largest classification uncertainty in their smallest area class. The estimates of carbon required an additional step using relationships between crown area and biomass from measured trees. These relationships are called allometries. The underlying data covered different numbers of species for different components of the tree. Errors in recognizing a crown and in estimating what lies beneath it have different causes. [E11]

That distinction matters in a nursery programme. The first generation of recruits may be below the detection threshold for several years. One crown can split in an image after pruning. Two expanding crowns can merge. A gain in estimated carbon on a mature stand can occur while the number of viable replacements falls to zero. A crew following marked individuals should record all three events. A programme that pays per visible crown gives the person holding the pruning saw an odd incentive.

### The rain record has a footprint too

CHIRPS version 3 blends information from satellite estimates and station observations on a grid spaced at 0.05 degrees. Its archive reaches back to 1981. The Climate Hazards Center documents both preliminary and final releases and different daily variants. For example, the daily variant called rnl uses reanalysis to allocate five-day totals to individual days. A daily cell value can therefore be a temporally disaggregated estimate. [E15]

At latitude 20 degrees north, using a spherical approximation of 111 kilometres per degree, one such grid cell spans roughly 5.55 by 5.22 kilometres. That is about 29 square kilometres, nearly 2,900 hectares. A storm can fill one small catchment and miss another within that cell. A gridded series is useful for placing an eight-year trial in rainfall history. For a claim about a breach at a particular bank on a particular afternoon, seek a gauge trace, a record of flow and independent observations at that bank.

Archive the product version, retrieval date, temporal aggregation, quality masks and observation counts. Give clouded, saturated and missing pixels separate flags. A map built from the greenest clear image of each year tends to choose from more opportunities in years with more clear observations. Recompute the comparison with a common window and a fixed sampling rule. Show how many sites lose coverage. If a positive result only appears after a convenient choice of dates, the planting committee deserves to see the other dates.

## Which comparison changed the verdict?

In southern Niger, a study by Vikalp Mishra and colleagues followed 18 sites where half-moons had been installed. Across those sites average peak NDVI rose from 0.217 to 0.325 in the periods compared. The study reports a relative rise of 49.7%. With the displayed values, subtracting and dividing by 0.217 gives roughly 49.8%. A last decimal place can change when using rounded inputs. The absolute increase in the index was 0.108. [E18]

The programme had not set aside control sites at the outset. The researchers found seven pairs of areas treated at different times. In each pair, the part receiving the work later temporarily served as a comparison. The authors report greenness over 25% higher in the treated polygons during the comparison period. Once both received the treatment there was no longer an untreated comparison of that kind. This is a different calculation for a smaller set. It cannot be subtracted from the 49.7% to estimate how much of the original trend came from rainfall. [E18]

One strength of that comparison is that the later areas were judged suitable enough to receive the same intervention. One concern is why they came later. A crew might begin where the soil is easiest, the landowner most willing or the need greatest. Those reasons could correlate with the outcome. Another concern is whether water or grazing pressure moved across the line between treatment dates. Interviews with the original field crews can help distinguish these explanations. Where records permit, compare the pre-intervention trajectories year by year.

The two questions below make the difference concrete. All numbers in this little example are invented.

| Group | Before | After | Absolute change |
|---|---:|---:|---:|
| Treated plots | 0.20 | 0.32 | +0.12 |
| Later-treated neighbours | 0.24 | 0.33 | +0.09 |

Which plots are greener at the end? The neighbours are, by 0.01. Which gained more? The treated plots did, by 0.03. Relative to their own starting level they gained 60%. The difference in the two changes is the quantity a simple before–after control–impact comparison estimates. An interpretation as the effect of treatment requires that the untreated change in the first group would have resembled the change observed in the second. Declaring that assumption in advance makes it possible to challenge.

Michele Meroni and colleagues applied a satellite-based comparison to 15 interventions in Senegal. They identified candidate controls through similarities in pre-intervention imagery, sampled multiple comparisons and used data at 250-metre and 30-metre resolution. They reported detectable significant improvements in vegetation cover for about a third of interventions. This is a useful screening result. It leaves questions about individual benefits, harm and persistence that require a visit. [E16]

### A Great Green Wall paper that rewards reading the table

A 2025 study by Annah Lake Zhu and colleagues examines the implementation and results of the Great Green Wall in northern Senegal. Thirty-six planting parcels enter its trend analysis. The abstract mentions two parcels with significant greening and one with greening beyond the rainfall expectation. The discussion mentions three greening trends. A reader needing to make a chart should pause here. The paper tests more than one measure and uses more than one significance threshold. [E17]

The next table is a recount of the parcel identifiers and symbols in table 1 of that paper. It uses the two time windows the authors distinguish. In each cell, the first number counts all identifiers meeting the looser threshold, p below 0.10. The second counts only the subset with two stars, p below 0.05. Each row is another analysis of the same parcels. [E17]

| NDVI series | Annual increases | Aug–Sep increases | Annual decreases |
|---|---:|---:|---:|
| Unadjusted, looser / stricter | 4 / 1 | 3 / 0 | 0 / 0 |
| Adjusted for rain, looser / stricter | 1 / 1 | 0 / 0 | 3 / 2 |

There were also no listed peak-season decreases at either threshold. In the annual analysis the only unadjusted increase with two stars belongs to parcel 12. The only rainfall-adjusted increase with two stars belongs to parcel 1020. That detail rules out a tempting story in which accounting for rain simply removes a few of the apparent successes, leaving one of the original winners. The identifiers change. The abstract's wording cannot be reproduced as a simple count of unadjusted annual increases at the stricter threshold from this table. Keep that discrepancy visible when quoting the paper. [E17]

A defensible sentence for a funding brief would say that one of these 36 parcels showed a statistically detectable annual increase beyond that associated with rainfall in this analysis, and that the peak-season analysis found none. The paper also documents employment and services with value to participating communities. A conclusion about one satellite variable cannot settle the value of those benefits. Neither can the employment figures establish recovery of perennial vegetation.

There is a further reason to examine effect sizes, uncertainty and maps together. Imagine 36 independent tests, each with a 5% chance of giving a false alarm of either sign when all effects are zero. The expected number of alarms is 1.8. The probability of at least one is about 84%, computed as one minus 0.95 raised to the 36th power. That calculation describes a hypothetical family of independent tests. Real parcels share rain, errors and land-use histories. The paper examines different windows and signs as well. The illustration supplies no adjusted probability for parcel 1020. It explains why one promising signal should prompt verification before it becomes a regional headline.

For a new study, define one main outcome and one main season. State which other comparisons will be exploratory. Publish estimates in units people can interpret, along with uncertainty and the complete distribution. Choose the decision threshold independently of the threshold used for a statistical test. An extremely precise estimate of a tiny gain can be economically irrelevant. An imprecise estimate of a potentially large benefit can justify buying more information.

## Audit a map without visiting a thousand hectares

Here is a problem for any team paying for verified hectares. A classified map shows gains on 200 of 1,000 hectares. The contractor offers to revisit 100 points inside the green area. At 80 of them an independent observer agrees there was a gain. The contractor offers to reduce the claim to 160 hectares. Is that conservative?

It is a reasonable estimate of true gains **inside the mapped gain class** under a suitable random sample. It has not yet estimated gains missed by the map. A complete assessment needs both omission and commission errors. The approach below uses the principles of area estimation in Olofsson and colleagues. The project, sample and underlying observations are fictional. [E19]

Divide the landscape into 100,000 equal cells of 100 square metres, ignoring boundary fractions in this rectangular example. The map assigns 20,000 cells to gain and 80,000 to other outcomes. Draw a simple random sample without replacement of 100 cells from each class. Have an independent team classify them using better evidence, including conditions before treatment. In the second group it finds gains in ten sampled cells.

| Map stratum | Sample called gain by reference | Reference gain share | Estimated gain area |
|---|---:|---:|---:|
| Mapped gain, 200 ha | 80 / 100 | 0.80 | 160 ha |
| Mapped other, 800 ha | 10 / 100 | 0.10 | 80 ha |
| Whole area | 90 / 200 sampled | 0.24 after weighting | 240 ha |

Three tempting estimates are now on the table. The mapped area was 200 hectares. Reviewing only the positive area gave 160. Pooling all 90 confirmations over 200 visited points gives 45% and would imply 450 hectares. The last approach gives the smaller map stratum four times the sampling weight per hectare of the larger stratum. Weight each estimated share by the area it represents and the estimated total becomes 240 hectares.

A map can therefore overstate success in the areas it celebrates while understating success across the landscape. In a compensation programme this matters twice. Farmers counted as a group may receive too little while particular farms are paid for improvements that never happened. An area estimator and a process for appealing an individual decision solve different problems.

### How precise is 240?

For each stratum in this simple random design, multiply the square of its area in hectares by its estimated gain share and by one minus that share. Multiply again by the fraction of cells left unsampled. Divide by the sample size minus one. Add these two variances and take the square root to obtain a standard error for the total. The finite-population factors are 0.995 and 0.99875 in this example. More complex sampling plans require their own variance calculation. [E19]

The result is a standard error of roughly 25.4 hectares. An approximate 95% normal interval extends about 49.8 hectares on each side, from 190 to 290 after rounding. This interval covers the uncertainty from selecting the cells under the design assumptions. It omits errors in the improved reference labels, uncertainty in field boundaries and the possibility that the study's definition of gain might be inappropriate.

Imagine a contract that requires the lower end of that illustrative interval to exceed 200 hectares. The best estimate exceeds the trigger by 40 hectares, but the stated precision rule is not met. If the rule had been invented after seeing the results, it would be a particularly contentious way to withhold payment. Agree the rule and the remedy before recruiting the field crew.

The larger stratum dominates the variance despite the low proportion of gains inside it. Assume purely for planning that its observed share stays at 10% as the sample grows. Keep the 100 observations in the smaller stratum.

| Checks in mapped other | Total checks | Standard error | Approximate 95% interval |
|---|---:|---:|---:|
| 100 | 200 | 25.4 ha | 190–290 ha |
| 200 | 300 | 18.8 ha | 203–277 ha |
| 400 | 500 | 14.4 ha | 212–268 ha |

The extra visits could change the estimate as well as its precision. This is a planning table, never a promise that more observations will unlock payment. Choose the design before the final test or use an analysis that allows for the specified sequence of decisions. Repeatedly drawing more points until a desired threshold is crossed can defeat the purpose of the interval.

A different economy is to collect many cells along a few convenient tracks. It can reduce fuel use and field time substantially. Cells on the same track tend to share soils, grazing and access. A variance calculation pretending that every cell was drawn independently at random would then describe a different survey. Preserve the route or cluster identifier, record how clusters were selected and have the analysis reflect that design.

### Inaccessible ground belongs in the report

Suppose 20 of the 100 points from the large stratum turn out to be inaccessible. Among the remaining 80, eight show a gain. Replacing the 20 with nearby accessible points could systematically exclude flood damage, closed land or deep sand. First publish the response rate and reasons for missingness. Under extreme assumptions about the 20 unobserved sample labels, the sample share of gains could range from 8% to 28%. The corresponding contributions from that stratum span 64 to 224 hectares. Add the smaller stratum's 160 and the simple sensitivity range is 224 to 384 hectares.

That is a range for alternative treatments of the missing sample labels. It is not a confidence interval for the population. Both sampling and nonresponse matter. Options include a safe, independently validated remote reference, a preselected reserve sample with documented selection probabilities and a second season when access improves. A failed visit is never justification for putting a crew at risk or disclosing a sensitive location.

## Turn the map into a repeatable field conversation

Before work starts, an elected local group and a technical team can each prepare a one-page prediction. The local group might expect shade on the route and a shorter trip for fuel. The technical team may predict greater cover and infiltration. Exchange the pages and identify outcomes that can move in opposite directions. A bank may increase infiltration while making the route impassable after rain. A permanent enclosure may increase leaf cover while lengthening the walk for fuel. Agree which adverse change would cause a pause even if the primary metric improves.

At each selected site establish two records. One describes the piece of land, including the treatment date, original condition, actual footprint and changes in ownership or use. The other describes each visit, including the observer, time since a storm, available observations, access conditions and confidence in the labels. If a grazed patch becomes a field, keep the same site identifier. Replacing it with an intact patch silently removes the very transition the programme needs to understand.

Choose reference photographs with a repeatable height, bearing and landmark. Include a scale and a short note describing what lies outside the frame. For species the observer cannot identify, use a temporary stable code and arrange local verification. Record the date when a previously unknown plant is identified. The ability to revise an observation without erasing its history is valuable when crews change.

For a trial of planted islands, distinguish a new volunteer seedling from a cutting, a resprout and an individual planted after the original audit. Track survival separately for each cohort. Report the fate of failed stations even if they are replanted. Count recruitment at increasing distances beyond the island. Pair that observation with a map of bird perches, fences and seed trees. A halo of new plants near a tree is more persuasive when it also appears beyond the area where workers carried water.

For a seasonal water project, use the same discipline on the downstream side. A new patch of green in a ravine invites an inspection after the first substantial storm. Keep the inspection date for the neighbouring well and the lower garden even if their satellite pixels have barely changed. If the well level drops, look for pumping changes and differences in rain before assigning responsibility. Protect the users' ability to bring a complaint while the explanation is investigated.

A short annual report can answer five questions in plain language.

- What changed on the treated ground in physical units, and how much of that area was actually checked?
- What changed in comparable places, across the boundary and along the downstream route?
- What happened to valued species, access and labour during the most difficult weeks?
- Which measurements are missing, disputed or sensitive to the choice of season?
- Which decision would change if the most important unresolved assumption proved wrong?

A sixth question belongs to the people doing the work. Is there a place where the survey's conclusion contradicts what they saw? Visit that place before deciding it is an outlier. A single disagreement can expose a changed pumping schedule, a map drawn around the planting crew's access road, a late rain or an error in the conversion from stored numbers to reflectance. An atlas becomes a research instrument when someone can point to the ground and make it change.

