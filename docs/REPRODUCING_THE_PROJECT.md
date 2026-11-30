# Reproducing the PhonePe Pulse project

This guide is the single current workflow reference. The active product is a Streamlit dashboard. The notebook is the source of cleaned data, charts, exploratory analysis, and model outputs; Streamlit reads the notebook exports.

```text
PhonePe Pulse JSON repository
  data_sources/phonepe-pulse/
          |
          v
notebooks/PhonePe_Pulse_Notebook.ipynb
  ├── outputs/cleaned_data/
  ├── outputs/charts/
  └── outputs/model_results/
          |
          v
streamlit_app/app.py
```

## Requirements

- Windows PowerShell commands below assume the project root is the current directory.
- Python 3.11.9 is the supported runtime, as recorded in `.python-version`.
- Git and internet access are needed to clone or refresh the official PhonePe Pulse source repository.
- The notebook and dashboard use separate virtual environments.

## Set up the notebook environment

From the project root:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r .\requirements.txt
.\.venv\Scripts\python.exe -m pip install jupyter ipykernel
```

Open `notebooks/PhonePe_Pulse_Notebook.ipynb` in VS Code or Jupyter and select the `.venv` Python kernel. Run all cells from top to bottom. Run it with the project as the working directory; the notebook also detects when its working directory is `notebooks/`.

The notebook looks for the source clone at `data_sources/phonepe-pulse/`. If it is missing, the notebook attempts a shallow clone of `https://github.com/PhonePe/pulse.git`; that first run requires Git and internet access. To refresh an existing clone before rerunning the notebook:

```powershell
git -C .\data_sources\phonepe-pulse pull
```

The notebook discovers available quarters dynamically. The output period may therefore change when the upstream source is refreshed; the current project snapshot runs through 2026 Q2.

## Outputs produced by the notebook

The notebook creates or refreshes these folders:

| Folder | Contents |
|---|---|
| `outputs/cleaned_data/` | National, state, district, category, ranking, source coverage, reconciliation, quality-check, and EDA CSVs. |
| `outputs/charts/` | Notebook EDA, trend, geographic ranking, and model diagnostic charts. |
| `outputs/model_results/` | Model comparisons, feature importance, trained estimators, training summary, and district forecasts. |

The chart helper numbers PNG files based on how many are already in `outputs/charts/`. If you want a clean, separately numbered chart run, move the existing chart folder to a dated backup location before running the notebook; the notebook will create a fresh `outputs/charts/` folder.

Useful review files include `quality_checks.csv`, `source_coverage_summary.csv`, `state_district_reconciliation.csv`, and `eda_business_answers.csv`. Check `quality_checks.csv` and the notebook's final output before using a refreshed snapshot.

## Set up and run the Streamlit dashboard

The dashboard needs the notebook exports first. In a second PowerShell window, from the project root:

```powershell
py -3.11 -m venv .venv_streamlit
.\.venv_streamlit\Scripts\python.exe -m pip install --upgrade pip
.\.venv_streamlit\Scripts\python.exe -m pip install -r .\streamlit_app\requirements.txt
.\.venv_streamlit\Scripts\python.exe -m streamlit run .\streamlit_app\app.py --server.port 8502
```

Open `http://localhost:8502`. Streamlit reads the CSVs in `outputs/cleaned_data/`; it does not clean the source JSON itself. To use another cleaned-data folder, set `PHONEPE_CLEANED_DATA` before launching Streamlit:

```powershell
$env:PHONEPE_CLEANED_DATA = 'D:\path\to\cleaned_data'
```

### Map files

The app reads map geometry from:

- `streamlit_app/geo-data/state_boundaries.geojson`
- `streamlit_app/geo-data/district_boundaries.geojson`

These files provide map shapes only. All map values come from the notebook's cleaned CSV exports. If either file is absent, the map displays a missing-geometry warning; the data tables remain available.

## Reproducing the executive report

`PhonePe_Pulse_Insights_Executive_Report.docx` and its PDF are snapshot deliverables in the project root. The notebook does **not** generate these documents. After refreshing notebook outputs, the report must be refreshed from the new CSVs and charts separately; there is currently no one-command report builder. Treat the DOCX/PDF as current only when the reporting period matches the latest notebook output.

To refresh the report manually, use the latest row in `country_quarterly.csv` for national KPIs, `state_quarterly.csv` and `district_quarterly.csv` for regional metrics, the model-result CSVs for model claims, and the selected PNGs in `outputs/charts/` for figures. Update the report period, figures, captions, and caveats together, then export the DOCX to PDF from Word. Do not reuse a previous-period chart in a new-period report.

## Data definitions and limits

- **Transactions:** Counts published in PhonePe Pulse aggregated and map source families. The notebook retains source variants where relevant.
- **TPV:** Total payment value in rupees. It is not PhonePe revenue, profit, or merchant income.
- **Average ticket value:** TPV divided by transaction count where both values are available.
- **Registered users and merchants:** Cumulative registered counts from PhonePe. They are not monthly active users, active merchants, or unique transactors.
- **Categories:** Business, P2P, and Utilities transaction counts follow the refreshed source definitions. Category-level TPV is not invented where it is not published.
- **Forecasts:** Model outputs are exploratory estimates, not guaranteed future activity or production recommendations.
- **Source limits:** The aggregate source does not identify individual payments or users and does not establish causality, revenue, or unit economics.

## What's inside `docs/`

This guide is the current reproduction document. `project_brief.pdf` is retained as a source reference, and the CSV files are historical audit/evidence artifacts. They are not required to run the current notebook or dashboard. The older Markdown reports described the retired course-CSV pipeline or website and were removed during consolidation.

