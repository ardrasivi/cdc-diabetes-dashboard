# U.S. Adult Diabetes Dashboard (CDC)

## Business Question
Which states carry the heaviest burden of adult diabetes, how has the national rate changed in recent years, and where should public health programs focus first?

## Dashboard
**Live dashboard:** https://public.tableau.com/views/AdultDiabetesPrevalenceUS2023/Dashboard1?:language=en-US&publish=yes&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link

![Dashboard screenshot](outputs/dashboard.png)

## Data
CDC U.S. Chronic Disease Indicators (data.cdc.gov): state-level health indicators by year, location and demographic group.
- **Topic and measure:** "Diabetes among adults", crude prevalence (%), overall population (no age, sex or race split)
- **Years covered:** 2019 to 2023
- **Rows after cleaning:** 13,313 (filtered from the full CDC file, which has hundreds of thousands of rows across many health topics)

## Tools
Python (pandas) for filtering and cleaning, Tableau Public for the dashboard

## Approach
1. **Filtered** the large CDC file to the diabetes topic with Python (`python/prepare_data.py`), kept rows with a numeric value, and removed duplicates.
2. **Selected one question, one measure and one group** (adults, crude prevalence, overall) so numbers are comparable across states and years.
3. **Built three views in Tableau Public:** a filled map of 2023 prevalence by state, a top 10 ranking, and a 2019-2023 national trend line.
4. **Combined them into one dashboard** with a short written takeaway and published it.

## Key Insights

**1. The South has the highest rates.**
West Virginia leads at **18.2%**, followed by Mississippi (17.0%), Louisiana (16.1%), Alabama (15.7%) and South Carolina (14.9%). Eight of the top 10 states are in the South (West Virginia, Mississippi, Louisiana, Alabama, South Carolina, Tennessee, Arkansas and Delaware); Ohio and Indiana are the other two.

**2. The gap between states is large.**
The highest rate (18.2%) is about **2.5 times** the lowest (7.4%). Western states such as Colorado and Utah are among the lowest.

**3. The national rate rose.**
Adult diabetes prevalence went from **11.1% in 2019 to 12.1% in 2023**, a rise of 1.0 percentage point (about 9%). The rate was flat from 2019 to 2020, rose through 2022, and held steady in 2023.

**4. Not every state reports every year.**
Pennsylvania have data for 2019-2022 but none for 2023, so they appear blank on the map and are not in the 2023 ranking. The ranking covers the 52 places with 2023 data.

## Recommendations
1. **Prioritize prevention and screening programs in the highest-rate states**, starting with West Virginia, Mississippi, Louisiana, Alabama and South Carolina.
2. **Investigate the 2021-2022 increase** before drawing conclusions. This dashboard shows that the rate rose, not why. Changes in reporting or survey methods could contribute.
3. **Improve data completeness.** States missing 2023 data cannot be ranked or compared, so a fuller picture needs consistent reporting.

## Limitations
- Estimates come from surveys, so small differences between neighboring states may not be meaningful.
- This analysis shows where rates are high, not why. It does not account for age, income, access to care or other factors.
- Crude prevalence is not adjusted for differences in age mix between states.

## Next Steps
- Add the age, sex and race breakdowns to show which groups are most affected.
- Compare diabetes with obesity and physical inactivity indicators.
- Add a filter to switch between years.

## Repo Structure
```
python/    data filtering script
outputs/   dashboard screenshot
docs/      dashboard plan and data dictionary
```

## How to Reproduce
1. Download the CSV from data.cdc.gov (search "U.S. Chronic Disease Indicators") into a `data/` folder.
2. Install pandas: `py -m pip install pandas`
3. Run the filter: `py python\prepare_data.py`
4. Open `data/cdi_clean.csv` in Tableau Public and rebuild the three views.
