# Does any single market drive Waymo’s pooled injury comparison?

[English](README.md) · [简体中文](README.zh-CN.md) · [Mobility Observatory](../../README.md)

**All six five-market pools passed the 0.50 test.** The highest point estimate was 0.1282 with Houston omitted. The highest conditional upper bound was 0.2817 with Miami omitted. Those two estimates describe different groups of markets.

[Waymo’s December 16 release](https://waymo.com/blog/shorts/dec2026safetyhub/) already reported lower rates in the six new markets. Here we ask how much the pooled comparison depends on any one of them, using the human benchmark **without** an upward adjustment for underreporting. The sample covers rider-only surface-street operations through September 2026.

## Six comparisons

An involvement counts a Waymo vehicle in a collision where anyone reported an injury, regardless of fault. Across the six counties there were **5** such involvements versus **44.186** expected under the benchmark. Each row divides the observed count in the five retained counties by the sum of their unrounded expected counts for the same mileage. Market names label county data.

| Omitted county | Market | Observed | Expected | Rate ratio | Upper 95% |
| --- | --- | ---: | ---: | ---: | ---: |
| Bexar | San Antonio | 5 | 40.841944 | 0.122423 | 0.257408 |
| Dallas | Dallas | 3 | 36.268009 | 0.082718 | 0.213788 |
| Davidson | Nashville | 4 | 34.532977 | 0.115831 | 0.265066 |
| Harris | Houston | 5 | 39.015469 | 0.128154 | 0.269458 |
| Miami-Dade | Miami | 4 | 32.489785 | 0.123116 | 0.281735 |
| Orange | Orlando | 4 | 37.781840 | 0.105871 | 0.242273 |

Before extracting the counts we required every point estimate and every one-sided exact Poisson upper bound to be below 0.50, conditional on fixed benchmark expectations. Each pair of pools shares four counties. These are overlapping sensitivity checks. The individual limits do not form a simultaneous confidence band. The rate ratio was also below one for the secondary measure of any vehicle’s airbag deploying.

## Checking the counts

The [event extract](CSV2.csv) contains 83 records. Three had a false in-transport reporting flag and one qualifying in-transport record involved a freeway. Among the remaining **79** surface-street records, the five injury and three airbag counts agreed county by county with the [aggregate extract](CSV3.csv). The two outcomes can overlap. The [reported output](reported-output.txt) includes the full reconciliation and the filter exclusions.

**External check pending.** The raw [NHTSA filings](https://www.nhtsa.gov/laws-regulations/standing-general-order-crash-reporting) were unavailable for a complete match by report ID and version. The result checks two files from one operator. Regulatory reports also originate with operators and cannot independently verify mileage. No conclusion follows about fault, passenger risk, causation, each city separately, or roads outside this sample. The model leaves uncertainty in the human benchmark and differences in operating conditions unquantified.

## Sources and reproduction

[Safety Impact Data Hub](https://waymo.com/safety/impact/) · [Release notes](https://storage.googleapis.com/waymo-uploads/files/documents/safety/safety-impact-data/Waymo_Safety_Impact_Data_Hub_Release_Notes_20261216.pdf) · 2026-12-16 snapshot

- [CSV2](https://storage.googleapis.com/waymo-uploads/files/documents/safety/safety-impact-data/CSV2%20-%20Crashes%20with%20SGO%20ID%20and%20Group%20Membership%20202009-202609-2022benchmark.csv) · SHA-256 `f696e37c1bc3f9f25fdfb3126138946a943498560629d13018e2aa2ba895abf9`
- [CSV3](https://storage.googleapis.com/waymo-uploads/files/documents/safety/safety-impact-data/CSV3%20-%20Collision%20Counts%20and%20Comparison%20to%20Benchmarks%20202009-202609-2022benchmark.csv) · SHA-256 `196eac17ca7771e15c7030f7a40ba9dfe361fc6dfb47b11196738554d150daf4`

Hashes refer to the full downloads. The two CSV files here are limited extracts. CSV2 selects the six state–county pairs and 11 fields. CSV3 selects both grouping fields set to `All Crashes` and three comparisons. The primary row is `Any-injury-reported (Observed, Dynamic)`. The other rows supply the adjusted comparison and airbag check.

Run from this directory with Python 3. The [script](analyze.py) embeds the same rows and needs no network access after dependencies are installed.

```bash
python3 -m pip install -r requirements.txt
python3 analyze.py
```

Gemini App performed the analysis and supplied the output. Editorial review checked source excerpts, script syntax and claim scope. No independent numerical replication was performed.
