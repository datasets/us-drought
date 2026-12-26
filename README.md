At the peak of the 2012 drought, in late September, 65% of the contiguous United States was in drought, the most since the US Drought Monitor began in 2000. Droughts in 2022 and 2026 came close, each reaching 63%, while in April 2019 only 2% of the country was in drought. This dataset gives the weekly share of US land area in each category of drought since January 2000, for the 48 contiguous states and for the whole country, from the US Drought Monitor.

## What stands out

- **The worst extreme drought came in 2021**: in August that year 27% of the contiguous US was in extreme or exceptional drought.
- **2022 was the driest year on average**: over the year, 54% of the contiguous US was in drought in an average week, against 50% in 2012. The 2026 average was 51% up to the map of 22 December.
- **In mid-December 2026 a third of the contiguous US was in drought.**

## Data

- `data/drought.csv`: one row per week and area (contiguous US, or all of the US including Alaska, Hawaii and Puerto Rico): the share of land area with no drought, abnormally dry or worse, and in moderate, severe, extreme or exceptional drought or worse.

The categories are cumulative: "severe or worse" includes extreme and exceptional, so the columns do not add up to 100. The Drought Monitor is a weekly map drawn by climatologists from many indicators (rain, soil moisture, streamflow, vegetation and local reports); the headline "in drought" is moderate drought (D1) or worse, and D0, abnormally dry, is not drought.

## Source and licence

[U.S. Drought Monitor](https://droughtmonitor.unl.edu/), produced jointly by the National Drought Mitigation Center at the University of Nebraska-Lincoln, the US Department of Agriculture, the National Oceanic and Atmospheric Administration and NASA, from its [statistics service](https://droughtmonitor.unl.edu/DmData/DataDownload/ComprehensiveStatistics.aspx). The Drought Monitor [allows use](https://droughtmonitor.unl.edu/About/Permission.aspx) of its data and maps, including commercially, with credit; CC BY 4.0 is our label for that permission. Credit: "Data courtesy of NDMC, via https://droughtmonitor.unl.edu".

## Upkeep

Updated weekly. A GitHub Actions job fetches the statistics every Thursday after the new map is released, rebuilds the file with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes.
