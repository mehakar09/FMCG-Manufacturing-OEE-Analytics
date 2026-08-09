# FMCG Manufacturing OEE Analytics and ML Prediction

An end-to-end manufacturing analytics project combining **OEE analysis, machine learning, and Power BI** to evaluate production performance, identify operational inefficiencies, and predict next-period OEE.

## Project Overview

Manufacturing operations generate production, downtime, defect, shift, product, and machine-level data. This project transforms these operational records into manufacturing KPIs, predictive features, ML predictions, and interactive business intelligence dashboards.

The project covers:

- Overall Equipment Effectiveness (OEE) analysis
- Production and target performance
- Downtime and defect analysis
- Exploratory Data Analysis (EDA)
- Feature engineering for manufacturing data
- Next-period OEE prediction
- Model comparison and evaluation
- Feature importance analysis
- Interactive Power BI dashboards

## OEE Analysis

OEE is calculated using three components:

```text
OEE = Availability × Performance × Quality

Availability = Run Time / Planned Production Time

Performance =
(Ideal Cycle Time × Total Count) / Run Time

Quality = Good Count / Total Count
```

These metrics are used to evaluate equipment effectiveness and identify production losses.

## Machine Learning

### Prediction Objective

The ML task is formulated as a regression problem to predict:

```text
Next_Period_OEE
```

The model uses historical OEE and operational manufacturing features such as production performance, capacity utilization, machine characteristics, downtime, defect-related information, and historical performance indicators.

### Models

Two models were evaluated:

- Linear Regression as the baseline
- XGBoost Regression

### Model Results

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Linear Regression | 0.02 | 0.03 | 0.32 |
| XGBoost | 0.02 | 0.03 | 0.30 |

The current XGBoost results correspond approximately to:

- MAE: 2.20 percentage points
- RMSE: 2.86 percentage points
- R²: 0.30

The project reports the actual experimental results without assuming that a more complex model is automatically better.

## Explainability

Feature importance analysis is used to identify the operational variables contributing most to OEE predictions.

The ML analysis and dashboard provide visibility into important drivers such as machine characteristics, cycle time, historical OEE, and capacity-related variables.

## Power BI Dashboard

The Power BI report contains two pages.

### 1. Executive Dashboard

The executive view focuses on manufacturing performance and includes:

- OEE
- Availability
- Performance
- Quality
- Actual Production
- Production Target Attainment
- Defect Rate
- Unplanned Downtime
- OEE by Production Line
- OEE Trend
- Actual Production vs Target
- Unplanned Downtime by Production Line

### 2. ML Insights

The ML page connects predictive analytics with manufacturing performance and includes:

- Prediction MAE
- Prediction RMSE
- Model R²
- Actual vs Predicted OEE
- Average Prediction Error by Production Line
- Top Drivers of OEE Prediction
- Prediction Error Over Time
- Model Performance Comparison

## Dashboard Screenshots

### Executive Dashboard

![Executive Dashboard](./images/executive_dashboard.jpg)

### ML Insights Dashboard

![ML Insights Dashboard](./images/ml_dashboard.jpg)


## Technology Stack

**Programming and Data Analysis**
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

**Machine Learning**
- Scikit-learn
- XGBoost

**Development**
- Jupyter Notebook
- Git
- GitHub

**Business Intelligence**
- Microsoft Power BI

## Project Structure

```text
FMCG-Manufacturing-OEE-Analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── OEE ML analysis notebook
│
├── src/
│   ├── data preparation
│   └── validation utilities
│
├── powerbi/
│   └── Power BI report
│
├── images/
│   ├── executive_dashboard.png
│   └── ml_dashboard.png
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Getting Started

Clone the repository:

```bash
git clone https://github.com/mehakar09/FMCG-Manufacturing-OEE-Analytics.git
cd FMCG-Manufacturing-OEE-Analytics
```

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Start Jupyter Notebook:

```bash
jupyter notebook
```

Open the notebook inside the `notebooks/` directory and run the cells sequentially to reproduce the data analysis, feature engineering, model training, evaluation, and prediction workflow.

The Power BI report can be opened using Microsoft Power BI Desktop.

## Key Outcomes

The project demonstrates an end-to-end workflow connecting manufacturing engineering concepts with data analytics and machine learning:

- Manufacturing KPI calculation
- OEE-based performance analysis
- Operational feature engineering
- Predictive OEE modeling
- Model evaluation
- Feature importance analysis
- Interactive business intelligence dashboards

## Future Improvements

Potential extensions include:

- Hyperparameter tuning
- Additional historical and lag-based features
- Improved time-series forecasting
- Predictive downtime analysis
- Production anomaly detection
- Automated model retraining
- Real-time manufacturing data integration

## Author

**Mehak Arora**

B.Tech in Mechanical and Automation Engineering
