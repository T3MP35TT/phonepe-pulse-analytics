# PHONEPE_OVERVIEW_CARD_TYPOGRAPHY_V22: installed
# PHONEPE_OVERVIEW_CLICKABLE_CARDS_V21: installed
# PHONEPE_OVERVIEW_EXPLORE_ABOVE_MAP_V20: installed
# PHONEPE_OVERVIEW_MAP_V19: shared Canvas map available on Overview.
# PHONEPE_LAYOUT_BRANDING_V18: donut + ranking aligned; map full-width; local logo used.
from __future__ import annotations
import json, os, re, math
from pathlib import Path
from typing import Any
import pandas as pd
import plotly.express as px
import pydeck as pdk
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="PhonePe Pulse", page_icon="📱", layout="wide")
st.markdown('''<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
html,body,[class*="css"]{font-family:Inter,sans-serif}.stApp{background:#090511;color:#f5f0ff}
[data-testid="stSidebar"]{background:#160d27;border-right:1px solid #35204f}
[data-testid="stMetric"]{background:linear-gradient(145deg,#1c1030,#140b23);border:1px solid #382152;padding:15px 17px;border-radius:13px}
[data-testid="stMetricLabel"]{color:#bbaad5}[data-testid="stMetricValue"]{color:white;white-space:normal;overflow-wrap:anywhere}
[data-testid="stMetricValue"] div{font-size:clamp(1.15rem,1.85vw,2.05rem)!important;line-height:1.12!important;white-space:normal!important;overflow-wrap:anywhere!important}
[data-testid="stMetricDelta"]{white-space:normal}
.pulse-title{font-size:1.65rem;font-weight:800;letter-spacing:-.04em;color:#fff}
.pulse-sub{color:#a98bff;font-size:.75rem;letter-spacing:.14em;text-transform:uppercase;margin-bottom:1.1rem}
.small-note{color:#a99abd;font-size:.8rem}h2,h3{color:#f5f0ff}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#180e2a 0%,#11091f 100%);border-right:1px solid #392653}
[data-testid="stSidebar"] .block-container{padding-top:1.35rem}
.sidebar-brand{font-size:1.12rem;font-weight:800;letter-spacing:-.035em;color:#fff;padding:.45rem .2rem .15rem}
.sidebar-kicker{font-size:.62rem;letter-spacing:.16em;color:#a98bff;font-weight:700;padding:0 .2rem 1.5rem}
.sidebar-section-label,.main-filter-heading{font-size:.66rem;letter-spacing:.14em;color:#a995c7;font-weight:800;margin:.2rem 0 .65rem}
[data-testid="stSidebar"] .stButton{margin:.22rem 0}
[data-testid="stSidebar"] .stButton>button{width:100%;height:2.75rem;justify-content:flex-start;text-align:left;border-radius:11px;border:1px solid #38264f;background:#1b112d;color:#d9cbea;font-weight:650;padding:.55rem .85rem;transition:all .15s ease}
[data-testid="stSidebar"] .stButton>button:hover{border-color:#9b69ff;background:#29183f;color:#fff}
[data-testid="stSidebar"] .stButton>button[kind="primary"]{background:linear-gradient(100deg,#7137d8,#8b4cf0);border-color:#a77aff;color:#fff;box-shadow:0 5px 16px #5a2ca544}
.sidebar-bottom-note{border-top:1px solid #38264f;margin-top:1.4rem;padding-top:1rem;color:#9887ad;font-size:.72rem;line-height:1.5}
.main-filter-heading{margin:.6rem 0 .45rem;color:#a98bff}
[data-testid="stHorizontalBlock"] [data-testid="stSelectbox"] label{font-size:.76rem;color:#bcaed0;font-weight:650}
[data-testid="stHorizontalBlock"] [data-testid="stSelectbox"] div[data-baseweb="select"]>div{background:#1a102b;border:1px solid #46305e;border-radius:10px;min-height:2.7rem}
.module-card{border:1px solid #392653;background:linear-gradient(145deg,#1c1030,#140b23);border-radius:13px;padding:1rem;min-height:88px}
.module-card-title{font-weight:800;color:#fff;font-size:1rem;margin-bottom:.3rem}
.module-card-note{font-size:.76rem;color:#ae9ac6}
/* Overview charts are grouped as individual, purple themed cards. */
[class*="st-key-overview-chart-"]{background:linear-gradient(145deg,#171023 0%,#110b1b 100%);border:1px solid #49305f;border-radius:16px;padding:1rem 1.05rem .9rem;box-shadow:0 8px 24px rgba(0,0,0,.16);height:100%}
[class*="st-key-overview-chart-"] [data-testid="stAlert"]{background:#291735!important;border:0;border-left:4px solid #a77aff;border-radius:0 10px 10px 0;color:#f3eaff;padding:.8rem 1rem;margin:.7rem 0 0;box-shadow:none}
[class*="st-key-overview-chart-"] [data-testid="stAlert"] *{background-color:transparent!important}
[class*="st-key-overview-chart-"] [data-testid="stAlert"] p{color:#f3eaff;font-size:.88rem;line-height:1.55;margin:.1rem 0}
[class*="st-key-overview-chart-"] [data-testid="stAlert"] svg{fill:#c5a2ff;color:#c5a2ff}
[class*="st-key-overview-chart-"] [data-testid="stAlert"] strong{color:#d9a8ff;font-size:.8rem;letter-spacing:.04em}
.st-key-overview-hero{background:linear-gradient(115deg,#291421 0%,#1a1020 72%);border:1px solid #69405b;border-radius:17px;padding:1.15rem 1.35rem;margin:.1rem 0 1.2rem}
.st-key-page-hero{background:linear-gradient(115deg,#291421 0%,#1a1020 72%);border:1px solid #69405b;border-radius:17px;padding:1.15rem 1.35rem;margin:.1rem 0 1.2rem}
.overview-kicker{color:#e6a0c5;font-size:.68rem;font-weight:800;letter-spacing:.15em;margin-bottom:.55rem}
.overview-hero-title{font-size:2.1rem;font-weight:800;letter-spacing:-.04em;color:#fff;line-height:1.15}
.overview-hero-copy{color:#dbcbd8;font-size:.98rem;margin-top:.55rem}
.overview-hero-rule{width:3rem;height:4px;border-radius:4px;background:#a77aff;margin-top:1rem}
.st-key-overview-filter-panel,.st-key-overview-confidence,.st-key-overview-scope-summary,.st-key-overview-section-state-snapshot,.st-key-overview-section-business-signals,.st-key-overview-section-trends,.st-key-overview-section-mix,.st-key-overview-section-footprint,.st-key-overview-section-map{background:#120d19;border:1px solid #403344;border-radius:14px;padding:1rem 1.05rem;margin:.75rem 0 1rem}
.st-key-overview-filter-panel h3,.st-key-overview-scope-summary h3,.st-key-overview-confidence h3{margin-top:.15rem}
.st-key-overview-confidence{background:linear-gradient(110deg,#1c1420,#17111c);padding:.8rem 1rem}
.st-key-overview-confidence p{line-height:1.6}
.st-key-page-filter-panel,[class*="st-key-page-section-"]{background:#120d19;border:1px solid #403344;border-radius:14px;padding:1rem 1.05rem;margin:.75rem 0 1rem}
.st-key-page-filter-panel h3,[class*="st-key-page-section-"] h3{margin-top:.15rem}
.st-key-page-section-summary [data-testid="stMetric"]{min-height:108px;background:linear-gradient(145deg,#2a1927,#201421);border-color:#57364e}
[class*="st-key-page-chart-"]{background:linear-gradient(145deg,#171023 0%,#110b1b 100%);border:1px solid #49305f;border-radius:14px;padding:.9rem 1rem;box-shadow:0 6px 18px rgba(0,0,0,.14);height:100%}
.st-key-overview-scope-summary [data-testid="stMetric"]{min-height:108px;background:linear-gradient(145deg,#2a1927,#201421);border-color:#57364e}
.st-key-overview-section-business-signals [data-testid="stHorizontalBlock"]>div{background:#19111e;border:1px solid #38283e;border-radius:11px;padding:.8rem .9rem}
.st-key-overview-section-trends>div>div>h3,.st-key-overview-section-mix>div>div>h3,.st-key-overview-section-footprint>div>div>h3,.st-key-overview-section-map>div>div>h3{margin-top:.1rem}
/* PHONEPE_OVERVIEW_CLICKABLE_CARDS_V21 */
.st-key-overview-card-transactions [data-testid="stButton"] > button,
.st-key-overview-card-users [data-testid="stButton"] > button,
.st-key-overview-card-merchants [data-testid="stButton"] > button {
    width: 100%;
    min-height: 112px;
    height: 112px;
    display: flex;
    align-items: flex-start;
    justify-content: flex-start;
    text-align: left;
    white-space: pre-wrap;
    padding: 1.05rem 1.1rem;
    border: 1px solid #49305f;
    border-radius: 14px;
    background: linear-gradient(145deg, #211432 0%, #160d25 100%);
    color: #f5efff;
    box-shadow: 0 5px 16px rgba(0, 0, 0, 0.13);
    transition: transform .16s ease, border-color .16s ease,
                background .16s ease, box-shadow .16s ease;
}
.st-key-overview-card-transactions [data-testid="stButton"] > button p,
.st-key-overview-card-users [data-testid="stButton"] > button p,
.st-key-overview-card-merchants [data-testid="stButton"] > button p {
    width: 100%;
    text-align: left;
    line-height: 1.5;
}
.st-key-overview-card-transactions [data-testid="stButton"] > button:hover,
.st-key-overview-card-users [data-testid="stButton"] > button:hover,
.st-key-overview-card-merchants [data-testid="stButton"] > button:hover {
    transform: translateY(-3px);
    border-color: #b58aff;
    background: linear-gradient(145deg, #34204e 0%, #211432 100%);
    color: #ffffff;
    box-shadow: 0 11px 24px rgba(113, 55, 216, 0.25);
}
.st-key-overview-card-transactions [data-testid="stButton"] > button:focus-visible,
.st-key-overview-card-users [data-testid="stButton"] > button:focus-visible,
.st-key-overview-card-merchants [data-testid="stButton"] > button:focus-visible {
    outline: 2px solid #c7a6ff;
    outline-offset: 3px;
}
.st-key-overview-card-transactions [data-testid="stButton"] > button:active,
.st-key-overview-card-users [data-testid="stButton"] > button:active,
.st-key-overview-card-merchants [data-testid="stButton"] > button:active {
    transform: translateY(-1px);
}

/* PHONEPE_OVERVIEW_CARD_TYPOGRAPHY_V22 */
/* Only the three clickable Explore cards are affected. */
.st-key-overview-card-transactions [data-testid="stButton"] > button,
.st-key-overview-card-users [data-testid="stButton"] > button,
.st-key-overview-card-merchants [data-testid="stButton"] > button {
    min-height: 124px !important;
    height: 124px !important;
    align-items: flex-start !important;
    justify-content: center !important;
    text-align: left !important;
    padding: 1.15rem 1.25rem !important;
}
.st-key-overview-card-transactions [data-testid="stButton"] > button [data-testid="stMarkdownContainer"],
.st-key-overview-card-users [data-testid="stButton"] > button [data-testid="stMarkdownContainer"],
.st-key-overview-card-merchants [data-testid="stButton"] > button [data-testid="stMarkdownContainer"] {
    width: 100% !important;
    text-align: left !important;
}
.st-key-overview-card-transactions [data-testid="stButton"] > button p,
.st-key-overview-card-users [data-testid="stButton"] > button p,
.st-key-overview-card-merchants [data-testid="stButton"] > button p {
    width: 100% !important;
    text-align: left !important;
    line-height: 1.4 !important;
}
.st-key-overview-card-transactions [data-testid="stButton"] > button p:first-child,
.st-key-overview-card-users [data-testid="stButton"] > button p:first-child,
.st-key-overview-card-merchants [data-testid="stButton"] > button p:first-child {
    margin: 0 0 .5rem 0 !important;
    line-height: 1.15 !important;
}
.st-key-overview-card-transactions [data-testid="stButton"] > button p:first-child strong,
.st-key-overview-card-users [data-testid="stButton"] > button p:first-child strong,
.st-key-overview-card-merchants [data-testid="stButton"] > button p:first-child strong {
    display: inline-block !important;
    color: #ffffff !important;
    font-size: 1.35rem !important;
    font-weight: 850 !important;
    line-height: 1.15 !important;
    letter-spacing: -.025em !important;
}
.st-key-overview-card-transactions [data-testid="stButton"] > button p:not(:first-child),
.st-key-overview-card-users [data-testid="stButton"] > button p:not(:first-child),
.st-key-overview-card-merchants [data-testid="stButton"] > button p:not(:first-child) {
    color: #cbb8ef !important;
    font-size: .94rem !important;
    font-weight: 450 !important;
    line-height: 1.4 !important;
}
@media (max-width: 760px) {
    .st-key-overview-card-transactions [data-testid="stButton"] > button,
    .st-key-overview-card-users [data-testid="stButton"] > button,
    .st-key-overview-card-merchants [data-testid="stButton"] > button {
        min-height: 108px !important;
        height: 108px !important;
        padding: .9rem !important;
    }
    .st-key-overview-card-transactions [data-testid="stButton"] > button p:first-child strong,
    .st-key-overview-card-users [data-testid="stButton"] > button p:first-child strong,
    .st-key-overview-card-merchants [data-testid="stButton"] > button p:first-child strong {
        font-size: 1.16rem !important;
    }
}

</style>''', unsafe_allow_html=True)

METRICS = {"Transactions":"transaction", "Users":"user", "Merchants":"merchant"}
QNAME = {1:"Q1",2:"Q2",3:"Q3",4:"Q4"}
PROJECT_ROOT = Path(__file__).resolve().parents[1]
GEO_DATA_DIR = Path(__file__).resolve().parent / "geo-data"


