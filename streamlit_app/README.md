# Streamlit dashboard

`app.py` is the active PhonePe Pulse dashboard. For the full data refresh and reproduction workflow, see [the project reproduction guide](../docs/REPRODUCING_THE_PROJECT.md).

From the project root, run:

```powershell
.\.venv_streamlit\Scripts\python.exe -m streamlit run .\streamlit_app\app.py --server.port 8502
```

The dashboard reads cleaned tables from `outputs/cleaned_data/`. Map shapes are loaded from `streamlit_app/geo-data/`; they do not supply metric values. To install the dashboard environment, use:

```powershell
.\.venv_streamlit\Scripts\python.exe -m pip install -r .\streamlit_app\requirements.txt
```
