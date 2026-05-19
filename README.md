# Sales Forecasting Dashboard

An end-to-end sales forecasting project using ARIMA and Facebook Prophet,
with an interactive Streamlit dashboard.

## Project Structure
```
sales_forecast_project/
├── data/
│   ├── raw/          # Original downloaded datasets
│   └── processed/    # Cleaned, transformed data
├── notebooks/        # Jupyter notebooks for EDA and modeling
├── models/           # Saved trained models (.pkl)
├── app/              # Streamlit dashboard code
├── outputs/          # Charts, reports, exports
└── requirements.txt
```

## Setup
```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Run Dashboard
```bash
streamlit run app/dashboard.py
```