def norm(value: Any) -> str:
    s = str(value or "").strip().lower().replace("&", " and ")
    s = re.sub(r"[^a-z0-9]+", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return {"orissa":"odisha","pondicherry":"puducherry","uttaranchal":"uttarakhand",
            "nct of delhi":"delhi","national capital territory of delhi":"delhi",
            "jammu and kashmir":"jammu kashmir"}.get(s,s)


def norm_district(value: Any) -> str:
    """Normalize district labels across PhonePe and boundary-source naming."""
    tokens = norm(value).split()
    tokens = [t for t in tokens if t not in {"district", "dist"}]
    # Older boundary files often suffix Delhi district names with "Delhi".
    if tokens and tokens[-1] == "delhi":
        tokens = tokens[:-1]
    aliases = {
        "bangalore urban": "bengaluru urban",
        "gurgaon": "gurugram",
    }
    key = " ".join(tokens)
    return aliases.get(key, key)


def num(x: Any) -> float:
    try: return float(x) if x not in (None, "") else 0.0
    except (ValueError,TypeError): return 0.0


def find_data_root(text: str = "") -> Path | None:
    """Return the notebook's cleaned-data folder. No raw-data fallback is used."""
    configured = os.getenv("PHONEPE_CLEANED_DATA", "").strip()
    candidates = [Path(configured).expanduser()] if configured else []
    candidates.append(PROJECT_ROOT / "outputs" / "cleaned_data")
    required = [
        "country_quarterly.csv", "country_categories.csv", "state_quarterly.csv",
        "district_quarterly.csv", "top_rankings.csv", "eda_business_answers.csv",
        "quality_checks.csv", "state_district_reconciliation.csv",
        "source_inventory.csv", "source_coverage_summary.csv",
    ]
    for folder in candidates:
        try:
            folder = folder.resolve()
        except OSError:
            continue
        if folder.is_dir() and all((folder / name).is_file() for name in required):
            return folder
    return None


@st.cache_data(show_spinner=False)
def load_clean_table(folder: str, filename: str) -> pd.DataFrame:
    """Read one table exported by the analysis notebook."""
    path = Path(folder) / filename
    if not path.is_file():
        raise FileNotFoundError(f"Notebook processed data not found: {path}")
    return pd.read_csv(path)


def _period_key(year: int, quarter: int) -> str:
    return f"{int(year)}Q{int(quarter)}"


def quarters_available(root: Path, metric: str = "Transactions") -> list[tuple[int, int]]:
    """Return quarters present in the notebook's national cleaned table."""
    frame = load_clean_table(str(root), "country_quarterly.csv")
    periods = sorted(frame["period"].dropna().astype(str).unique())
    return [(int(period[:4]), int(period[-1])) for period in periods]


def country_snapshot(root: Path, metric: str, y: int, q: int) -> dict:
    """Return national metrics and category counts from cleaned notebook tables."""
    period = _period_key(y, q)
    country = load_clean_table(str(root), "country_quarterly.csv")
    match = country[country["period"] == period]
    if match.empty:
        return {"categories": [], "count": None, "amount": None, "amount_source": "not available"}
    row = match.iloc[0]

    if metric == "Transactions":
        categories = load_clean_table(str(root), "country_categories.csv")
        categories = categories[(categories["period"] == period) & categories["state_slug"].isna()]
        category_rows = []
        for item in categories.itertuples():
            amount_available = pd.notna(item.category_amount_inr)
            category_rows.append({
                "Category": str(item.category_display),
                "Transactions": num(item.transaction_count),
                "Amount": num(item.category_amount_inr) if amount_available else None,
                "Amount supplied by source": amount_available,
            })
        return {"categories": category_rows, "count": num(row.transaction_count),
                "amount": num(row.transaction_amount_inr), "amount_source": "notebook-cleaned Map totals"}

    value_column = "registered_users" if metric == "Users" else "registered_merchants"
    return {"categories": [], "count": num(row[value_column]), "amount": None,
            "amount_source": "not applicable", "app_opens": None, "device_breakdown": []}


def state_map(root: Path, metric: str, y: int, q: int) -> pd.DataFrame:
    """Load state-level values from state_quarterly.csv."""
    period = _period_key(y, q)
    frame = load_clean_table(str(root), "state_quarterly.csv")
    frame = frame[frame["period"] == period].copy()
    if metric == "Transactions":
        count_column, amount_column = "transaction_count", "transaction_amount_inr"
    elif metric == "Users":
        count_column, amount_column = "registered_users", None
    else:
        count_column, amount_column = "registered_merchants", None
    if frame.empty:
        return pd.DataFrame(columns=["state", "state_key", "count", "amount", "secondary_count"])
    result = pd.DataFrame({
        "state": frame["state_source"].fillna(frame["state_key"]).astype(str),
        "state_key": frame["state_key"].astype(str),
        "count": pd.to_numeric(frame[count_column], errors="coerce").fillna(0),
        "amount": pd.to_numeric(frame[amount_column], errors="coerce").fillna(0) if amount_column else 0.0,
        "secondary_count": 0.0,
    })
    return result


def district_map(root: Path, metric: str, y: int, q: int) -> pd.DataFrame:
    """Load district-level values from district_quarterly.csv."""
    period = _period_key(y, q)
    frame = load_clean_table(str(root), "district_quarterly.csv")
    frame = frame[frame["period"] == period].copy()
    if metric == "Transactions":
        count_column, amount_column = "transaction_count", "transaction_amount_inr"
    elif metric == "Users":
        count_column, amount_column = "registered_users", None
    else:
        count_column, amount_column = "registered_merchants", None
    if frame.empty:
        return pd.DataFrame(columns=["state", "state_key", "district", "district_key", "count", "amount", "secondary_count"])
    result = pd.DataFrame({
        "state": frame["state_key"].astype(str),
        "state_key": frame["state_key"].astype(str),
        "district": frame["district_source"].fillna(frame["district_key"]).astype(str),
        "district_key": frame["district_key"].astype(str),
        "count": pd.to_numeric(frame[count_column], errors="coerce").fillna(0),
        "amount": pd.to_numeric(frame[amount_column], errors="coerce").fillna(0) if amount_column else 0.0,
        "secondary_count": 0.0,
    })
    return result


def top_rows(root: Path, metric: str, y: int, q: int, level: str, amount: bool,
             state_name: str | None = None) -> pd.DataFrame:
    """Build rankings from cleaned state/district tables, not old Top JSON files."""
    frame = state_map(root, metric, y, q) if level == "States" else district_map(root, metric, y, q)
    if frame.empty:
        return pd.DataFrame(columns=["Name", "Value"])
    if level == "Districts" and state_name:
        frame = frame[frame["state_key"] == norm(state_name)]
    value_column = "amount" if metric == "Transactions" and amount else "count"
    name_column = "state" if level == "States" else "district"
    output = frame[[name_column, value_column]].rename(columns={name_column: "Name", value_column: "Value"})
    return output.sort_values("Value", ascending=False).reset_index(drop=True)


def state_aggregate(root: Path, metric: str, state_name: str, y: int, q: int) -> dict:
    """Return state-level detail from the notebook's cleaned tables."""
    period = _period_key(y, q)
    state_frame = load_clean_table(str(root), "state_quarterly.csv")
    selected = state_frame[(state_frame["period"] == period) & (state_frame["state_key"] == norm(state_name))]
    if selected.empty:
        return {"available": False, "categories": [], "count": None}
    row = selected.iloc[0]
    if metric == "Transactions":
        categories = load_clean_table(str(root), "country_categories.csv")
        state_slugs = categories["state_slug"].dropna().astype(str).unique()
        slug = next((value for value in state_slugs if norm(value.replace("-", " ")) == norm(row.state_source)), None)
        categories = categories[(categories["period"] == period) & (categories["state_slug"] == slug)] if slug else categories.iloc[0:0]
        category_rows = [{"Category": str(item.category_display), "Transactions": num(item.transaction_count),
                          "Amount": None, "Amount supplied by source": False}
                         for item in categories.itertuples()]
        return {"available": True, "categories": category_rows, "count": num(row.transaction_count)}
    column = "registered_users" if metric == "Users" else "registered_merchants"
    return {"available": True, "categories": [], "count": num(row[column]), "app_opens": None, "device_breakdown": []}


def data_inventory(root: Path) -> pd.DataFrame:
    """Show the source-coverage summary produced by the notebook."""
    frame = load_clean_table(str(root), "source_coverage_summary.csv")
    return frame.rename(columns={"section": "Dataset family", "metric": "Metric", "scope": "Scope",
                                 "json_files": "Source files", "unique_quarters": "Quarters",
                                 "unique_states": "States", "first_period": "First period index",
                                 "last_period": "Last period index"})


def quarter_coverage(root: Path, quarters: list[tuple[int, int]]) -> pd.DataFrame:
    """Summarise notebook source-inventory coverage by quarter."""
    inventory = load_clean_table(str(root), "source_inventory.csv")
    rows = []
    for year, quarter in quarters:
        period = _period_key(year, quarter)
        current = inventory[inventory["period"] == period]
        row = {"Quarter": f"Q{quarter} {year}"}
        for family in ["aggregated", "map", "top"]:
            family_rows = current[current["section"] == family]
            row[f"{family.title()} country files"] = int((family_rows["scope"] == "country").sum())
            row[f"{family.title()} states represented"] = int(family_rows.loc[family_rows["state_slug"].notna(), "state_slug"].nunique())
        rows.append(row)
    return pd.DataFrame(rows)


def state_quarter_audit(root: Path) -> pd.DataFrame:
    """Show reconciliation between state totals and their district records."""
    frame = load_clean_table(str(root), "state_district_reconciliation.csv").copy()
    if frame.empty:
        return frame
    frame["Count reconciled"] = frame["count_difference"].abs() < 0.5
    frame["TPV reconciled"] = frame["tpv_difference_inr"].abs() < 1.0
    frame["Reconciliation status"] = (frame["Count reconciled"] & frame["TPV reconciled"]).map(
        {True: "Reconciled", False: "Review difference"})
    frame["Metric"] = "Transactions and TPV"
    frame["State"] = frame["state_key"]
    frame["Quarter"] = frame["period"]
    return frame


def country_overview_all(root:Path,y:int,q:int)->dict:
    """Compact national snapshot across all three official PhonePe metric families."""
    return {name:country_snapshot(root,name,y,q) for name in METRICS}


def metric_availability(root: Path, metric: str, y: int, q: int) -> dict:
    snapshot = country_snapshot(root, metric, y, q)
    state_rows = state_map(root, metric, y, q)
    district_rows = district_map(root, metric, y, q)
    return {
        "country_aggregate": snapshot.get("count") is not None,
        "country_map": not state_rows.empty,
        "country_top": not district_rows.empty,
    }


def fmt_indian_decimal(x:float,decimals:int=2)->str:
    """Format decimal values with Indian grouping, e.g. 45,49,645.36."""
    try:
        value=float(x)
        if not math.isfinite(value): return "—"
        sign="-" if value<0 else ""
        fixed=f"{abs(value):.{decimals}f}"
        whole,frac=(fixed.split(".",1)+[""])[:2]
        grouped=fmt_indian_integer(int(whole))
        return sign+grouped+("."+frac if decimals else "")
    except (TypeError,ValueError,OverflowError):
        return "—"


def fmt_count(x:float)->str:
    if x is None:return "—"
    if abs(x)>=1e7:return f"{fmt_indian_decimal(x/1e7,2)} Cr"
    if abs(x)>=1e5:return f"{fmt_indian_decimal(x/1e5,2)} L"
    return fmt_indian_integer(x)


def fmt_inr(x:float)->str:
    if x is None:return "—"
    if abs(x)>=1e7:return f"₹{fmt_indian_decimal(x/1e7,2)} Cr"
    if abs(x)>=1e5:return f"₹{fmt_indian_decimal(x/1e5,2)} L"
    return f"₹{fmt_indian_integer(x)}"


def fmt_indian_integer(x:float)->str:
    """Format an integer with Indian digit grouping (e.g. 1,52,31,30,010)."""
    try:
        n=int(round(float(x)))
    except (TypeError,ValueError,OverflowError):
        return "—"
    sign="-" if n<0 else ""
    digits=str(abs(n))
    if len(digits)<=3:return sign+digits
    last=digits[-3:];head=digits[:-3];groups=[]
    while head:
        groups.append(head[-2:]);head=head[:-2]
    return sign+",".join(reversed(groups))+","+last


def fmt_payment_value(x:float|None)->str:
    """Format TPV in INR crore with Indian digit grouping and two decimals."""
    if x is None:return "—"
    value=float(x)
    if abs(value)>=1e7:return f"₹{fmt_indian_decimal(value/1e7,2)} Cr"
    return f"₹{fmt_indian_decimal(value,2)}"


def fmt_average_ticket(x:float|None)->str:
    """Format average transaction value in whole rupees."""
    if x is None:return "—"
    return f"₹{fmt_indian_integer(x)}"


def read_geo(path:Path)->dict|None:
    if not path.is_file():return None
    try:
        data=json.loads(path.read_text(encoding="utf-8")); return data if data.get("type")=="FeatureCollection" else None
    except (OSError,json.JSONDecodeError):return None


def prop(props:dict,keys:list[str])->str:
    lower={str(k).lower():v for k,v in props.items()}
    for k in keys:
        if lower.get(k.lower()) not in (None,""): return str(lower[k.lower()])
    return ""


def scale(vals:list[float])->tuple[float,float]:
    a=sorted(v for v in vals if v>0)
    return (a[max(0,int(len(a)*.05)-1)],a[min(len(a)-1,int(len(a)*.95))]) if a else (0,1)


def color(v:float,lo:float,hi:float)->list[int]:
    if v<=0:return [49,39,67,185]
    t=max(0,min(1,(v-lo)/(hi-lo))) if hi>lo else 0
    stops=[(0,(62,91,139)),(.38,(65,165,190)),(.70,(248,190,91)),(1,(238,82,66))]
    for i in range(3):
        if t<=stops[i+1][0]:
            p0,c0=stops[i];p1,c1=stops[i+1];f=(t-p0)/(p1-p0)
            return [int(c0[j]+(c1[j]-c0[j])*f) for j in range(3)]+[210]
    return [238,82,66,210]


def _ring_centroid(ring:list)->tuple[float,float,float]|None:
    """Return (longitude, latitude, planar area) for a GeoJSON outer ring."""
    if not isinstance(ring,list) or len(ring)<3:
        return None
    area2=cx=cy=0.0
    pts=[]
    for point in ring:
        if isinstance(point,(list,tuple)) and len(point)>=2:
            try: pts.append((float(point[0]),float(point[1])))
            except (TypeError,ValueError): pass
    if len(pts)<3:return None
    for i,(x1,y1) in enumerate(pts):
        x2,y2=pts[(i+1)%len(pts)]
        cross=x1*y2-x2*y1
        area2+=cross;cx+=(x1+x2)*cross;cy+=(y1+y2)*cross
    if abs(area2)<1e-12:
        return (sum(p[0] for p in pts)/len(pts),sum(p[1] for p in pts)/len(pts),0.0)
    return (cx/(3.0*area2),cy/(3.0*area2),abs(area2)/2.0)


def feature_centroid(geometry:dict|None)->tuple[float,float]|None:
    """Area-weighted approximate centroid of Polygon/MultiPolygon GeoJSON."""
    if not isinstance(geometry,dict):return None
    kind=geometry.get("type");coords=geometry.get("coordinates") or []
    polygons=[coords] if kind=="Polygon" else (coords if kind=="MultiPolygon" else [])
    weighted=[];total=0.0
    for polygon in polygons:
        if not isinstance(polygon,list) or not polygon:continue
        result=_ring_centroid(polygon[0])
        if result:
            lon,lat,area=result
            weight=area if area>0 else 1.0
            weighted.append((lon,lat,weight));total+=weight
    if not weighted:return None
    return (sum(x*w for x,_,w in weighted)/total,sum(y*w for _,y,w in weighted)/total)


def join_geo(geo:dict,df:pd.DataFrame,level:str,value_col:str,selected_state:str|None):
    if df.empty:return None,0,0
    if level=="States": lookup={r.state_key:r for _,r in df.iterrows()}
    else: lookup={(r.state_key,r.district_key):r for _,r in df.iterrows()}
    colorscale=scale(df[value_col].tolist()); output=[]
    for feat in geo.get("features",[]):
        props=dict(feat.get("properties") or {})
        # `states` is the property emitted by our district-boundary builder
        # (dim_district.states). The older list omitted it, making every
        # district pair look unmatched even when the district name was right.
        s_raw=prop(props,["state_key","states","state","state_name","stname","st_nm","statename"])
        s_key=norm(s_raw.replace("-"," "))
        name_keys=["state_key","state","state_name","stname","st_nm","name"] if level=="States" else ["district_key","district","district_name","dtname","name","districtname"]
        name=prop(props,name_keys); n_key=norm(name) if level=="States" else norm_district(name)
        row=lookup.get(n_key) if level=="States" else lookup.get((s_key,n_key))
        if row is None and level=="Districts" and selected_state and not s_key:
            row=lookup.get((norm(selected_state),n_key))
        val=float(row[value_col]) if row is not None else 0.0
        if selected_state and level=="Districts" and s_key and s_key!=norm(selected_state):continue
        state_label=prop(props,["state_name","states","state","state_key","stname","st_nm"])
        display_name=(str(row.get("district")) if row is not None and level=="Districts"
                      else str(row.get("state")) if row is not None and level=="States"
                      else name or "Unmatched geography")
        display_value=(str(row.get("value_display")) if row is not None and row.get("value_display") not in (None, "")
                       else (f"{val:,.2f}" if row is not None else "No matched official value"))
        pulse_count=float(row.get("count",0) or 0) if row is not None else None
        pulse_amount=float(row.get("amount",0) or 0) if row is not None else None
        pulse_secondary=float(row.get("secondary_count",0) or 0) if row is not None else None
        centroid=feature_centroid(feat.get("geometry") or {})
        props.update({"pulse_value":val,"pulse_matched":row is not None,
                      "display_name":display_name,"state_label":state_label,
                      "pulse_display":display_value,
                      "pulse_count":pulse_count,"pulse_amount":pulse_amount,
                      "pulse_secondary_count":pulse_secondary,
                      "pulse_count_display":fmt_count(pulse_count) if pulse_count is not None else "",
                      "pulse_count_full_display":fmt_indian_integer(pulse_count) if pulse_count is not None else "—",
                      "pulse_amount_display":fmt_inr(pulse_amount) if pulse_amount is not None else "",
                      "pulse_payment_value_display":fmt_payment_value(pulse_amount) if pulse_amount is not None else "—",
                      "pulse_atv_display":fmt_average_ticket(pulse_amount / pulse_count) if pulse_count is not None and pulse_count > 0 and pulse_amount is not None else "—",
                      "pulse_secondary_display":fmt_count(pulse_secondary) if pulse_secondary is not None else "",
                      "centroid_lat":centroid[1] if centroid else None,
                      "centroid_lon":centroid[0] if centroid else None,
                      "fill_color":color(val,*colorscale) if row is not None else [49,39,67,185]})
        # Duplicate tooltip fields at feature top level. This avoids template
        # resolution differences across Streamlit/PyDeck versions while keeping
        # the canonical GeoJSON values under properties for the map layer.
        output.append({**feat,"properties":props,"display_name":display_name,
                       "state_label":state_label,"pulse_display":display_value,
                       "pulse_count_display":props["pulse_count_display"],
                       "pulse_count_full_display":props["pulse_count_full_display"],
                       "pulse_amount_display":props["pulse_amount_display"],
                       "pulse_payment_value_display":props["pulse_payment_value_display"],
                       "pulse_atv_display":props["pulse_atv_display"],
                       "pulse_secondary_display":props["pulse_secondary_display"]})
    joined={"type":"FeatureCollection","features":output}
    matched=sum(bool(f["properties"].get("pulse_matched")) for f in output)
    return joined,matched,len(output)


def geo_data_coverage(geo:dict,df:pd.DataFrame,level:str):
    """Return how many notebook-processed rows have a matching boundary feature."""
    if df.empty:
        return 0,0,[]
    geometry_keys=set()
    for feature in geo.get("features",[]):
        props=dict(feature.get("properties") or {})
        if level=="States":
            key=norm(prop(props,["state_key","states","state","state_name","stname","st_nm","statename"]).replace("-"," "))
        else:
            state=norm(prop(props,["state_key","states","state","state_name","stname","st_nm","statename"]).replace("-"," "))
            district=norm_district(prop(props,["district_key","district","district_name","dtname","name","districtname"]))
            key=(state,district)
        if key and (not isinstance(key,tuple) or key[0]):
            geometry_keys.add(key)
    missing=[]; matched=0
    for row in df.itertuples():
        key=row.state_key if level=="States" else (row.state_key,row.district_key)
        if key in geometry_keys:
            matched+=1
        elif level=="Districts":
            missing.append(f"{row.state}: {row.district}")
        else:
            missing.append(str(row.state))
    return matched,len(df),missing


def geo_view(feature_collection:dict, selected_state:str|None)->pdk.ViewState:
    """Zoom to the selected state's district geometry; otherwise show India."""
    if not selected_state:
        return pdk.ViewState(latitude=22.5,longitude=82.5,zoom=3.2,pitch=25,bearing=0)
    points=[]
    def walk(value):
        if isinstance(value,(list,tuple)):
            if len(value)>=2 and isinstance(value[0],(int,float)) and isinstance(value[1],(int,float)):
                points.append((float(value[0]),float(value[1])))
            else:
                for child in value: walk(child)
    for feature in feature_collection.get("features",[]):
        walk((feature.get("geometry") or {}).get("coordinates",[]))
    if not points:
        return pdk.ViewState(latitude=22.5,longitude=82.5,zoom=3.2,pitch=25,bearing=0)
    lons=[p[0] for p in points]; lats=[p[1] for p in points]
    lon_span=max(max(lons)-min(lons),0.12)
    lat_span=max(max(lats)-min(lats),0.12)
    span=max(lon_span,lat_span*1.35)
    zoom=max(5.8,min(8.0,math.log2(360.0/span)-1.25))
    return pdk.ViewState(latitude=(min(lats)+max(lats))/2,longitude=(min(lons)+max(lons))/2,
                         zoom=zoom,pitch=15,bearing=0)



def maplibre_geojson(joined: dict | None) -> dict | None:
    """Convert joined PhonePe GeoJSON into MapLibre-ready feature properties."""
    if not joined:
        return None
    result = {**joined, "features": []}
    for feature in joined.get("features", []):
        item = dict(feature)
        props = dict(item.get("properties") or {})
        rgba = props.get("fill_color", [49, 39, 67, 185])
        try:
            rgb = [max(0, min(255, int(rgba[i]))) for i in range(3)]
            props["fill_hex"] = "#%02x%02x%02x" % tuple(rgb)
        except (TypeError, ValueError, IndexError):
            props["fill_hex"] = "#312743"
        item["properties"] = props
        result["features"].append(item)
    return result


def render_maplibre(
    state_geojson: dict | None,
    district_geojson: dict | None,
    view: pdk.ViewState,
    level: str,
    metric_label: str,
    metric_kind: str = "Transactions",
    period_label: str = "",
    district_min_zoom: float = 5.6,
) -> None:
    """Render PhonePe polygons on a self-contained HTML Canvas.

    This intentionally avoids MapLibre, WebGL, workers, tile servers, and third-party
    JavaScript. It draws the supplied official GeoJSON directly, with state detail
    at national scale and district detail only after zooming in.
    """
    state_data = maplibre_geojson(state_geojson) or {"type": "FeatureCollection", "features": []}
    district_data = maplibre_geojson(district_geojson) or {"type": "FeatureCollection", "features": []}
    state_json = json.dumps(state_data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    district_json = json.dumps(district_data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    include_districts = level == "Districts" and bool(district_data.get("features"))
    center = [float(view.longitude), float(view.latitude)]
    start_zoom = float(view.zoom)
    threshold = float(district_min_zoom)
    metric_js = json.dumps(metric_label, ensure_ascii=False)
    metric_kind_js = json.dumps(metric_kind, ensure_ascii=False)
    period_js = json.dumps(period_label, ensure_ascii=False)
    html = f"""<!doctype html>
<html><head><meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<style>
html,body{{margin:0;padding:0;width:100%;height:100%;overflow:hidden;background:#0b0912;font-family:Inter,Arial,sans-serif}}
#wrap{{position:absolute;inset:0;background:#0b0912}}
#map{{position:absolute;inset:0;width:100%;height:100%;display:block;touch-action:none;cursor:grab}}
#map:active{{cursor:grabbing}}
#map-note{{position:absolute;z-index:5;left:12px;top:12px;padding:8px 11px;border:1px solid #594276;border-radius:9px;background:rgba(20,12,35,.94);color:#eee5ff;font-size:12px;box-shadow:0 2px 12px #0008;pointer-events:none;max-width:72%}}
#map-note b{{color:#d8b4fe}}
#map-controls{{position:absolute;z-index:6;right:12px;top:12px;display:flex;flex-direction:column;gap:5px}}
#map-controls button{{width:36px;height:34px;border:1px solid #594276;border-radius:7px;background:#1b1030;color:#fff;font-size:19px;font-weight:700;cursor:pointer}}
#map-controls button:last-child{{font-size:11px;width:62px}}
#map-tip{{display:none;position:absolute;z-index:8;width:292px;max-width:min(292px,calc(100% - 18px));padding:17px 16px 15px;border:1px solid #382152;border-radius:15px;background:#1b1030;color:#fff;box-shadow:0 10px 30px #000b;font-size:13px;pointer-events:none}}
.tip-country{{font-size:13px;font-weight:600;color:#fff;margin-bottom:1px}}
.tip-name{{font-weight:800;font-size:19px;line-height:1.2;color:#ff8a2b;margin-bottom:0;text-transform:capitalize}}
.tip-meta{{font-size:10px;color:#bbaad5;margin-top:4px;margin-bottom:16px}}
.tip-period{{font-size:10px;color:#a99abd;margin-top:-10px;margin-bottom:14px}}
.tip-metric{{margin-top:15px}}
.tip-label{{font-size:13px;line-height:1.25;color:#fff;font-weight:600;margin-bottom:3px}}
.tip-number{{font-size:18px;line-height:1.2;font-weight:800;color:#ff8a2b;overflow-wrap:anywhere}}
#map-legend{{position:absolute;z-index:5;left:12px;bottom:12px;width:310px;max-width:calc(100% - 24px);box-sizing:border-box;color:#d8cbe9;font-size:10px;line-height:1.35;background:rgba(20,12,35,.94);border:1px solid #594276;border-radius:10px;padding:10px 11px;box-shadow:0 4px 16px #0008;pointer-events:none}}
.legend-title{{font-size:11px;font-weight:800;color:#fff;letter-spacing:.04em;margin-bottom:7px}}
.legend-gradient{{height:9px;border-radius:20px;border:1px solid #ffffff35;background:linear-gradient(90deg,#3e5b8b 0%,#41a5be 38%,#f8be5b 70%,#ee5242 100%)}}
.legend-range{{display:flex;justify-content:space-between;color:#cdbde0;font-size:9px;margin-top:3px}}
.legend-keys{{display:flex;flex-wrap:wrap;gap:6px 12px;margin-top:8px}}
.legend-key{{display:flex;align-items:center;gap:5px;white-space:nowrap}}
.legend-line{{display:inline-block;width:19px;height:0;border-top:2px solid #d58bff}}
.legend-line.district{{border-top:1px solid #8795ad}}
.legend-box{{display:inline-block;width:10px;height:10px;border:1px solid #79658f;border-radius:2px;background:#312743}}
.legend-note{{color:#a99abd;font-size:9px;margin-top:7px;line-height:1.35}}
</style></head><body>
<div id="wrap">
<canvas id="map" aria-label="Interactive PhonePe Pulse India map"></canvas>
<div id="map-note"><b id="map-mode">Preparing map dataâ€¦</b></div>
<div id="map-controls"><button id="zoom-in" title="Zoom in">+</button><button id="zoom-out" title="Zoom out">âˆ’</button><button id="reset" title="Recenter">Reset</button></div>
<div id="map-tip"></div>
<div id="map-legend" aria-label="Map colour and boundary legend">
  <div class="legend-title">HOW TO READ THIS MAP</div>
  <div class="legend-gradient"></div>
  <div class="legend-range"><span>LOWER VALUE</span><span>HIGHER VALUE</span></div>
  <div class="legend-keys">
    <span class="legend-key"><i class="legend-line"></i> State boundary</span>
    <span class="legend-key"><i class="legend-line district"></i> District boundary</span>
    <span class="legend-key"><i class="legend-box"></i> Zero / no matched data</span>
  </div>
  <div class="legend-note">Fill colour represents the selected metric. Blue â†’ teal â†’ amber â†’ coral means lower â†’ higher values. The range is recalculated for the selected quarter, metric and map level; the 5thâ€“95th percentile is used for the colour scale.</div>
</div>
</div>
<script>
(function(){{
  const stateData={state_json};
  const districtData={district_json};
  const showDistrictMode={str(include_districts).lower()};
  const metricLabel={metric_js};
  const metricKind={metric_kind_js};
  const periodLabel={period_js};
  const startCenter={json.dumps(center)};
  const startZoom={start_zoom};
  const minDetailZoom={threshold};
  const canvas=document.getElementById('map');
  const ctx=canvas.getContext('2d',{{alpha:false}});
  const note=document.getElementById('map-mode');
  const tip=document.getElementById('map-tip');
  if(!ctx){{note.textContent='Canvas rendering is not supported by this browser';return;}}
  const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
  function mercator(lat){{const r=clamp(lat,-84,84)*Math.PI/180;return Math.log(Math.tan(Math.PI/4+r/2));}}
  function project(coord){{return [Number(coord[0])*Math.PI/180,-mercator(Number(coord[1]))];}}
  function collectCoords(value,box){{
    if(!Array.isArray(value))return;
    if(value.length>=2 && typeof value[0]==='number' && typeof value[1]==='number'){{
      const p=project(value);box.minX=Math.min(box.minX,p[0]);box.maxX=Math.max(box.maxX,p[0]);box.minY=Math.min(box.minY,p[1]);box.maxY=Math.max(box.maxY,p[1]);return;
    }}
    for(const child of value)collectCoords(child,box);
  }}
  const box={{minX:Infinity,maxX:-Infinity,minY:Infinity,maxY:-Infinity}};
  for(const f of (stateData.features||[]))collectCoords((f.geometry||{{}}).coordinates,box);
  if(!Number.isFinite(box.minX)){{note.textContent='No valid state boundary coordinates were supplied';return;}}
  const spanX=box.maxX-box.minX,spanY=box.maxY-box.minY;
  const worldCenter=[(box.minX+box.maxX)/2,(box.minY+box.maxY)/2];
  function makePath(geometry){{
    const path=new Path2D();if(!geometry)return path;
    const polygons=geometry.type==='Polygon'?[geometry.coordinates]:geometry.type==='MultiPolygon'?geometry.coordinates:[];
    for(const polygon of polygons)for(const ring of polygon){{
      if(!ring || !ring.length)continue;
      let first=true;
      for(const coord of ring){{const p=project(coord);if(first){{path.moveTo(p[0],p[1]);first=false;}}else path.lineTo(p[0],p[1]);}}
      path.closePath();
    }}
    return path;
  }}
  function prepare(features){{return (features||[]).map(f=>({{path:makePath(f.geometry),properties:f.properties||{{}}}}));}}
  const statePaths=prepare(stateData.features);
  let districtPaths=null;
  let width=0,height=0,dpr=1,scale=1,offsetX=0,offsetY=0,zoomFactor=1;
  const baseFactor=(startZoom>4.5)?clamp(Math.pow(1.45,startZoom-3.2),2.7,7):1;
  let initialScale=1;
  function fit(){{
    const pad=34;initialScale=Math.min((width-pad*2)/spanX,(height-pad*2)/spanY);
    initialScale=Math.max(1,initialScale*0.94);zoomFactor=baseFactor;scale=initialScale*zoomFactor;
    if(baseFactor>1.01){{
      const c=project([startCenter[0],startCenter[1]]);offsetX=width/2-c[0]*scale;offsetY=height/2-c[1]*scale;
    }}else{{offsetX=width/2-worldCenter[0]*scale;offsetY=height/2-worldCenter[1]*scale;}}
    draw();
  }}
  function resize(){{
    const rect=canvas.getBoundingClientRect();const oldW=width,oldH=height;
    width=Math.max(1,rect.width);height=Math.max(1,rect.height);dpr=Math.max(1,Math.min(2,window.devicePixelRatio||1));
    canvas.width=Math.round(width*dpr);canvas.height=Math.round(height*dpr);
    if(!oldW||!oldH)fit();else{{offsetX+=(width-oldW)/2;offsetY+=(height-oldH)/2;draw();}}
  }}
  function drawFeature(item,fill,stroke,lineWidth,alpha){{
    ctx.globalAlpha=alpha;
    if(fill){{ctx.fillStyle=fill;ctx.fill(item.path,'evenodd');}}
    if(stroke){{ctx.strokeStyle=stroke;ctx.lineWidth=lineWidth/scale;ctx.lineJoin='round';ctx.lineCap='round';ctx.stroke(item.path);}}
  }}
  function isDistrictView(){{return showDistrictMode && zoomFactor>=2.65;}}
  function draw(){{
    if(!width||!height)return;
    ctx.setTransform(dpr,0,0,dpr,0,0);ctx.globalAlpha=1;ctx.fillStyle='#0b0912';ctx.fillRect(0,0,width,height);
    ctx.setTransform(dpr*scale,0,0,dpr*scale,dpr*offsetX,dpr*offsetY);
    if(isDistrictView()){{
      if(!districtPaths)districtPaths=prepare(districtData.features);
      for(const item of districtPaths){{const p=item.properties;drawFeature(item,p.fill_hex||'#312743','#8795ad',0.65,0.93);}}
    }}else{{
      for(const item of statePaths){{const p=item.properties;drawFeature(item,p.fill_hex||'#312743','#2b1b40',0.7,0.95);}}
    }}
    // A dark halo and separate violet stroke keep state borders distinct at every zoom.
    for(const item of statePaths)drawFeature(item,null,'#160c25',4.4,1);
    for(const item of statePaths)drawFeature(item,null,'#D58BFF',2.0,1);
    ctx.setTransform(dpr,0,0,dpr,0,0);ctx.globalAlpha=1;
    if(showDistrictMode)note.textContent=isDistrictView()?'District detail · '+metricLabel:'State overview · zoom in to reveal districts';
    else note.textContent='State view · '+metricLabel;
  }}
  function setZoom(next,cx=width/2,cy=height/2){{
    const nextFactor=clamp(next,1,24);const wx=(cx-offsetX)/scale,wy=(cy-offsetY)/scale;
    zoomFactor=nextFactor;scale=initialScale*zoomFactor;offsetX=cx-wx*scale;offsetY=cy-wy*scale;draw();
  }}
  function featureAt(screenX,screenY){{
    const x=(screenX-offsetX)/scale,y=(screenY-offsetY)/scale;
    ctx.setTransform(1,0,0,1,0,0);
    const items=isDistrictView()?(districtPaths||[]):statePaths;
    for(let i=items.length-1;i>=0;i--){{try{{if(ctx.isPointInPath(items[i].path,x,y,'evenodd'))return items[i].properties;}}catch(_e){{}}}}
    return null;
  }}
  function escapeHtml(value){{return String(value??'').replace(/[&<>\"']/g,ch=>({{'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;',"'":'&#39;'}}[ch]));}}
  let pointerDown=null,dragging=false;
  canvas.addEventListener('pointerdown',e=>{{pointerDown={{x:e.clientX,y:e.clientY,ox:offsetX,oy:offsetY}};dragging=false;canvas.setPointerCapture(e.pointerId);tip.style.display='none';}});
  canvas.addEventListener('pointermove',e=>{{
    const rect=canvas.getBoundingClientRect(),x=e.clientX-rect.left,y=e.clientY-rect.top;
    if(pointerDown){{const dx=e.clientX-pointerDown.x,dy=e.clientY-pointerDown.y;if(Math.abs(dx)+Math.abs(dy)>3)dragging=true;if(dragging){{offsetX=pointerDown.ox+dx;offsetY=pointerDown.oy+dy;draw();}}return;}}
    const p=featureAt(x,y);
    if(p){{
      const matched=p.pulse_matched===true||String(p.pulse_matched)==='true';
      const name=escapeHtml(p.display_name||'Unknown area');
      const state=escapeHtml(String(p.state_label||'').replace(/-/g,' ').split(' ').map(w=>w? w.charAt(0).toUpperCase()+w.slice(1):w).join(' '));
      const countryHtml='<div class="tip-country">India</div>';
      const metaHtml=isDistrictView()&&state?'<div class="tip-meta">'+state+'</div>':'';
      let metricHtml='';
      if(metricKind==='Transactions'){{
        const count=matched?escapeHtml(p.pulse_count_full_display||'—'):'—';
        const payment=matched?escapeHtml(p.pulse_payment_value_display||'—'):'—';
        const atv=matched?escapeHtml(p.pulse_atv_display||'—'):'—';
        metricHtml='<div class="tip-metric"><div class="tip-label">All Transactions</div><div class="tip-number">'+count+'</div></div>'
          +'<div class="tip-metric"><div class="tip-label">Total Payment Value</div><div class="tip-number">'+payment+'</div></div>'
          +'<div class="tip-metric"><div class="tip-label">Avg. Transaction Value</div><div class="tip-number">'+atv+'</div></div>';
      }}else if(metricKind==='Users'){{
        const registered=matched?escapeHtml(p.pulse_count_full_display||'—'):'—';
        metricHtml='<div class="tip-metric"><div class="tip-label">Registered Users</div><div class="tip-number">'+registered+'</div></div>';
        const opens=Number(p.pulse_secondary_count||0);
        if(matched&&opens>0)metricHtml+='<div class="tip-metric"><div class="tip-label">App Opens</div><div class="tip-number">'+escapeHtml(p.pulse_secondary_display||'—')+'</div></div>';
      }}else if(metricKind==='Merchants'){{
        const registered=matched?escapeHtml(p.pulse_count_full_display||'—'):'—';
        metricHtml='<div class="tip-metric"><div class="tip-label">Registered Merchants</div><div class="tip-number">'+registered+'</div></div>';
      }}
      const period=escapeHtml(periodLabel||'');
      tip.innerHTML=countryHtml+'<div class="tip-name">'+name+'</div>'+metaHtml+metricHtml+(period?'<div class="tip-period">'+period+'</div>':'');
      tip.style.display='block';tip.style.left=clamp(x+14,8,width-310)+'px';tip.style.top=clamp(y+14,8,height-315)+'px';
    }}else tip.style.display='none';
  }});
  function endPointer(){{pointerDown=null;setTimeout(()=>{{dragging=false;}},0);}}
  canvas.addEventListener('pointerup',endPointer);canvas.addEventListener('pointercancel',endPointer);
  canvas.addEventListener('wheel',e=>{{e.preventDefault();setZoom(zoomFactor*(e.deltaY<0?1.18:1/1.18),e.offsetX,e.offsetY);tip.style.display='none';}},{{passive:false}});
  document.getElementById('zoom-in').addEventListener('click',()=>{{setZoom(zoomFactor*1.45);}});
  document.getElementById('zoom-out').addEventListener('click',()=>{{setZoom(zoomFactor/1.45);}});
  document.getElementById('reset').addEventListener('click',()=>{{fit();}});
  if(typeof ResizeObserver!=='undefined')new ResizeObserver(resize).observe(canvas);else window.addEventListener('resize',resize);
  resize();
  note.textContent='Map ready · '+statePaths.length+' state boundaries';
}})();
</script></body></html>"""
    components.html(html, height=620, scrolling=False)



def _set_page(page_name: str) -> None:
    st.session_state["phonepe_page"] = page_name


def _render_sidebar() -> str:
    pages = ["Overview", "Transactions", "Users", "Merchants", "Data coverage"]
    current = st.session_state.get("phonepe_page", "Overview")
    if current not in pages:
        current = "Overview"
        st.session_state["phonepe_page"] = current
    with st.sidebar:
        brand_logo, brand_text = st.columns([0.24, 1], gap="small")
        with brand_logo:
            st.image(str(PROJECT_ROOT / "images" / "phonepe_logo_circle.png"), width=42)
        with brand_text:
            st.markdown(
                '<div class="sidebar-brand">PhonePe Pulse</div>'
                '<div class="sidebar-kicker">PAYMENTS INTELLIGENCE</div>',
                unsafe_allow_html=True,
            )
        st.markdown('<div class="sidebar-section-label">WORKSPACE</div>', unsafe_allow_html=True)
        labels = {page_name: page_name for page_name in pages}
        for page_name in pages:
            st.button(
                labels[page_name],
                key=f"nav_{page_name.lower().replace(' ', '_')}",
                type="primary" if current == page_name else "secondary",
                use_container_width=True,
                on_click=_set_page,
                args=(page_name,),
            )
        st.markdown('<div class="sidebar-bottom-note">Data · notebook-cleaned PhonePe Pulse exports</div>', unsafe_allow_html=True)
    return current


def _render_filter_bar(root: Path, page: str) -> tuple[int, int, str, str, bool, str]:
    # A union of available country quarters keeps the period selector consistent
    # while each page still reads only its own notebook-cleaned metric family.
    all_quarters = sorted(set().union(*(set(quarters_available(root, m)) for m in METRICS)))
    if not all_quarters:
        st.error("No notebook-processed quarterly data was found.")
        st.stop()
    q_labels = [f"Q{q} {y}" for y, q in all_quarters]

    metric_for_states = page if page in METRICS else "Transactions"
    # Build the state list from all three map families so a state remains
    # selectable even where a particular metric has a sparse source file.
    state_values: dict[str, str] = {}
    for metric_name in METRICS:
        state_df = state_map(root, metric_name, all_quarters[-1][0], all_quarters[-1][1])
        if not state_df.empty:
            for value in state_df["state"].dropna().astype(str):
                state_values.setdefault(norm(value), value.replace("-", " ").title())
    state_options = ["All India"] + sorted(state_values.values())

    if page in METRICS:
        widths = [1.0, 1.35, 1.0, 1.0, 1.0] if page == "Transactions" else [1.0, 1.35, 1.0, 1.0]
    elif page == "Overview":
        widths = [1.0, 1.35, 1.0, 1.0]
    else:
        widths = [1.0, 1.35, 1.0]
    cols = st.columns(widths, gap="small")

    with cols[0]:
        selected_label = st.selectbox("Reporting quarter", q_labels, index=len(q_labels)-1, key="main_filter_quarter")
    y, q = all_quarters[q_labels.index(selected_label)]

    # Refresh focus-state options against the selected quarter.
    state_values = {}
    for metric_name in METRICS:
        state_df = state_map(root, metric_name, y, q)
        if not state_df.empty:
            for value in state_df["state"].dropna().astype(str):
                state_values.setdefault(norm(value), value.replace("-", " ").title())
    state_options = ["All India"] + sorted(state_values.values())
    with cols[1]:
        if st.session_state.get("main_filter_state") not in state_options:
            st.session_state.pop("main_filter_state", None)
        selected_state = st.selectbox("Focus state", state_options, key="main_filter_state")

    level = "Districts"
    ranking_level = "Districts"
    amount_mode = False
    if page in METRICS:
        with cols[2]:
            level = st.selectbox("Map detail", ["Districts", "States"], index=0, key="main_filter_map_level")
        with cols[3]:
            ranking_level = st.selectbox("Top ranking", ["Districts", "States"], index=0, key="main_filter_ranking")
        if page == "Transactions":
            with cols[4]:
                amount_mode = st.selectbox("Transaction measure", ["Count", "Amount"], index=0, key="main_filter_txn_measure") == "Amount"
    elif page == "Overview":
        with cols[2]:
            overview_map_metric = st.selectbox("Map metric", list(METRICS), index=0, key="overview_map_metric")
        with cols[3]:
            level = st.selectbox("Map detail", ["Districts", "States"], index=0, key="overview_map_level")
        return y, q, selected_state, level, False, overview_map_metric
    elif page == "Data coverage":
        with cols[2]:
            coverage_metric = st.selectbox("Metric family", list(METRICS), index=0, key="main_filter_coverage_metric")
        return y, q, selected_state, level, amount_mode, coverage_metric
    return y, q, selected_state, level, amount_mode, ranking_level


def _render_data_coverage(root: Path, metric: str, y: int, q: int) -> None:
    label = f"Q{q} {y}"
    snap = country_snapshot(root, metric, y, q)
    all_snapshots = country_overview_all(root, y, q)
    smap = state_map(root, metric, y, q)
    dmap = district_map(root, metric, y, q)

    with st.container(key="page-section-inventory"):
        st.subheader("Notebook-cleaned data inventory")
        st.caption("The dashboard reads the cleaned tables exported by the analysis notebook. Quality checks and coverage below come from those same outputs.")
        inventory = data_inventory(root)
        st.dataframe(inventory, use_container_width=True, hide_index=True)
        st.download_button("Download notebook source inventory (CSV)", inventory.to_csv(index=False).encode("utf-8-sig"),
                           file_name="phonepe_notebook_source_inventory.csv", mime="text/csv")

    with st.container(key="page-section-quarter-coverage"):
        all_quarters = sorted(set().union(*(set(quarters_available(root, m)) for m in METRICS)))
        coverage = quarter_coverage(root, all_quarters)
        st.subheader("Quarter-by-quarter file coverage")
        st.dataframe(coverage, use_container_width=True, hide_index=True, height=420)
        st.download_button("Download notebook quarter coverage (CSV)", coverage.to_csv(index=False).encode("utf-8-sig"),
                           file_name="phonepe_notebook_quarter_coverage.csv", mime="text/csv")

    audit = state_quarter_audit(root)
    with st.container(key="page-section-reconciliation"):
        if not audit.empty:
            st.subheader("State-quarter transaction and TPV reconciliation")
            status_counts = audit.groupby(["Metric", "Reconciliation status"]).size().rename("State-quarter combinations").reset_index()
            st.dataframe(status_counts, use_container_width=True, hide_index=True)
            with st.expander("View detailed state-quarter reconciliation"):
                st.dataframe(audit, use_container_width=True, hide_index=True, height=380)
            st.download_button("Download detailed state-quarter audit (CSV)", audit.to_csv(index=False).encode("utf-8-sig"),
                               file_name="phonepe_state_quarter_availability.csv", mime="text/csv")

    with st.container(key="page-section-selected-source"):
        st.subheader(f"Selected source · {metric} · {label}")
        st.caption(f"Notebook cleaned-data directory: {root}")
        st.write("Notebook exports used", ["country_quarterly.csv", "state_quarterly.csv", "district_quarterly.csv", "country_categories.csv", "top_rankings.csv"])
        st.write("Selected metric files", metric_availability(root, metric, y, q))
        st.write("National aggregate snapshot", {
            "count": snap.get("count"), "amount": snap.get("amount"),
            "amount_source": snap.get("amount_source"), "categories": snap.get("categories", []),
        })
        if metric == "Transactions" and snap.get("categories") and not any(c.get("Amount") is not None for c in snap["categories"]):
            st.info("Category-level payment value is not supplied in the notebook exports. Category counts and shares are available; total payment value comes from the cleaned transaction tables.")

    with st.container(key="page-section-cross-section-validation"):
        st.subheader("Cross-section validation · current quarter")
        validate_rows = []
        for name, ss in all_snapshots.items():
            avail = metric_availability(root, name, y, q)
            validate_rows.append({"Metric": name, "National total available": avail["country_aggregate"],
                                  "State records available": avail["country_map"], "District records available": avail["country_top"],
                                  "National registered / transaction count": ss.get("count"),
                                  "Transaction value (₹)": ss.get("amount") if name == "Transactions" else None})
        st.dataframe(pd.DataFrame(validate_rows), use_container_width=True, hide_index=True)

    if metric == "Transactions":
        with st.container(key="page-section-transaction-reconciliation"):
            state_count = float(smap["count"].sum()) if not smap.empty else 0.0
            state_amount = float(smap["amount"].sum()) if not smap.empty else 0.0
            district_count = float(dmap["count"].sum()) if not dmap.empty else 0.0
            district_amount = float(dmap["amount"].sum()) if not dmap.empty else 0.0
            st.subheader("Transaction reconciliation")
            st.dataframe(pd.DataFrame([
                {"Source": "Country category aggregates", "Transactions": snap["count"], "TPV (₹)": None},
                {"Source": "Sum of state map rows", "Transactions": state_count, "TPV (₹)": state_amount},
                {"Source": "Sum of district map rows", "Transactions": district_count, "TPV (₹)": district_amount},
            ]), use_container_width=True, hide_index=True)
            if not smap.empty and snap["count"]:
                diff = abs(state_count - snap["count"]) / snap["count"] * 100
                st.caption(f"State map transaction-count difference from national cleaned total: {diff:.4f}%.")
            if snap.get("categories"):
                cat = pd.DataFrame(snap["categories"])
                st.subheader("Notebook-cleaned country category rows")
                st.dataframe(cat, use_container_width=True, hide_index=True)

    with st.container(key="page-section-geographic-data"):
        st.subheader("Cleaned state-level rows")
        if not smap.empty:
            clean_state = smap.drop(columns=["state_key"], errors="ignore")
            st.dataframe(clean_state, use_container_width=True, hide_index=True, height=320)
            st.download_button("Download state map data (CSV)", clean_state.to_csv(index=False).encode("utf-8-sig"),
                               file_name=f"phonepe_states_{y}_Q{q}_{metric.lower()}.csv", mime="text/csv")
        st.subheader("Cleaned district-level rows")
        if not dmap.empty:
            clean_district = dmap.drop(columns=["state_key", "district_key"], errors="ignore").sort_values(["state", "district"])
            st.dataframe(clean_district, use_container_width=True, hide_index=True, height=420)
            st.download_button("Download all notebook-cleaned district data (CSV)", clean_district.to_csv(index=False).encode("utf-8-sig"),
                               file_name=f"phonepe_districts_{y}_Q{q}_{metric.lower()}.csv", mime="text/csv")
            st.subheader("District records by state")
            by_state = dmap.groupby("state", as_index=False).agg(district_rows=("district", "count"), unique_districts=("district_key", "nunique"))
            st.dataframe(by_state.sort_values("state"), use_container_width=True, hide_index=True)


def _render_overview_map(root: Path, metric: str, y: int, q: int,
                        selected_state: str, level: str) -> None:
    """Render the same notebook-data Canvas map used on metric pages, on Overview."""
    label = f"Q{q} {y}"
    state_key = norm(selected_state) if selected_state != "All India" else None
    title = ("Transaction count" if metric == "Transactions" else
             "Registered users" if metric == "Users" else "Registered merchants")
    st.divider()
    st.subheader(f"India map · {metric} · {label}")
    st.caption("Map values come from notebook-cleaned tables. Static boundary files are used only to draw state and district shapes.")

    smap = state_map(root, metric, y, q)
    dmap = district_map(root, metric, y, q)
    value_col = "count"
    state_geo_path = GEO_DATA_DIR / "state_boundaries.geojson"
    district_geo_path = GEO_DATA_DIR / "district_boundaries.geojson"
    state_geo = read_geo(state_geo_path)
    district_geo = read_geo(district_geo_path)

    state_df = smap.copy()
    if not state_df.empty:
        state_df["value"] = pd.to_numeric(state_df[value_col], errors="coerce").fillna(0)
        state_df["value_display"] = state_df["value"].map(fmt_count)

    if level == "Districts":
        district_df = dmap.copy()
        if selected_state != "All India" and not district_df.empty:
            district_df = district_df[district_df["state_key"] == state_key]
        if not district_df.empty:
            district_df["value"] = pd.to_numeric(district_df[value_col], errors="coerce").fillna(0)
            district_df["value_display"] = district_df["value"].map(fmt_count)

        state_joined = None
        district_joined = None
        if state_geo and not state_df.empty:
            state_joined, state_matched, state_features = join_geo(state_geo, state_df, "States", "value", None)
            st.caption(f"State boundary coverage: {state_matched:,}/{state_features:,} geometry features matched.")
        if district_geo and not district_df.empty:
            district_joined, matched, features = join_geo(district_geo, district_df, "Districts", "value", state_key)
            data_matched, data_total, data_missing = geo_data_coverage(
                district_joined or {"features": []}, district_df, "Districts"
            )
            st.caption(f"District boundary coverage: {matched:,}/{features:,} local features matched; {data_matched:,}/{data_total:,} selected notebook-cleaned district records represented.")
            if data_missing:
                st.info(f"{len(data_missing):,} notebook-cleaned district rows have no matching local polygon. Their values remain available in the metric page's district table.")
        if state_joined or district_joined:
            view = geo_view(district_joined or {"features": []}, state_key)
            render_maplibre(state_joined, district_joined, view, "Districts", title,
                            metric_kind=metric, period_label=label)
        else:
            st.warning("No matching state or district geometry is available for this overview selection.")
    else:
        if state_geo and not state_df.empty:
            joined, matched, features = join_geo(state_geo, state_df, "States", "value", None)
            st.caption(f"State boundary coverage: {matched:,}/{features:,} geometry features matched.")
            view = pdk.ViewState(latitude=22.5, longitude=82.5, zoom=3.2, pitch=0, bearing=0)
            render_maplibre(joined, None, view, "States", title,
                            metric_kind=metric, period_label=label)
        elif state_geo is None:
            st.warning(f"State boundary geometry not found: {state_geo_path}")
        else:
            st.warning("No state-level notebook data is available for this overview selection.")


def _render_overview(root: Path, y: int, q: int, selected_state: str,
                    map_level: str = "Districts", map_metric: str = "Transactions") -> None:
    label = f"Q{q} {y}"
    all_data = country_overview_all(root, y, q)
    tx, users, merchants = all_data["Transactions"], all_data["Users"], all_data["Merchants"]
    history = load_clean_table(str(root), "country_quarterly.csv").copy()
    history["period"] = history["period"].astype(str)
    history["_order"] = pd.to_numeric(history["period_index"], errors="coerce")
    history = history.sort_values("_order").reset_index(drop=True)
    period = _period_key(y, q)
    selected_rows = history.index[history["period"] == period].tolist()
    current = history.iloc[selected_rows[-1]] if selected_rows else None
    visible_history = history.iloc[:selected_rows[-1] + 1].copy() if selected_rows else history.copy()

    def period_change(column: str, reference: pd.Series | None) -> float | None:
        if current is None or reference is None:
            return None
        value = num(current.get(column))
        base = num(reference.get(column))
        return (value / base - 1) if base else None

    previous_quarter = history.iloc[selected_rows[-1] - 1] if selected_rows and selected_rows[-1] > 0 else None
    prior_year_key = _period_key(y - 1, q)
    prior_year_rows = history[history["period"] == prior_year_key]
    prior_year = prior_year_rows.iloc[-1] if not prior_year_rows.empty else None

    def delta_label(column: str) -> str | None:
        change = period_change(column, prior_year)
        return f"{change:+.1%} YoY" if change is not None else None

    state_tx = state_map(root, "Transactions", y, q)
    district_tx = district_map(root, "Transactions", y, q)
    state_key = norm(selected_state) if selected_state != "All India" else None
    district_focus = district_tx[district_tx["state_key"] == state_key] if state_key and not district_tx.empty else district_tx
    district_total = float(district_focus["count"].sum()) if not district_focus.empty else 0.0
    top_state_tx = state_tx.sort_values("count", ascending=False).head(1)
    top_state_tpv = state_tx.sort_values("amount", ascending=False).head(1)
    top_district = district_focus.sort_values("count", ascending=False).head(1)
    top5_tpv_share = (state_tx.nlargest(5, "amount")["amount"].sum() / state_tx["amount"].sum()) if not state_tx.empty and state_tx["amount"].sum() else None
    top10_district_share = (district_focus.nlargest(10, "count")["count"].sum() / district_total) if district_total else None

    categories = pd.DataFrame(tx.get("categories", []))
    if not categories.empty and "Transactions" in categories:
        category_total = float(pd.to_numeric(categories["Transactions"], errors="coerce").fillna(0).sum())
        categories["Transactions"] = pd.to_numeric(categories["Transactions"], errors="coerce").fillna(0)
        categories["Share"] = categories["Transactions"] / category_total if category_total else 0.0
        categories = categories.sort_values("Transactions", ascending=False)
        category_leader = categories.iloc[0]
    else:
        category_total = 0.0
        category_leader = None

    with st.container(key="overview-confidence"):
        st.markdown("### Measurement confidence")
        st.write("Year over year compares the same quarter a year earlier. Registered user and merchant values are cumulative snapshots, not active account counts.")
        quality = load_clean_table(str(root), "quality_checks.csv")
        quality_pass = int((quality["status"].astype(str).str.upper() == "PASS").sum()) if not quality.empty else 0
        valid_json = quality[quality["check"].astype(str) == "Valid JSON files"] if not quality.empty else pd.DataFrame()
        source_count = num(valid_json.iloc[0]["observed"]) if not valid_json.empty else None
        source_periods = len(history)
        st.caption(f"Selected period coverage: {source_periods} national quarters through {history.iloc[-1]['period']} · {state_tx['state_key'].nunique() if not state_tx.empty else 0} state/UT rows · {len(district_tx):,} district rows in the selected quarter · {fmt_count(source_count) if source_count is not None else 'Source-file count unavailable'} · {quality_pass}/{len(quality)} quality checks passed.")

    atv = tx["amount"] / tx["count"] if tx.get("amount") is not None and tx.get("count", 0) else None
    with st.container(key="overview-scope-summary"):
        st.subheader("Selected scope summary")
        cards = st.columns(5, gap="small")
        cards[0].metric("Transactions", fmt_count(tx.get("count")), delta=delta_label("transaction_count"))
        cards[1].metric("Total payment value", fmt_payment_value(tx.get("amount")), delta=delta_label("transaction_amount_inr"))
        cards[2].metric("Average ticket", fmt_average_ticket(atv), delta=delta_label("average_ticket_value_inr"))
        cards[3].metric("Registered users", fmt_count(users.get("count")), delta=delta_label("registered_users"))
        cards[4].metric("Registered merchants", fmt_count(merchants.get("count")), delta=delta_label("registered_merchants"))
        st.caption("Average ticket is total payment value divided by transaction count.")

    with st.container(key="overview-section-business-signals"):
        st.subheader("Business signals")
        signal_cols = st.columns(3, gap="large")
        tx_yoy = period_change("transaction_count", prior_year)
        tpv_yoy = period_change("transaction_amount_inr", prior_year)
        atv_yoy = period_change("average_ticket_value_inr", prior_year)
        with signal_cols[0]:
            st.markdown("**Volume and value**")
            if tx_yoy is not None and tpv_yoy is not None and atv_yoy is not None:
                st.write(f"Transaction volume is **{tx_yoy:+.1%}** YoY; TPV is **{tpv_yoy:+.1%}**. Average ticket is **{atv_yoy:+.1%}**, indicating that volume and value are moving at different rates.")
            else:
                st.write("A same-quarter prior-year comparison is unavailable for this selection.")
        with signal_cols[1]:
            st.markdown("**Payment mix**")
            if category_leader is not None:
                st.write(f"**{category_leader['Category']}** is the largest reported category at **{category_leader['Share']:.1%}** of categorized transactions. Category-level TPV is not inferred when the source does not report it.")
            else:
                st.write("No category breakdown is available for this selection.")
        with signal_cols[2]:
            st.markdown("**Geographic concentration**")
            if not top_state_tx.empty and not top_district.empty:
                state_name = str(top_state_tx.iloc[0]["state"]).replace("-", " ").title()
                tpv_state_name = str(top_state_tpv.iloc[0]["state"]).replace("-", " ").title() if not top_state_tpv.empty else state_name
                district_name = str(top_district.iloc[0]["district"]).replace("-", " ").title()
                scope_label = selected_state if selected_state != "All India" else "India"
                state_text = f"{state_name} leads transaction volume and {tpv_state_name} leads TPV; the five largest states contribute {top5_tpv_share:.1%} of state TPV. " if top5_tpv_share is not None else ""
                district_share_text = f"The top 10 districts contribute {top10_district_share:.1%} of the reported total in {scope_label}." if top10_district_share is not None else ""
                st.write(state_text + f"{district_name} leads district volume for {scope_label}. " + district_share_text)
            else:
                st.write("State or district transaction records are not available for this selection.")

    if selected_state != "All India":
        with st.container(key="overview-section-state-snapshot"):
            st.subheader(f"State snapshot · {selected_state}")
            state_metric_rows = {}
            for metric_name in METRICS:
                sm = state_map(root, metric_name, y, q)
                match = sm[sm.state_key == state_key] if not sm.empty else pd.DataFrame()
                state_metric_rows[metric_name] = match.iloc[0].to_dict() if not match.empty else None
            row = st.columns(5, gap="small")
            txrow, urow, mrow = state_metric_rows.get("Transactions"), state_metric_rows.get("Users"), state_metric_rows.get("Merchants")
            state_atv = txrow.get("amount") / txrow.get("count") if txrow and txrow.get("count", 0) else None
            row[0].metric("Transactions", fmt_count(txrow.get("count")) if txrow else "—")
            row[1].metric("Payment value", fmt_payment_value(txrow.get("amount")) if txrow else "—")
            row[2].metric("Average ticket", fmt_average_ticket(state_atv))
            row[3].metric("Registered users", fmt_count(urow.get("count")) if urow else "—")
            row[4].metric("Registered merchants", fmt_count(mrow.get("count")) if mrow else "—")
            state_share = (txrow.get("count", 0) / tx.get("count", 1)) if txrow and tx.get("count") else 0
            st.info(f"**KEY TAKEAWAY**\n\n{selected_state} accounts for {state_share:.1%} of reported national transactions in {label}. Registration totals are cumulative snapshots.")

    with st.container(key="overview-section-trends"):
        st.subheader("Performance over time")
        trend_cols = st.columns(2, gap="large")
        chart_history = visible_history.copy()
        chart_history["Quarter"] = chart_history["period"].str[-1].map(lambda value: f"Q{value}") + " " + chart_history["period"].str[:4]
        chart_history["Transactions (bn)"] = pd.to_numeric(chart_history["transaction_count"], errors="coerce") / 1e9
        chart_history["TPV (₹ lakh crore)"] = pd.to_numeric(chart_history["transaction_amount_inr"], errors="coerce") / 1e12
        with trend_cols[0]:
            with st.container(key="overview-chart-transactions"):
                st.markdown("**Transaction volume**")
                fig = px.line(chart_history, x="Quarter", y="Transactions (bn)", markers=True, template="plotly_dark")
                fig.update_traces(line_color="#A77AFF", hovertemplate="%{x}<br>Transactions: %{y:.2f} bn<extra></extra>")
                fig.update_layout(paper_bgcolor="#090511", plot_bgcolor="#090511", font_color="#eee6ff", height=320,
                                  margin=dict(l=8, r=12, t=12, b=8), xaxis_title="", yaxis_title="Billions")
                fig.update_xaxes(gridcolor="#32253f", tickangle=-35)
                fig.update_yaxes(gridcolor="#32253f", tickformat=".0f")
                st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
                qoq_tx = period_change("transaction_count", previous_quarter)
                yoy_text = f"{tx_yoy:+.1%} YoY" if tx_yoy is not None else "YoY comparison unavailable"
                qoq_text = f"{qoq_tx:+.1%} QoQ" if qoq_tx is not None else "QoQ comparison unavailable"
                st.info(f"**KEY TAKEAWAY**\n\n{label} reached {fmt_count(tx.get('count'))} transactions ({yoy_text}; {qoq_text}). The time series shows sustained expansion; early-period growth rates should be read against a much smaller base.")
        with trend_cols[1]:
            with st.container(key="overview-chart-tpv"):
                st.markdown("**Total payment value (TPV)**")
                fig = px.line(chart_history, x="Quarter", y="TPV (₹ lakh crore)", markers=True, template="plotly_dark")
                fig.update_traces(line_color="#42B7C4", hovertemplate="%{x}<br>TPV: ₹%{y:.2f} lakh crore<extra></extra>")
                fig.update_layout(paper_bgcolor="#090511", plot_bgcolor="#090511", font_color="#eee6ff", height=320,
                                  margin=dict(l=8, r=12, t=12, b=8), xaxis_title="", yaxis_title="₹ lakh crore")
                fig.update_xaxes(gridcolor="#32253f", tickangle=-35)
                fig.update_yaxes(gridcolor="#32253f", tickformat=".0f")
                st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
                divergence = (tx_yoy - tpv_yoy) if tx_yoy is not None and tpv_yoy is not None else None
                divergence_text = f"Transaction growth outpaced TPV growth by {divergence * 100:.1f} percentage points" if divergence is not None else "Compare TPV with the transaction trend when a prior-year period is available"
                st.info(f"**KEY TAKEAWAY**\n\nTPV reached {fmt_payment_value(tx.get('amount'))} ({f'{tpv_yoy:+.1%} YoY' if tpv_yoy is not None else 'YoY comparison unavailable'}). {divergence_text}. TPV is payment value, not revenue.")

    with st.container(key="overview-section-mix"):
        st.subheader("Transaction and geographic leaders")
        ranking_cols = st.columns(2, gap="large")
        with ranking_cols[0]:
            with st.container(key="overview-chart-category-mix"):
                st.markdown("**Reported category mix**")
                if not categories.empty and category_total:
                    fig = px.bar(categories.sort_values("Transactions", ascending=True), x="Transactions", y="Category",
                                 orientation="h", template="plotly_dark", color="Category",
                                 color_discrete_map={"Business": "#A77AFF", "P2P": "#42B7C4", "Utilities": "#27CFA0"})
                    fig.update_traces(hovertemplate="%{y}<br>%{x:,.0f} transactions<extra></extra>")
                    fig.update_layout(paper_bgcolor="#090511", plot_bgcolor="#090511", font_color="#eee6ff", height=300,
                                      margin=dict(l=8, r=12, t=8, b=8), xaxis_title="Transactions", yaxis_title="", showlegend=False)
                    fig.update_xaxes(gridcolor="#32253f", tickformat="~s")
                    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
                    mix_text = ", ".join(f"{r['Category']} {r['Share']:.1%}" for _, r in categories.iterrows())
                    st.info(f"**KEY TAKEAWAY**\n\nCategory counts total {fmt_count(category_total)} for {label}. Mix: {mix_text}. Category TPV is not reported separately.")
                else:
                    st.info("Category detail is not available for this period.")

        with ranking_cols[1]:
            with st.container(key="overview-chart-top-states"):
                st.markdown("**Top states by transaction volume**")
                if not state_tx.empty:
                    top_states = state_tx.nlargest(10, "count").copy()
                    top_states["Label"] = top_states["state"].astype(str).str.replace("-", " ", regex=False).str.title()
                    top_states["Transactions (bn)"] = top_states["count"] / 1e9
                    top_states = top_states.sort_values("Transactions (bn)", ascending=True)
                    fig = px.bar(top_states, x="Transactions (bn)", y="Label", orientation="h", template="plotly_dark",
                                 color_discrete_sequence=["#42B7C4"])
                    fig.update_traces(hovertemplate="%{y}<br>%{x:.2f} billion transactions<extra></extra>")
                    fig.update_layout(paper_bgcolor="#090511", plot_bgcolor="#090511", font_color="#eee6ff", height=300,
                                      margin=dict(l=8, r=12, t=8, b=8), xaxis_title="Transactions (billions)", yaxis_title="", showlegend=False)
                    fig.update_xaxes(gridcolor="#32253f")
                    fig.update_yaxes(gridcolor="#32253f")
                    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
                    leader = state_tx.sort_values("count", ascending=False).iloc[0]
                    leader_share = leader["count"] / state_tx["count"].sum() if state_tx["count"].sum() else 0
                    st.info(f"**KEY TAKEAWAY**\n\n{str(leader['state']).replace('-', ' ').title()} leads with {fmt_count(leader['count'])} transactions ({leader_share:.1%} of state-recorded volume). The top five states contribute {top5_tpv_share:.1%} of state TPV.")
                else:
                    st.info("State transaction records are not available for this period.")

        district_cols = st.columns(2, gap="large")
        with district_cols[0]:
            with st.container(key="overview-chart-top-districts"):
                focus_label = selected_state if selected_state != "All India" else "India"
                st.markdown(f"**Top districts by transaction volume · {focus_label}**")
                if not district_focus.empty:
                    top_districts = district_focus.nlargest(10, "count").copy()
                    top_districts["Label"] = top_districts["district"].astype(str).str.replace("-", " ", regex=False).str.title()
                    top_districts["Transactions (m)"] = top_districts["count"] / 1e6
                    top_districts = top_districts.sort_values("Transactions (m)", ascending=True)
                    fig = px.bar(top_districts, x="Transactions (m)", y="Label", orientation="h", template="plotly_dark",
                                 color_discrete_sequence=["#A77AFF"])
                    fig.update_traces(hovertemplate="%{y}<br>%{x:.1f} million transactions<extra></extra>")
                    fig.update_layout(paper_bgcolor="#090511", plot_bgcolor="#090511", font_color="#eee6ff", height=340,
                                      margin=dict(l=8, r=12, t=8, b=8), xaxis_title="Transactions (millions)", yaxis_title="", showlegend=False)
                    fig.update_xaxes(gridcolor="#32253f")
                    fig.update_yaxes(gridcolor="#32253f")
                    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
                    leader = district_focus.sort_values("count", ascending=False).iloc[0]
                    st.info(f"**KEY TAKEAWAY**\n\n{str(leader['district']).replace('-', ' ').title()} leads {focus_label} with {fmt_count(leader['count'])} transactions. The top 10 districts represent {top10_district_share:.1%} of the reported district total in this view.")
                else:
                    st.info("District transaction records are not available for this selection.")

        with district_cols[1]:
            with st.container(key="overview-chart-tpv-concentration"):
                st.markdown("**State TPV concentration**")
                if not state_tx.empty and state_tx["amount"].sum():
                    concentration = state_tx.sort_values("amount", ascending=False).copy()
                    concentration["Rank"] = range(1, len(concentration) + 1)
                    concentration["Cumulative TPV share (%)"] = concentration["amount"].cumsum() / concentration["amount"].sum() * 100
                    fig = px.line(concentration, x="Rank", y="Cumulative TPV share (%)", markers=True, template="plotly_dark")
                    fig.add_hline(y=80, line_dash="dash", line_color="#F0B65A", annotation_text="80% reference")
                    fig.update_traces(line_color="#27CFA0", hovertemplate="Top %{x} states<br>Cumulative TPV: %{y:.1f}%<extra></extra>")
                    fig.update_layout(paper_bgcolor="#090511", plot_bgcolor="#090511", font_color="#eee6ff", height=340,
                                      margin=dict(l=8, r=12, t=8, b=8), xaxis_title="States / UTs, ranked by TPV", yaxis_title="Cumulative share (%)")
                    fig.update_xaxes(gridcolor="#32253f", dtick=5)
                    fig.update_yaxes(gridcolor="#32253f", range=[0, 103])
                    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
                    states_to_80 = int((concentration["Cumulative TPV share (%)"] < 80).sum() + 1)
                    st.info(f"**KEY TAKEAWAY**\n\nThe top five states contribute {top5_tpv_share:.1%} of TPV; {states_to_80} state/UTs account for at least 80%. Concentration describes distribution, not its cause.")
                else:
                    st.info("State TPV detail is not available for this period.")

    with st.container(key="overview-section-footprint"):
        st.subheader("Reported registered footprint")
        footprint_cols = st.columns(2, gap="large")
        for col, metric_name, value_col, series_label, color, snapshot in [
            (footprint_cols[0], "Registered users", "registered_users", "Users (m)", "#42B7C4", users),
            (footprint_cols[1], "Registered merchants", "registered_merchants", "Merchants (m)", "#27CFA0", merchants),
        ]:
            with col:
                with st.container(key=f"overview-chart-{metric_name.lower().replace(' ', '-')}"):
                    st.markdown(f"**{metric_name}**")
                    series = chart_history[["Quarter", value_col]].copy()
                    series[series_label] = pd.to_numeric(series[value_col], errors="coerce") / 1e6
                    fig = px.line(series, x="Quarter", y=series_label, markers=True, template="plotly_dark")
                    fig.update_traces(line_color=color, hovertemplate=f"%{{x}}<br>{metric_name}: %{{y:.1f}} million<extra></extra>")
                    fig.update_layout(paper_bgcolor="#090511", plot_bgcolor="#090511", font_color="#eee6ff", height=300,
                                      margin=dict(l=8, r=12, t=8, b=8), xaxis_title="", yaxis_title="Millions")
                    fig.update_xaxes(gridcolor="#32253f", tickangle=-35)
                    fig.update_yaxes(gridcolor="#32253f")
                    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
                    growth = period_change(value_col, prior_year)
                    growth_note = f"{growth:+.1%} YoY" if growth is not None else "YoY comparison unavailable"
                    st.info(f"**KEY TAKEAWAY**\n\n{fmt_count(snapshot.get('count'))} {metric_name.lower()} are reported in {label} ({growth_note}). These are cumulative registrations, not active or newly added accounts.")

    with st.container(key="overview-section-map"):
        with st.container(key="overview-chart-geographic-map"):
            st.subheader("Geographic distribution")
            _render_overview_map(root, map_metric, y, q, selected_state, map_level)
            if map_level == "States" and not state_map(root, map_metric, y, q).empty:
                map_frame = state_map(root, map_metric, y, q)
                map_leader = map_frame.sort_values("count", ascending=False).iloc[0]
                map_name = str(map_leader["state"]).replace("-", " ").title()
                map_value = fmt_count(map_leader["count"])
                map_insight = f"{map_name} has the largest reported {map_metric.lower()} total at {map_value} in {label}."
            elif map_level == "Districts" and not district_map(root, map_metric, y, q).empty:
                map_frame = district_map(root, map_metric, y, q)
                if state_key:
                    map_frame = map_frame[map_frame["state_key"] == state_key]
                if map_frame.empty:
                    map_insight = f"No district rows are available for {selected_state} in {label}."
                else:
                    map_leader = map_frame.sort_values("count", ascending=False).iloc[0]
                    map_name = str(map_leader["district"]).replace("-", " ").title()
                    map_insight = f"{map_name} leads reported {map_metric.lower()} volume in this map view at {fmt_count(map_leader['count'])}."
            else:
                map_insight = "Map geometry and cleaned geographic records are shown together; unmatched areas remain available in the accompanying data tables."
            if map_metric in ("Users", "Merchants"):
                map_insight += " Registered totals are cumulative snapshots."
            st.info(f"**KEY TAKEAWAY**\n\n{map_insight}")

    with st.expander("Open a detailed metric view"):
        nav_cols = st.columns(3, gap="large")
        metric_cards = [
            ("Transactions", "Volume, value and category mix", "transactions"),
            ("Users", "Registered users and geographic distribution", "users"),
            ("Merchants", "Registered merchant footprint", "merchants"),
        ]
        for col, (metric_name, note, card_key) in zip(nav_cols, metric_cards):
            with col:
                with st.container(key=f"overview-card-{card_key}"):
                    st.button(
                        f"**{metric_name}**\n\n{note}",
                        key=f"overview_open_{card_key}",
                        use_container_width=True,
                        on_click=_set_page,
                        args=(metric_name,),
                    )


def _render_user_merchant_analytics_v16(
    metric: str,
    selected_state: str,
    smap: pd.DataFrame,
    dmap: pd.DataFrame,
    quarters: list[tuple[int, int]],
    root: Path,
    y: int,
    q: int,
    ranking_level: str,
    amount_mode: bool,
) -> None:
    """Render analytical charts, then place the ranking table beside the donut."""
    value_label = "Registered users" if metric == "Users" else "Registered merchants"
    chart_colour = "#42B7C4" if metric == "Users" else "#27CFA0"

    state_chart = smap.copy() if isinstance(smap, pd.DataFrame) else pd.DataFrame()
    if not state_chart.empty and "count" in state_chart.columns:
        state_chart["Value"] = pd.to_numeric(state_chart["count"], errors="coerce").fillna(0)
        state_chart["Label"] = state_chart["state"].astype(str).str.replace("-", " ", regex=False).str.title()
        state_chart = state_chart[state_chart["Value"] > 0].sort_values("Value", ascending=False)

    district_chart = dmap.copy() if isinstance(dmap, pd.DataFrame) else pd.DataFrame()
    if not district_chart.empty and "count" in district_chart.columns:
        if selected_state != "All India" and "state_key" in district_chart.columns:
            district_chart = district_chart[district_chart["state_key"] == norm(selected_state)]
        district_chart["Value"] = pd.to_numeric(district_chart["count"], errors="coerce").fillna(0)
        district_chart["Label"] = district_chart["district"].astype(str).str.replace("-", " ", regex=False).str.title()
        district_chart = district_chart[district_chart["Value"] > 0].sort_values("Value", ascending=False)

    with st.container(key="page-section-geographic-distribution"):
        st.subheader(f"Geographic distribution · {value_label.lower()}")
        bar_left, bar_right = st.columns(2, gap="large")
        with bar_left:
            with st.container(key="page-chart-state-leaders"):
                st.markdown(f"**Top 15 states · {value_label}**")
                if not state_chart.empty:
                    chart = state_chart.head(15).sort_values("Value", ascending=True)
                    fig = px.bar(chart, x="Value", y="Label", orientation="h", template="plotly_dark",
                                 color_discrete_sequence=[chart_colour])
                    fig.update_traces(hovertemplate=f"%{{y}}<br>{value_label}: %{{x:,.0f}}<extra></extra>")
                    fig.update_layout(paper_bgcolor="#090511", plot_bgcolor="#090511", font_color="#eee6ff",
                                      height=350, margin=dict(l=8, r=12, t=8, b=8), xaxis_title=value_label,
                                      yaxis_title="", showlegend=False)
                    fig.update_xaxes(tickformat="~s", gridcolor="#32253f", zeroline=False)
                    fig.update_yaxes(gridcolor="#32253f", categoryorder="array", categoryarray=chart["Label"].tolist())
                    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
                else:
                    st.info("No state-level map records are published for this selection.")

        with bar_right:
            with st.container(key="page-chart-district-leaders"):
                district_heading = (f"Top 15 districts · {selected_state}" if selected_state != "All India"
                                    else "Top 15 districts · India")
                st.markdown(f"**{district_heading} · {value_label}**")
                if not district_chart.empty:
                    chart = district_chart.head(15).sort_values("Value", ascending=True)
                    fig = px.bar(chart, x="Value", y="Label", orientation="h", template="plotly_dark",
                                 color_discrete_sequence=["#A77AFF"])
                    fig.update_traces(hovertemplate=f"%{{y}}<br>{value_label}: %{{x:,.0f}}<extra></extra>")
                    fig.update_layout(paper_bgcolor="#090511", plot_bgcolor="#090511", font_color="#eee6ff",
                                      height=350, margin=dict(l=8, r=12, t=8, b=8), xaxis_title=value_label,
                                      yaxis_title="", showlegend=False)
                    fig.update_xaxes(tickformat="~s", gridcolor="#32253f", zeroline=False)
                    fig.update_yaxes(gridcolor="#32253f", categoryorder="array", categoryarray=chart["Label"].tolist())
                    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
                else:
                    st.info("No district-level map records are published for this selection.")

    share_source = state_chart.copy() if selected_state == "All India" else district_chart.copy()
    share_scope = "state map rows" if selected_state == "All India" else f"district map rows in {selected_state}"
    state_for_top = selected_state if ranking_level == "Districts" and selected_state != "All India" else None
    top = top_rows(root, metric, y, q, ranking_level, amount_mode, state_for_top)
    if not top.empty:
        top = top.head(10).copy()
        top["Formatted value"] = top["Value"].map(fmt_count)

    with st.container(key="page-section-share-and-ranking"):
        share_col, ranking_col = st.columns([1, 1.05], gap="large")
        with share_col:
            with st.container(key="page-chart-share"):
                st.markdown(f"**Geographic share · top 8 and other ({share_scope})**")
                if not share_source.empty:
                    share_top = share_source.sort_values("Value", ascending=False).head(8)[["Label", "Value"]].copy()
                    remaining = float(share_source["Value"].sum() - share_top["Value"].sum())
                    if remaining > 0:
                        share_top.loc[len(share_top)] = ["Other", remaining]
                    pie = px.pie(share_top, names="Label", values="Value", hole=0.58, template="plotly_dark",
                                 color_discrete_sequence=["#3E5B8B", "#41A5BE", "#58B8A7", "#A4B37A",
                                                          "#F0B65A", "#EE7C52", "#D95757", "#A77AFF", "#59436F"])
                    pie.update_traces(textposition="inside", textinfo="percent",
                                      hovertemplate=f"%{{label}}<br>{value_label}: %{{value:,.0f}}<br>Share: %{{percent}}<extra></extra>")
                    pie.update_layout(paper_bgcolor="#090511", plot_bgcolor="#090511", font_color="#eee6ff",
                                      height=350, margin=dict(l=8, r=8, t=8, b=8), legend_title_text="",
                                      legend=dict(orientation="h", yanchor="bottom", y=-0.10, xanchor="center", x=0.5))
                    st.plotly_chart(pie, use_container_width=True, config={"displayModeBar": False})
                else:
                    st.info("No geographic-share values are available for this selection.")

        with ranking_col:
            with st.container(key="page-chart-ranking"):
                st.markdown(f"**Top 10 · {ranking_level}**")
                if not top.empty:
                    st.dataframe(top[["Name", "Formatted value"]], use_container_width=True,
                                 hide_index=True, height=350)
                    st.download_button("Download top ranking (CSV)",
                                       top[["Name", "Value"]].to_csv(index=False).encode("utf-8-sig"),
                                       file_name=f"phonepe_top_{ranking_level.lower()}_{y}_Q{q}_{metric.lower()}.csv",
                                       mime="text/csv", key=f"download_top_{metric.lower()}_{y}_{q}")
                else:
                    st.info("No top-ranking rows were found for this metric and quarter.")

    if metric == "Merchants":
        st.caption("Merchant counts are cumulative life-to-date snapshots for each quarter, not new merchant additions during that quarter.")
    else:
        st.caption("Registered-user totals are notebook-cleaned reported snapshots. App-opens and device-brand KPIs are omitted because they are not supplied in this aggregate record.")


def _render_metric_page(root: Path, metric: str, y: int, q: int, selected_state: str,
                        level: str, amount_mode: bool, ranking_level: str) -> None:
    label = f"Q{q} {y}"
    state_key = norm(selected_state) if selected_state != "All India" else None
    snap = country_snapshot(root, metric, y, q)
    smap = state_map(root, metric, y, q)
    dmap = district_map(root, metric, y, q)
    qs = quarters_available(root, metric)
    value_col = ("amount" if amount_mode else "count") if metric == "Transactions" else "count"
    title = ("Transaction value" if metric == "Transactions" and amount_mode else
             "Transaction count" if metric == "Transactions" else
             "Registered users" if metric == "Users" else "Registered merchants")
    fmt = fmt_inr if metric == "Transactions" and amount_mode else fmt_count

    with st.container(key="page-section-summary"):
        st.subheader(f"Selected scope summary · {label}")
        if metric == "Transactions":
            atv = snap["amount"] / snap["count"] if snap.get("amount") is not None and snap.get("count", 0) else None
            k = st.columns(3)
            k[0].metric("All transactions", fmt_count(snap["count"]))
            k[1].metric("Total payment value", fmt_payment_value(snap.get("amount")))
            k[2].metric("Average transaction value", fmt_average_ticket(atv))
            if not any(c.get("Amount") is not None for c in snap.get("categories", [])):
                st.caption("Category-level TPV is not provided by the source. Total TPV comes from the cleaned notebook tables.")
        elif metric == "Users":
            k = st.columns(3)
            k[0].metric("Registered users", fmt_count(snap["count"]))
            k[1].metric("States with map records", f"{smap.state_key.nunique():,}" if not smap.empty else "—")
            k[2].metric("District records", f"{len(dmap):,}" if not dmap.empty else "—")
        else:
            k = st.columns(3)
            k[0].metric("Registered merchants", fmt_count(snap["count"]))
            k[1].metric("States with map records", f"{smap.state_key.nunique():,}" if not smap.empty else "—")
            k[2].metric("District records", f"{len(dmap):,}" if not dmap.empty else "—")
            st.caption("Registered merchant totals are cumulative life-to-date counts, not new merchant additions during this quarter.")

    state_agg = None
    if selected_state != "All India":
        with st.container(key="page-section-state-detail"):
            state_agg = state_aggregate(root, metric, selected_state, y, q)
            if state_agg.get("available"):
                st.subheader(f"{selected_state} · notebook-processed detail")
                if metric == "Transactions" and state_agg.get("categories"):
                    cat_state = pd.DataFrame(state_agg["categories"])
                    total = float(cat_state["Transactions"].sum())
                    raw = cat_state["Transactions"].copy()
                    cat_state["Transactions"] = raw.map(fmt_count)
                    cat_state["Share"] = raw.div(total).fillna(0).map(lambda z: f"{z:.1%}")
                    st.dataframe(cat_state[["Category", "Transactions", "Share"]], use_container_width=True, hide_index=True)
                elif state_agg.get("count") is not None:
                    st.metric("Registered users" if metric == "Users" else "Registered merchants", fmt_count(state_agg["count"]))
            else:
                st.caption(f"No cleaned {metric.lower()} aggregate was found for {selected_state} in {label}.")

    # User and merchant chart pages get a balanced donut + ranking row.
    if metric in ("Users", "Merchants"):
        _render_user_merchant_analytics_v16(metric, selected_state, smap, dmap, qs,
                                            root, y, q, ranking_level, amount_mode)
    else:
        with st.container(key="page-section-analysis"):
            st.subheader(f"Rankings & category mix · {label}")
            rank_col, cat_col = st.columns([1.05, 1], gap="large")
            with rank_col:
                st.markdown(f"**Top 10 · {ranking_level}**")
                state_for_top = selected_state if ranking_level == "Districts" and selected_state != "All India" else None
                top = top_rows(root, metric, y, q, ranking_level, amount_mode, state_for_top)
                if not top.empty:
                    top = top.head(10).copy()
                    top["Formatted value"] = top.Value.map(fmt)
                    st.dataframe(top[["Name", "Formatted value"]], use_container_width=True, hide_index=True, height=350)
                    st.download_button("Download top ranking (CSV)", top[["Name", "Value"]].to_csv(index=False).encode("utf-8-sig"),
                                       file_name=f"phonepe_top_{ranking_level.lower()}_{y}_Q{q}_{metric.lower()}.csv", mime="text/csv")
                else:
                    st.info("No top-ranking rows were found for this metric and quarter.")
            with cat_col:
                if snap.get("categories"):
                    st.markdown("**India transaction categories**")
                    cat = pd.DataFrame(snap["categories"])
                    raw_counts = cat["Transactions"].copy()
                    cat["Transactions"] = raw_counts.map(fmt_count)
                    cat["Share"] = raw_counts.div(raw_counts.sum()).fillna(0).map(lambda z: f"{z:.1%}")
                    st.dataframe(cat[["Category", "Transactions", "Share"]], use_container_width=True, hide_index=True)
                    if not any(c.get("Amount") is not None for c in snap["categories"]):
                        st.caption("Category-level payment value is not present in the cleaned data. Category TPV is intentionally not estimated.")
                    st.download_button("Download category mix (CSV)", pd.DataFrame(snap["categories"]).to_csv(index=False).encode("utf-8-sig"),
                                       file_name=f"phonepe_transaction_categories_{y}_Q{q}.csv", mime="text/csv")
                else:
                    st.caption("No category breakdown is published for this selection.")

    with st.container(key="page-section-geographic-map"):
        st.subheader(f"Geographic map · {('India' if selected_state == 'All India' else selected_state)} {metric.lower()}")
        st.caption("Map values use the notebook-cleaned tables. Choose States or Districts above; local boundaries provide the map shapes.")
        if level == "Districts":
            st.caption(f"{title} · {label}. State colours are shown nationally; district details appear when you zoom in (zoom level 5.6+).")
            map_df = dmap.copy()
            if state_key and not map_df.empty:
                map_df = map_df[map_df.state_key == state_key]
            district_geo_path = GEO_DATA_DIR / "district_boundaries.geojson"
            state_geo_path = GEO_DATA_DIR / "state_boundaries.geojson"
            state_geo, district_geo = read_geo(state_geo_path), read_geo(district_geo_path)
            state_df = smap.copy()
            if not state_df.empty:
                state_df["value"] = state_df[value_col]
                state_df["value_display"] = state_df[value_col].map(fmt)
            if not map_df.empty:
                map_df["value"] = map_df[value_col]
                map_df["value_display"] = map_df[value_col].map(fmt)
            state_joined = district_joined = None
            if state_geo and not state_df.empty:
                state_joined, _, _ = join_geo(state_geo, state_df, "States", "value", None)
            if district_geo and not map_df.empty:
                district_joined, matched, feature_count = join_geo(district_geo, map_df, "Districts", "value", state_key)
                data_matched, data_total, data_missing = geo_data_coverage(district_joined or {"features": []}, map_df, "Districts")
                st.caption(f"Local boundary coverage: {matched:,}/{feature_count:,} geometry features matched; {data_matched:,}/{data_total:,} notebook-cleaned district records have a polygon.")
                if data_missing:
                    st.warning(f"{len(data_missing):,} notebook-cleaned district records have no matching local polygon. Their PhonePe data remains available in the district table. Examples: {', '.join(data_missing[:5])}")
            view = geo_view(district_joined or {"features": []}, state_key)
            if state_joined or district_joined:
                render_maplibre(state_joined, district_joined, view, level, title, metric_kind=metric, period_label=label)
            else:
                st.warning("No matching state or district geometries were available for this quarter and metric.")
            if state_geo is None:
                st.warning(f"State boundary geometry not found: {state_geo_path}")
            if district_geo is None:
                st.warning(f"District boundary geometry not found: {district_geo_path}")
        else:
            st.caption(f"{title} · {label}. State choropleth with distinct state boundaries.")
            map_df = smap.copy()
            geo_path = GEO_DATA_DIR / "state_boundaries.geojson"
            if not map_df.empty:
                map_df["value"] = map_df[value_col]
                map_df["value_display"] = map_df[value_col].map(fmt)
            geo = read_geo(geo_path)
            if geo and not map_df.empty:
                joined, matched, feature_count = join_geo(geo, map_df, "States", "value", None)
                view = pdk.ViewState(latitude=22.5, longitude=82.5, zoom=3.2, pitch=0, bearing=0)
                render_maplibre(joined, None, view, "States", title, metric_kind=metric, period_label=label)
                st.caption(f"State boundary coverage: {matched:,}/{feature_count:,} geometry features matched.")
            elif geo is None:
                st.warning(f"State boundary geometry not found: {geo_path}")
            elif map_df.empty:
                st.warning("No notebook-cleaned state rows were found for this metric and quarter.")

    with st.container(key="page-section-district-details"):
        if level == "Districts":
            st.subheader(f"District details · {selected_state}")
            st.caption(f"All notebook-processed PhonePe district records for {label}; this table does not depend on boundary matching or map hover.")
            details = dmap.copy()
            if selected_state != "All India" and not details.empty:
                details = details[details["state_key"] == state_key]
            if not details.empty:
                details = details.sort_values(value_col, ascending=False).copy()
                details["State"] = details["state"].str.replace("-", " ").str.title()
                details["District"] = details["district"].str.title()
                details["Selected metric"] = details[value_col].map(fmt)
                columns = ["State", "District", "Selected metric"]
                if metric == "Transactions":
                    details["Transaction count"] = details["count"].map(fmt_count)
                    details["Transaction value"] = details["amount"].map(fmt_payment_value)
                    columns = ["State", "District", "Transaction count", "Transaction value"]
                st.metric("Notebook district rows", f"{len(details):,}")
                st.dataframe(details[columns], use_container_width=True, hide_index=True, height=440)
                csv_cols = [c for c in ["state", "district", "count", "amount", "secondary_count"] if c in details.columns]
                st.download_button("Download district data (CSV)", details[csv_cols].to_csv(index=False).encode("utf-8-sig"),
                                   file_name=f"phonepe_districts_{y}_Q{q}_{metric.lower()}.csv", mime="text/csv")
            else:
                st.warning("No notebook-cleaned district rows were found for this metric and quarter.")

    with st.container(key="page-section-quarterly-trend"):
        trend_heading = ("Quarterly trend · registered merchants (cumulative snapshots)"
                         if metric == "Merchants" else
                         "Quarterly trend · registered users (reported totals)" if metric == "Users" else
                         f"Quarterly trend · {metric} · notebook-cleaned refreshed series")
        st.subheader(trend_heading)
        trend = []
        for yy, qq in qs:
            point = country_snapshot(root, metric, yy, qq)
            value = (point["amount"] if amount_mode else point["count"]) if metric == "Transactions" else point["count"]
            trend.append({"Quarter": f"Q{qq} {yy}", "Value": value})
        if trend:
            fig = px.line(pd.DataFrame(trend), x="Quarter", y="Value", markers=True, template="plotly_dark")
            fig.update_layout(paper_bgcolor="#090511", plot_bgcolor="#090511", font_color="#eee6ff", height=340,
                              xaxis_title="", yaxis_title=title)
            st.plotly_chart(fig, use_container_width=True)


def main():
    page = _render_sidebar()
    if page == "Overview":
        with st.container(key="overview-hero"):
            logo_col, heading_col = st.columns([0.08, 1], gap="small", vertical_alignment="center")
            with logo_col:
                st.image(str(PROJECT_ROOT / "images" / "phonepe_logo_circle.png"), width=64)
            with heading_col:
                st.markdown(
                    '<div class="overview-kicker">PHONEPE PULSE &nbsp; / &nbsp; INDIA PAYMENTS INTELLIGENCE</div>'
                    '<div class="overview-hero-title">India Pulse Overview</div>'
                    '<div class="overview-hero-copy">National scale, payment mix, and geographic trends at a glance.</div>'
                    '<div class="overview-hero-rule"></div>',
                    unsafe_allow_html=True,
                )
    else:
        hero_copy = {
            "Transactions": "Volume, payment value, and category mix for the selected quarter.",
            "Users": "Registered user footprint and geographic distribution.",
            "Merchants": "Registered merchant footprint and geographic distribution.",
            "Data coverage": "Source completeness, reconciliation, and notebook quality checks.",
        }
        with st.container(key="page-hero"):
            logo_col, heading_col = st.columns([0.08, 1], gap="small", vertical_alignment="center")
            with logo_col:
                st.image(str(PROJECT_ROOT / "images" / "phonepe_logo_circle.png"), width=64)
            with heading_col:
                st.markdown(
                    f'<div class="overview-kicker">PHONEPE PULSE &nbsp; / &nbsp; INDIA PAYMENTS INTELLIGENCE</div>'
                    f'<div class="overview-hero-title">{page}</div>'
                    f'<div class="overview-hero-copy">{hero_copy.get(page, "Notebook-cleaned PhonePe Pulse data.")}</div>'
                    '<div class="overview-hero-rule"></div>',
                    unsafe_allow_html=True,
                )

    # Load the notebook exports. The app does not read raw PhonePe JSON files.
    root = find_data_root("")
    if root is None:
        st.error("Notebook cleaned-data folder was not found.")
        st.caption("Run the analysis notebook first so it creates outputs/cleaned_data/*.csv, then refresh this page.")
        st.stop()

    if page == "Overview":
        with st.container(key="overview-filter-panel"):
            st.subheader("Report filters")
            y, q, selected_state, level, amount_mode, extra_filter = _render_filter_bar(root, page)
    else:
        with st.container(key="page-filter-panel"):
            st.subheader("Report filters")
            y, q, selected_state, level, amount_mode, extra_filter = _render_filter_bar(root, page)
    if page == "Overview":
        _render_overview(root, y, q, selected_state, level, extra_filter)
    elif page in METRICS:
        _render_metric_page(root, page, y, q, selected_state, level, amount_mode, extra_filter)
    else:
        _render_data_coverage(root, extra_filter, y, q)


if __name__ == "__main__":
    main()
