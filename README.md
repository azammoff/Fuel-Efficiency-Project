# How much fuel do conventional hybrids save?

CSS 330 final project for Data Wrangling and Visualization. We compare automatic gasoline-only and conventional hybrid vehicles within the same model family, year and drivetrain using 2015–2024 U.S. and Canadian ratings.

Across 62 matched groups in 13 model families, the hybrid saved a median of **2.89 L/100 km combined** and had a median **34.4% lower combined rating**. Median savings were **3.91 L/100 km in the city** and **1.59 L/100 km on the highway**. The estimates describe published ratings for the matched configurations.

## Start here

Open the executed notebook to see the analysis. The report and slides are separate course deliverables.

| Deliverable | File |
|---|---|
| Executed notebook and analysis code | [CSS330_Hybrid_Fuel_Efficiency.ipynb](CSS330_Hybrid_Fuel_Efficiency.ipynb) |
| Interactive dashboard | [FuelEfficiency.pbip](powerbi/FuelEfficiency/FuelEfficiency.pbip) |
| Four-page report | [Hybrid Fuel Efficiency Report](submission/Report.pdf) |
| Defense slides with 15-minute speaking notes | [Hybrid Fuel Efficiency Defense](submission/Defense.pptx) |

## Reproduce the analysis

The notebook reads the two bundled CSVs directly with pandas. Keep both CSVs beside it and run these commands from the project folder using Python 3.10 or later:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
.venv/bin/jupyter-execute --inplace CSS330_Hybrid_Fuel_Efficiency.ipynb
```

On Windows, activate the environment with `.venv\Scripts\activate` and run `.venv\Scripts\jupyter-execute.exe --inplace CSS330_Hybrid_Fuel_Efficiency.ipynb`. In a local notebook editor such as VS Code or Jupyter, select the project's `.venv` as the Python kernel before running all cells. In Deepnote, open the notebook and choose **Restart Kernel and Run All**. The notebook runs against the bundled snapshots. Its input audit records each file's hash.

Run the notebook to generate the calculation and audit tables in `results/`. The Power BI project already contains its dashboard data.

## Run the dashboard demo

Open the PBIP in a current version of Power BI Desktop on Windows and select **Home > Refresh**. The ratings are embedded, so refresh needs no CSV path or account credentials. Keep the report and semantic model folders beside the PBIP. To submit a single dashboard file, use **File > Save As** and choose PBIX. [Microsoft’s Power BI project instructions](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview)

1. On **Overview**, keep the vehicle filters clear. With **Combined** selected, expect 2.89 L/100 km, 34.4%, 62 groups and 13 families.
2. Switch **Drive cycle** to **City** and **Highway**. Expect 3.91 and 1.59 L/100 km. The all-cycle chart retains all three ratings.
3. Hover over a model year to see its sample count. On **Vehicle detail**, select the 2024 Toyota Corolla Cross and inspect the AWD row.
4. To embed fresh notebook output, close Power BI Desktop, run `python powerbi/update_dashboard.py`, then reopen and refresh.

## How earlier assignments shaped the work

| Earlier work | Applied here |
|---|---|
| Lab 8, from messy data to a Seaborn story | Load the CSVs directly, inspect and clean the data in short pandas cells, use `melt()` for the drive cycles, and write an answer below each analysis. |
| Assignment 12, USD/KZT diagnostics | Check what the data can support before interpreting a plot. The model-year chart shows counts because the matched vehicles change from year to year. |
| Earlier CSS 330 dinosaur project | Show how the unit of comparison changes the conclusion, check sensitivity, and use a short dashboard demo in the defense. |

## Sources and licenses

- U.S. Environmental Protection Agency and Department of Energy. Original `vehicles.csv` snapshot bundled. [Fuel Economy Data and field definitions](https://www.fueleconomy.gov/feg/download.shtml) · [EPA data license](https://edg.epa.gov/epa_data_license.html)
- Natural Resources Canada. Original `my2015-2024-fuel-consumption-ratings.csv` snapshot bundled. [2015–2024 ratings](https://open.canada.ca/data/dataset/98f1a129-f628-4ce4-b24d-6f16bf24dd64/resource/c98b9dc8-b23f-4cd8-8b19-e892da1e4688) · [Open Government Licence – Canada](https://open.canada.ca/en/open-government-licence-canada)
- Toyota Canada. Manufacturer specifications resolve two Canadian model labels. [2024 Corolla](https://media.toyota.ca/en/releases/2023/the-2024-toyota-corolla-combines-stunning-design--fun-to-drive-p.html) · [2024 Corolla Cross](https://media.toyota.ca/en/releases/2023/now-on-sale--2024-corolla-cross-family.html)
