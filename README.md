# PhonePe Pulse Analytics

**An end-to-end data analytics project with an interactive Streamlit dashboard**

This project analyses the refreshed PhonePe Pulse dataset using Python, pandas, NumPy, Matplotlib, Seaborn, scikit-learn and XGBoost. A reproducible Jupyter notebook discovers and processes the source JSON files, validates the resulting tables, performs exploratory data analysis, evaluates forecasting models and exports the analytical outputs. A Streamlit application presents the exported data through interactive charts, filters and geographic views.

> **Project status:** Streamlit is the only active dashboard. The previous React/Vite website and its static deployment workflow have been retired and moved to local recovery archives. The dashboard reads the notebook's exported CSV files directly; there is no website JSON-export step.

> **Data scope:** The analysis uses the refreshed official PhonePe Pulse JSON release in the local `PhonePe/pulse` repository clone. The notebook discovers the quarters available in that clone rather than applying a fixed end date. The project snapshot previously validated covered **2018 Q1–2026 Q2**; the actual coverage is determined by the source files present when the notebook is run. Do not append the older six-CSV course release to this time series: the refreshed release restates historical data and definitions. **TPV means total payment value, not PhonePe revenue.**

---

## Contents

- [Project overview](#project-overview)
- [What the project does](#what-the-project-does)
- [Architecture and data flow](#architecture-and-data-flow)
- [Data source and analytical scope](#data-source-and-analytical-scope)
- [Notebook workflow](#notebook-workflow)
- [Data-quality checks](#data-quality-checks)
- [Exploratory analysis](#exploratory-analysis)
- [Forecasting and model evaluation](#forecasting-and-model-evaluation)
- [Exported datasets and outputs](#exported-datasets-and-outputs)
- [Streamlit dashboard](#streamlit-dashboard)
- [Project structure](#project-structure)
- [Environment setup](#environment-setup)
- [Run the complete analysis](#run-the-complete-analysis)
- [Run the Streamlit dashboard](#run-the-streamlit-dashboard)
- [Deploy to Streamlit Community Cloud](#deploy-to-streamlit-community-cloud)
- [Validation utilities](#validation-utilities)
- [Definitions and interpretation guidance](#definitions-and-interpretation-guidance)
- [Known limitations](#known-limitations)
- [Reproducibility and data updates](#reproducibility-and-data-updates)
- [Attribution](#attribution)

## Project overview

PhonePe Pulse publishes aggregated information about digital payment activity in India. This project turns the available public data into a consistent analytical dataset and an interactive dashboard for exploring changes across time, payment categories and geographies.

The workflow is intentionally separated into two parts:

1. **Analysis and data preparation:** The notebook is the single source of cleaning, transformation, validation, exploratory analysis and model evaluation.
2. **Presentation:** Streamlit reads the notebook's exported tables and presents them. It does not independently rebuild the analytical dataset from raw JSON.

This separation makes the analytical outputs reproducible and prevents the dashboard from depending on multiple competing data pipelines.

## What the project does

### Data engineering

- Discovers available JSON files across the official Aggregated, Map and Top source families.
- Reads and standardises transaction, registered-user and registered-merchant measures.
- Preserves original source labels while creating separate normalised keys for analysis and joins.
- Uses state context in district keys to avoid collisions between districts with the same name.
- Builds consistent country-quarter, state-quarter, district-quarter and category-level analytical tables.
- Exports the cleaned tables as CSV files for downstream use.

### Exploratory and business analysis

The notebook examines:

- National transaction count and payment-value trends.
- Quarter-on-quarter and year-on-year growth.
- Transaction category mix and category share over time.
- Average payment value per transaction.
- Registered-user and registered-merchant trends.
- State and district performance rankings.
- Geographic activity relationships and concentration.
- Quarterly seasonality and source coverage.
- Published Top rankings compared with the corresponding Map data.
- Correlations between national metrics and between their year-on-year growth rates.
- Twenty descriptive business questions with calculated answers.

### Forecasting experiments

The notebook builds a district-quarter modelling dataset and compares classification and regression approaches for next-quarter district transaction activity. These are analytical experiments, not production forecasts. Details and limitations are described in [Forecasting and model evaluation](#forecasting-and-model-evaluation).

## Architecture and data flow

```text
Official PhonePe Pulse JSON repository
(data_sources/phonepe-pulse/)
                 |
                 v
     Jupyter analysis notebook
(notebooks/PhonePe_Pulse_Notebook.ipynb)
                 |
       +---------+----------+
       |         |          |
       v         v          v
 cleaned_data  charts  model_results
       |         |          |
       +---------+----------+
                 |
                 v
       Streamlit dashboard
       (streamlit_app/app.py)
```

### Single source of analytical truth

- `data_sources/phonepe-pulse/` is the local input source for the notebook. It is excluded from the public Git repository; the notebook can locate or clone the official repository when needed.
- `outputs/cleaned_data/` contains the canonical CSV exports.
- `outputs/charts/` contains notebook-generated EDA and model diagnostic figures.
- `outputs/model_results/` contains model comparison tables, feature-importance outputs, training summaries, and next-quarter estimates.
- `streamlit_app/geo-data/` contains the GeoJSON boundary assets used to draw the dashboard maps. These are geometry assets, not a source of transaction or payment metrics.
- `streamlit_app/app.py` reads the prepared data and displays the dashboard.

After rerunning the notebook, there is no additional data-export command for the dashboard. Streamlit reads the refreshed `outputs/cleaned_data/` files directly.

## Data source and analytical scope

### Official source

The notebook uses the official [PhonePe Pulse GitHub repository](https://github.com/PhonePe/pulse). Its data is organised into three source families:

| Source family | Purpose in this project |
|---|---|
| **Aggregated** | Category-level transaction counts and aggregated registered-user and registered-merchant measures. |
| **Map** | State- and district-level transaction counts, payment values, and registered-user and registered-merchant measures. |
| **Top** | Published ranked subsets for selected metrics and geographies; used for ranking analysis and comparison with Map data. |

The notebook discovers the year and quarter from the source paths. It processes the periods found in the local repository clone, including newly available periods after that clone is updated.

### Source boundary

The refreshed PhonePe release is treated as one consistent time series. The earlier six course CSV files (2018–2022) are not appended to it. Combining the two releases could mix different historical values or definitions and produce misleading trend analysis.

The notebook also avoids manufacturing measures that the source does not publish. For example, category-level transaction counts may be present when category-level TPV is not; category TPV is not estimated from national or state totals.

## Notebook workflow

The main notebook is:

```text
notebooks/PhonePe_Pulse_Notebook.ipynb
```

Run its cells from top to bottom. The workflow is organised into the following stages:

| Stage | Work performed |
|---|---|
| Environment and source discovery | Load analysis libraries, locate the local source clone and inspect the available JSON files and quarters. |
| Data loading and cleaning | Read Aggregated, Map and Top records; standardise numeric values, labels and geographic keys. |
| Analytical table construction | Build country-quarter, state-quarter, district-quarter, category and ranking tables. |
| Data validation and reconciliation | Check source parsing, duplicates, invalid numeric values, coverage and agreement between related totals. |
| Exploratory data analysis | Calculate descriptive statistics, trends, growth rates, category mix, geographic rankings, concentration, seasonality and correlations. |
| Business questions | Calculate answers to twenty descriptive questions from the prepared tables. |
| Feature engineering | Build the district-quarter modelling panel with lagged and growth-related predictors. |
| Model evaluation | Apply chronological holdout evaluation, compare models with simple baselines and inspect diagnostics. |
| Results and export | Save cleaned data, charts, model comparisons, feature importance, training summaries and district estimates. |

The notebook is designed to use the full range of periods available in the local clone. It does not silently restrict the analysis to the older 2018–2022 course dataset.

## Data-quality checks

The notebook records checks in `outputs/cleaned_data/quality_checks.csv` and produces a state-versus-district reconciliation table. Checks include:

- Whether discovered JSON source files can be read successfully.
- Duplicate analytical keys in the main tables.
- Non-negative transaction counts and payment amounts where applicable.
- Aggregated category transaction counts compared with state Map transaction totals.
- State-level transaction totals compared with summed district records.
- Registered-user and registered-merchant totals compared across the available country and state source measures.
- Source-file and quarter coverage across the source families.

A source record and a geographic polygon are different things. A district may exist in the PhonePe JSON but fail to match an external boundary feature. That is a geography-join or boundary-coverage issue, not proof that the PhonePe record is missing.

Validation statuses should be reviewed with the observed values, expected values and notes in the exported quality table. A flagged record is a prompt for investigation, not automatically a data error.

## Exploratory analysis

The notebook includes descriptive, temporal, category and geographic analysis. Key outputs include:

- National transaction and payment-value time series.
- YoY and QoQ growth comparisons.
- Category volume and share analysis.
- Average ticket-value trends.
- Registered-user and merchant-base trends.
- Latest-period state and district rankings.
- State and district transaction-value concentration.
- Geographic activity ratios, interpreted as broad indicators rather than unique-user engagement measures.
- Within-year quarterly seasonality comparisons.
- Published Top ranking comparisons with Map records.
- District record coverage across available quarters.
- Correlation tables and heatmaps for national metric levels and YoY growth rates.

Correlation is used to describe linear association. It does not demonstrate that one metric causes another.

## Forecasting and model evaluation

The notebook includes two supervised learning tasks at the district-quarter level.

### Classification

Predict whether a district's transaction count will be higher in the next quarter than in the current quarter. The notebook compares:

- Logistic Regression
- Random Forest Classifier
- XGBoost Classifier

The model results are compared with simple classification baselines, including a majority-class baseline and a previous-quarter/previous-growth reference.

### Regression

Estimate a district's next-quarter transaction count. The notebook compares:

- Ridge Regression
- Random Forest Regressor
- XGBoost Regressor

The regression target is log-transformed during modelling to reduce the influence of very large district counts. Results are compared with a simple baseline that carries the current-quarter transaction count forward.

### Time-based evaluation

- Features are built from the current and preceding periods; targets refer to the following quarter.
- The final four labelled target quarters are held out chronologically for final evaluation.
- The observations are not randomly shuffled across time.
- Missing numeric features are handled using training-set medians, and linear models use feature scaling where required.
- Model comparisons include holdout metrics and diagnostic plots. Feature importance is reviewed for the selected models.
- Selected models are refit on labelled history to generate estimates for the quarter after the latest available source period.

The resulting estimates are model outputs, not published PhonePe figures. The historical time span is limited, district observations are not necessarily independent, and holdout performance should not be interpreted as proof of production forecasting capability. Always compare a model with its baseline; a more complex model is not automatically better.

Serialized estimator files (`.joblib`/`.pkl`) are excluded from the public Git repository by default. The active Streamlit dashboard displays the exported result tables and does not load those serialized training artifacts.

## Exported datasets and outputs

The notebook writes its outputs into three folders directly under the project root:

```text
outputs/
├── charts/
├── cleaned_data/
└── model_results/
```

### Core cleaned datasets

| File | Grain and contents |
|---|---|
| `country_quarterly.csv` | Country × quarter. National transaction count, TPV, registered users, registered merchants and average ticket value, where available. |
| `country_categories.csv` | Geography × quarter × category. Published transaction counts by category. |
| `state_quarterly.csv` | State × quarter. Transaction count, TPV, registered users, registered merchants and category-share measures, where available. |
| `district_quarterly.csv` | State × district × quarter. District transaction count, TPV, registered users and registered merchants, where available. |
| `top_rankings.csv` | Metric × period × rank × geography. Published state and district ranking records. |

### Quality, inventory and EDA tables

| File | Contents |
|---|---|
| `source_inventory.csv` | Inventory of valid discovered source JSON files and their period/geography information. |
| `source_coverage_summary.csv` | File counts, unique quarters, state coverage and period range grouped by source section, metric and scope. |
| `quality_checks.csv` | Data-quality and reconciliation checks, including observed/expected values and status. |
| `state_district_reconciliation.csv` | State totals compared with the summed district-level records. |
| `eda_business_answers.csv` | Calculated answers to the notebook's descriptive business questions. |
| `ranking_comparison_latest.csv` | Comparison of published Top rankings with corresponding Map-derived rankings for matching measures and periods. |
| `latest_quarter_iqr_review.csv` | Latest-quarter state and district transaction-count records flagged for IQR review. Flags are candidates for review, not confirmed errors. |
| `national_summary_statistics.csv` | Descriptive statistics and missing-value counts for selected national measures. |
| `national_level_correlation_matrix.csv` | Pearson correlations between selected national metric levels. |
| `national_growth_correlation_matrix.csv` | Pearson correlations between selected national YoY growth rates. |

### Model results

`outputs/model_results/` contains the classification and regression model-comparison tables, next-quarter district estimates, feature-importance outputs, training summary and locally saved serialized models. The binary estimator files are intentionally ignored by Git; tabular model results and estimates are the shareable analytical outputs.

### Charts

`outputs/charts/` contains the notebook-generated EDA figures and model diagnostics, including time-series charts, category and geographic comparisons, correlation heatmaps, confusion matrices, ROC curves, actual-versus-predicted charts and feature-importance plots where generated.

## Streamlit dashboard

The only active dashboard entry point is:

```text
streamlit_app/app.py
```

The application reads prepared CSV tables from `outputs/cleaned_data/` and uses the GeoJSON files in `streamlit_app/geo-data/` for geographic rendering. It provides an interactive presentation layer for the project’s overview, transaction/user/merchant analysis and geographic comparisons. The app's charts and map views are based on the notebook outputs; it does not rerun the notebook's cleaning or model-training workflow when a visitor opens the dashboard.

### Dashboard dependencies

The deployment-specific dependencies are pinned in:

```text
streamlit_app/requirements.txt
```

This keeps the Streamlit runtime requirements separate from the broader notebook and modelling dependencies in the root `requirements.txt`.

## Project structure

The public repository should contain the active Streamlit project and its prepared outputs. Local environments, the source JSON clone and recovery archives are not part of the public deployment.

```text
phonepe-pulse-analytics/
├── .streamlit/
│   └── config.toml              # Project-level Streamlit configuration
├── .gitignore
├── .python-version              # Supported Python version: 3.11.9
├── README.md
├── requirements.txt             # Notebook and analysis dependencies
├── notebooks/
│   └── PhonePe_Pulse_Notebook.ipynb
├── outputs/
│   ├── charts/                  # Notebook-generated charts
│   ├── cleaned_data/            # Canonical CSV exports used by Streamlit
│   └── model_results/           # Model comparisons and forecast outputs
├── streamlit_app/
│   ├── .streamlit/              # App-specific Streamlit configuration, if used
│   ├── geo-data/                # State and district GeoJSON map boundaries
│   ├── static/                  # Local static assets used by the app
│   ├── app.py                   # Streamlit application entry point
│   ├── README.md                # App-specific notes
│   └── requirements.txt         # Streamlit runtime dependencies
├── scripts/
│   ├── audit_phonepe_boundaries_v12.py
│   ├── audit_phonepe_state_quarters_v12.py
│   ├── smoke_test_streamlit_data.py
│   └── validate_official_dataset.py
├── docs/                        # Project documentation and audit notes
└── images/                      # Project visual assets
```

The following are local-only or intentionally not published:

- `.venv/` and `.venv_streamlit/`: local Python virtual environments.
- `data_sources/phonepe-pulse/`: local clone of the official source repository; the notebook can locate or clone it when running the analysis.
- `_archive_legacy_20261129/` and `_archive_website_20261129/`: local recovery archives of retired files and the former website.
- `mlruns/`: local experiment-tracking artifacts.
- `outputs/model_results/*.joblib` and `*.pkl`: serialized estimator binaries.
- `__pycache__/`, `.pytest_cache/`, notebook checkpoints and other generated caches.
- `.streamlit/secrets.toml` and `.env` files: local secrets must never be committed.

## Environment setup

Python **3.11.9** is the supported project runtime, as recorded in `.python-version`.

The project uses separate environments for notebook analysis and the Streamlit dashboard. This avoids installing the full modelling stack just to run the dashboard.

### Notebook and analysis environment

From the project root in Windows PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r .\requirements.txt
```

Select the `.venv` Python interpreter/kernel when opening the notebook in VS Code or Jupyter.

### Streamlit environment

```powershell
py -3.11 -m venv .venv_streamlit
.\.venv_streamlit\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r .\streamlit_app\requirements.txt
```

The app-specific requirements file defines compatible version ranges for the dashboard packages. At the most recent local environment check, the installed versions were Streamlit 1.67.0, pandas 2.3.3, Plotly 6.9.0 and PyDeck 0.9.3. The broader root `requirements.txt` supports notebook analysis, statistical work and model evaluation; it is not needed just to run the dashboard.

## Run the complete analysis

### 1. Obtain or update the official source clone

The notebook looks for a local PhonePe Pulse clone under `data_sources/phonepe-pulse/`. If it is not present, the notebook setup can clone the official repository when the environment has Git and internet access.

To create the clone manually from the project root:

```powershell
git clone --depth 1 https://github.com/PhonePe/pulse.git .\data_sources\phonepe-pulse
```

To update an existing clone before rerunning the notebook:

```powershell
git -C .\data_sources\phonepe-pulse pull
```

The notebook does not automatically pull the latest remote changes. Update the local clone when you want to include newly published PhonePe periods.

### 2. Run the notebook from top to bottom

Open `notebooks/PhonePe_Pulse_Notebook.ipynb`, select the `.venv` kernel and run all cells in order. The notebook reads the local source JSON and refreshes:

- `outputs/cleaned_data/`
- `outputs/charts/`
- `outputs/model_results/`

Run the full notebook when the source data or analysis needs to be refreshed. Running only selected cells may leave output folders with files from an earlier run.

### 3. Launch the dashboard

After the notebook has completed successfully, start Streamlit using the steps in [Run the Streamlit dashboard](#run-the-streamlit-dashboard). The dashboard reads the regenerated CSV outputs directly.

## Run the Streamlit dashboard

From the project root:

```powershell
.\.venv_streamlit\Scripts\python.exe -m streamlit run .\streamlit_app\app.py --server.port 8502
```

Then open:

```text
http://localhost:8502
```

To stop the local server, press `Ctrl+C` in the terminal running Streamlit.

The dashboard expects the prepared CSV exports and its map boundary assets to be present in the repository. It does not need the full source JSON clone to serve an already-prepared dashboard.

## Deploy to Streamlit Community Cloud

The project is structured for deployment from GitHub using Streamlit Community Cloud. Community Cloud executes the app from the repository root. For an entrypoint in a subdirectory, the dependency file can be in the repository root or beside the entrypoint; this project keeps the dashboard dependencies beside `streamlit_app/app.py`. The root `.streamlit/config.toml` is the project-level configuration, and the app-level `.streamlit/config.toml` can override it. See the official [file organization guide](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/file-organization) and [dependency guide](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/app-dependencies).

1. Push the cleaned project to the GitHub repository.
2. Open [Streamlit Community Cloud](https://share.streamlit.io/) and sign in with the GitHub account that can access the repository.
3. Create a new app and select the repository, branch and app file path below.
4. In Advanced settings, select Python 3.11 if the version selector is shown.
5. Deploy the app and review the build logs if dependency installation or startup fails. For deployment field details, see Streamlit's [deployment guide](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy).

| Setting | Value |
|---|---|
| GitHub repository | `T3MP35TT/phonepe-pulse-analytics` |
| Branch | `main` |
| Main file path | `streamlit_app/app.py` |
| Python version | `3.11` |
| Dashboard dependencies | `streamlit_app/requirements.txt` |

### Deployment checklist

Before deploying, confirm that the GitHub repository contains:

- `streamlit_app/app.py` and `streamlit_app/requirements.txt`.
- `outputs/cleaned_data/` and all CSV files required by the app.
- `streamlit_app/geo-data/` with the state and district boundary GeoJSON files.
- Required files under `streamlit_app/static/` and `images/`.
- `.streamlit/config.toml`, if the project-level configuration is used.

Do not commit local virtual environments, archive folders, `.env` files, `secrets.toml`, local MLflow runs or unnecessary model binaries. If the app uses an external credential in the future, configure it using Streamlit Community Cloud Secrets rather than hard-coding it or committing it to Git.

The dashboard is served from the committed prepared exports. Updating the raw source clone on a local machine does not automatically refresh the deployed app: rerun the notebook, commit the updated output files and push the changes to GitHub.

## Validation utilities

The `scripts/` directory includes project-specific checks. Run them from the project root with the appropriate Python environment:

```powershell
# Validate the official source dataset and its expected coverage.
.\.venv\Scripts\python.exe .\scripts\validate_official_dataset.py

# Audit geographic boundary matching and coverage.
.\.venv\Scripts\python.exe .\scripts\audit_phonepe_boundaries_v12.py
.\.venv\Scripts\python.exe .\scripts\audit_phonepe_state_quarters_v12.py

# Smoke-test the prepared data used by Streamlit.
.\.venv_streamlit\Scripts\python.exe .\scripts\smoke_test_streamlit_data.py
```

Run a check when you need that particular validation. Normal dashboard startup does not require running the retired `data_build/build_all.py` pipeline.

## Definitions and interpretation guidance

| Term | Meaning in this project | Interpretation note |
|---|---|---|
| **Transaction count** | Number of transactions reported by the relevant PhonePe source measure. | A transaction flow for the reported period. |
| **TPV / payment value** | Total transaction amount in Indian rupees. | This is payment value, not PhonePe revenue, net revenue, profit or GMV recognised by PhonePe. |
| **Average ticket value** | TPV divided by transaction count when both values are available. | Average value per reported transaction; not a customer-level average. |
| **Registered users** | Cumulative registered-user counts as reported in the source. | Period-to-period changes in cumulative counts are not an event-level acquisition log or a count of unique active users. |
| **Registered merchants** | Cumulative registered-merchant counts as reported in the source. | Interpret as a reported registered base, not a count of merchants transacting in that quarter. |
| **Category share** | A category's transaction count divided by the relevant total when available. | Category amount/TPV is not inferred when not published. |
| **QoQ growth** | Current quarter compared with the immediately preceding quarter. | Seasonal patterns may affect quarter-to-quarter comparisons. |
| **YoY growth** | Current quarter compared with the same quarter one year earlier. | Helps compare like quarters but does not remove all structural changes. |
| **Transactions per registered user** | Transaction count divided by registered-user count, where available. | A broad ratio, not a measure of unique active-user frequency. |
| **District identity** | State plus normalised district label. | District name alone may not uniquely identify a geography. |
| **IQR outlier flag** | A statistical flag for unusually high or low values relative to the distribution. | It is a review candidate, not proof of an error or fraud. |
| **Correlation** | Pearson linear association between selected variables. | Correlation does not establish causation. |

## Known limitations

- The public source is aggregated and anonymized. It does not contain individual payment records, customer-level histories or merchant-level transaction records.
- Category transaction counts are available, but category-level TPV is not consistently published. The project does not infer it from overall TPV.
- Registered-user and registered-merchant values are cumulative base measures and should not be interpreted as period transaction flows.
- The Top source family contains ranked subsets. Use the Map tables for full geographic analysis rather than treating Top records as a complete geography dataset.
- PhonePe's published district names and external boundary datasets may differ because of spelling, naming conventions or administrative-boundary changes. Boundary matching needs its own audit.
- Geographic polygons are display geometry. A map boundary does not create or validate a PhonePe metric record.
- Some source metrics or geographies may be absent for particular periods. Missing values are retained rather than filled with invented observations.
- Forecasting results depend on the historical period, feature availability and model assumptions. They are not official PhonePe forecasts and are not guaranteed to predict future activity.
- Model performance must be interpreted relative to simple baselines and the chronological holdout period. A complex model is not automatically more useful than a baseline.

## Reproducibility and data updates

For a repeatable refresh:

1. Update the local `data_sources/phonepe-pulse/` clone if new PhonePe source periods are to be included.
2. Use Python 3.11 and the notebook environment defined by the root `requirements.txt`.
3. Run the notebook from top to bottom.
4. Review source coverage and quality-check outputs, including any `REVIEW` statuses.
5. Confirm that all three output folders have been refreshed.
6. Run the Streamlit smoke test.
7. Commit and push the updated CSVs, charts and model result tables to GitHub.
8. Streamlit Community Cloud will rebuild the app from the updated repository.

The official JSON clone, local virtual environments, recovery archives and MLflow tracking store are kept outside the public Git repository. The published dashboard uses the cleaned outputs and included GeoJSON assets.

## Attribution

This is an independent educational analytics project and is **not affiliated with or endorsed by PhonePe**. The source data is attributed to the [official PhonePe Pulse repository](https://github.com/PhonePe/pulse). Please review the source repository's terms and attribution requirements before redistributing data.

The dashboard also uses GeoJSON boundary files stored in `streamlit_app/geo-data/`. Review the provenance and applicable terms for those geographic assets before redistribution or public deployment.
