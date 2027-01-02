# Green synthesis of cobalt–iron oxide/rGO for dye removal

**Shahid Ali · Materials chemistry and water treatment**

We compared two ways of preparing cobalt–iron oxide on reduced graphene oxide (CFO/rGO) using *Eucalyptus globulus* essential oil. Switching from sequential deposition to a one-pot method cut the estimated processing time after graphene oxide preparation from **49 to 11 hours**. How did that change affect methylene blue removal?

In the first series, the final removal values differed by **0.94 percentage points**. In the second, the gap widened to **5.2 percentage points**. Sequential deposition gave the higher endpoint in both series.

![Comparison of preparation time and two series of dye-removal results](figures/results.svg)

## What changed?

| Reported measure | Sequential deposition | One-pot |
|---|---:|---:|
| Stages after GO preparation | 3 | 1 |
| Estimated processing time | 49 h | 11 h |
| Highest temperature | 500 °C | 60 °C |
| Nominal oxide loading | 33 wt% | ~10 wt% |
| First series, final removal | 93.54% | 92.60% |
| First series, run duration | 105 min | 120 min |
| Second series, final removal | 50.4% | 45.2% |

The second series gave substantially lower removal for both materials. The first-series endpoints were measured at different times, and oxide loading changed with the preparation route. These comparisons cannot isolate the effect of the route or establish equivalence. Loss of dye from solution alone does not establish mineralization.

## Data availability

**The data supporting this study are available from Shahid Ali upon reasonable request.** To request the CSV files, please [open a GitHub issue](https://github.com/shahid021998-ops/green-synthesis-cfo-rgo-environmental-applications/issues/new) specifying which data you need. Please keep private contact details out of public issues.

After receiving the files, create a local `data/` folder next to `analyze.py` and place `materials.csv` and `routes.csv` inside it. The figure above can be viewed without these files.

## Data and scope

`data/routes.csv` contains selected values from Table 4. Processing times and nominal oxide contents are estimates. The first series and apparent rate constants are reported in Table 3. The optical values and run durations are cross-referenced to [the companion study, Table 1](https://doi.org/10.26434/chemrxiv.15015219/v1).

This repository covers the materials and dye-removal comparison. The chart presents summary observations only. Original spectra, microscopy files and time-resolved measurements are outside this release.

`data/materials.csv` contains six reported endpoints. GO = graphene oxide, rGO = reduced graphene oxide, CFO = cobalt–iron oxide, D = sequential deposition and OP = one-pot. Optical energy is in eV, removal in percent, apparent k in min⁻¹ and duration in minutes.

## Recreate the figure

From the repository root with Python 3.12 and an active virtual environment:

```bash
python -m pip install -r requirements.txt
python analyze.py
```

The script reads the requested CSV summaries from your local folder and writes `figures/results.svg`. It performs no network requests.

## Citation

Shahid Ali and Muhammad Akhyar Farrukh (2026). [ChemRxiv preprint, version 1](https://doi.org/10.26434/chemrxiv.15015277/v1).


## MPhil thesis

Shahid Ali (2025). [Eucalyptus globulus essential oil mediated synthesis and applications of CoO/Fe2O3/rGO nanocomposite](https://doi.org/10.5281/zenodo.25895810). University of Central Punjab, Lahore.

The Zenodo record is public. Faculty reviewing my PhD applications may request confidential access to the full thesis through Zenodo using their institutional email and program name.
