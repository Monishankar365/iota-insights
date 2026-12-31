# Homepage evidence snapshots

Access date: **December 12, 2026, America/Chicago**. OWID's server-generated metadata reports December 13 in UTC; this is preserved unchanged.

| Chart | Source snapshot | Selection |
| --- | --- | --- |
| Global poverty | World Bank PIP 20260922_2021 via OWID | `Entity=World`, $3/day at 2021 PPP, 1990–2022, 33 estimates |
| Global inequality | WID via OWID, version 2026-06-18 | `Entity=World`, pre-tax income Gini, 1820–2024, 56 available estimates |
| Global temperature rise | NASA GISTEMP v4 | Global land-ocean `J-D` annual anomalies relative to 1951–1980, 1880–2025, 146 complete years |

Downloads:

- Poverty CSV: https://ourworldindata.org/grapher/share-of-population-in-extreme-poverty.csv
- Poverty metadata: https://ourworldindata.org/grapher/share-of-population-in-extreme-poverty.metadata.json?v=1&csvType=full&useColumnShortNames=false
- Inequality CSV: https://ourworldindata.org/grapher/gini-coefficient-wid.csv?v=1&csvType=full&useColumnShortNames=false
- Inequality metadata: https://ourworldindata.org/grapher/gini-coefficient-wid.metadata.json?v=1&csvType=full&useColumnShortNames=false
- Full inequality provenance/license: https://api.ourworldindata.org/v1/indicators/1290172.metadata.json
- NASA CSV: https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv

All raw files are in `sources/`, with SHA-256 hashes in `source-checksums.json`. They are not silently refreshed at build time. `scripts/prepare_charts.py` selects source rows, retains numeric precision, and generates reproducible SVGs, accessible-table data, CSV subsets, and public source notes. Test cases compare every plotted and downloadable value to its source row.

No country-Gini averaging, smoothing, missing-year filling, baseline shifting, or cross-provider series splicing is performed. Lines between nonconsecutive WID years are dashed. Poverty's selected historical window stops at 2022 rather than including the newest extrapolated source estimates; it is not described as the latest poverty rate. NASA's incomplete 2026 row is excluded. Confidence intervals are not available in these selected CSV series and are not invented.

Reuse: World Bank/OWID and WID/OWID attribution is displayed with charts. World Bank's open-data terms are linked; WID's CC BY 4.0 license and redistributability are recorded in the saved full OWID metadata. NASA GISS and the requested Lenssen et al. (2024) methods paper are credited. Full chart notes and licensing links are generated in `src/assets/data/sources.txt`.

`illustration-originals/` contains generated art masters for traceability, not research data. These are not copied into the public build. Served JPEGs and logo derivatives are in `src/assets/images/`.

Homepage display revised December 13, 2026: only the poverty series is displayed, as a responsive area chart. Inequality and temperature snapshots remain archived and reproducible. No source rows, definitions, coverage windows or CSV values changed. `scripts/poverty_chart.py` renders the wide and compact versions using all annual observations; mobile labels are reduced for legibility.

## Approved historical extension — December 13, 2026

The user selected independent series with a clear definition break. `poverty-historical-share.csv` and its metadata are frozen from https://ourworldindata.org/grapher/share-of-population-living-in-extreme-poverty-lines-cbn.csv and the matching `.metadata.json`. The World entity has 199 supplied annual percentages (1820–2018), column `Cost of Basic Needs - Share of population in poverty (Estimated)`. It is the Moatsos (2021) locally priced basic-needs reconstruction, not $3/day or any converted PPP-dollar line. Reconstruction/imputation is part of the published source, not performed by this website. `poverty-historical.csv`/metadata preserve the provider's corresponding count series as a cross-check; the chart uses the direct percentage column, not a newly calculated ratio.

The modern snapshot remains unchanged, but selection now ends in 2024 (35 World estimates). World Bank's September 22, 2026 update identifies 2024 as the latest year with sufficient survey coverage, and 2025–2026 as nowcasts: https://blogs.worldbank.org/en/opendata/september-2026-global-poverty-update-from-the-world-bank--one-in. Modern estimates remain $3/day in 2021 PPP and involve the provider's survey alignment/aggregation methods. No nowcasts, added extrapolation, interpolated rows, currency conversion, definition splicing or source refresh was applied. Percentages are rounded to one decimal only for annotations. All raw snapshot hashes are recorded in source-checksums.json.
