# Global Energy Market Intelligence & Analytics Platform

## Project Overview
An end-to-end data analytics project that explores global energy consumption and production patterns, compares energy trends across countries, analyzes the relationship between GDP and energy consumption, and forecasts India's future energy demand.

The project uses Python, SQL, Statistics, Machine Learning and Power BI to transform raw energy data into meaningful business insights.

## Objectives
- Analyze historical energy consumption trends.
- Identify the leading energy-consuming countries.
- Compare oil, coal, gas and nuclear production.
- Study the relationship between GDP and energy consumption.
- Perform statistical analysis and identify outliers.
- Forecast India's energy consumption from 2025 to 2030.
- Build an interactive Power BI dashboard.

## Tools & Technologies
- **Python:** Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn
- **SQL:** SQLite
- **Statistics:** Descriptive statistics, correlation, hypothesis testing, regression
- **Forecasting:** Linear Regression, Polynomial Regression, ARIMA
- **Visualization:** Power BI
- **Environment:** Jupyter Notebook, VS Code

## Project Workflow

### 1. Data Understanding and Cleaning
- Inspected the raw dataset.
- Examined missing values, duplicates and data types.
- Prepared structured datasets for analysis.

### 2. Exploratory Data Analysis
- Analyzed energy consumption across countries and years.
- Compared energy production by source.
- Studied country-wise energy trends.
- Examined distributions, correlations and outliers.

### 3. SQL Analysis
Used SQL queries to perform:
- Aggregations and grouping.
- Filtering and sorting.
- Joins, subqueries and CTEs.
- Window functions and ranking.
- Year-wise energy comparisons.

### 4. Statistical Analysis
- Descriptive statistics and percentiles.
- Outlier detection using the IQR method.
- Correlation analysis.
- Hypothesis testing.
- Regression analysis.

### 5. Forecasting
Developed and compared forecasting models to estimate India's energy consumption for 2025–2030.

The polynomial regression model was selected based on its test-set performance, although its advantage over linear regression was marginal.

### 6. Power BI Dashboard
Created a two-page dashboard:

**Global Energy Overview**
- Top energy-consuming entities.
- Energy production by source.
- Historical energy consumption trends.

**India Energy Forecast**
- Forecasted energy consumption from 2025 to 2030.
- Key insights from the forecast.

## Key Findings
- China was the largest energy-consuming entity in the 2024 analysis.
- Oil and coal accounted for the largest portions of the four-source production comparison.
- GDP and energy consumption showed a strong positive correlation in the 2022 analysis.
- India's energy consumption trend showed continued growth.
- The forecasting model projects India's consumption to increase from approximately 10,573 TWh in 2025 to 12,081 TWh in 2030.

## Project Structure
```text
global-energy-market-intelligence/
│
├── data/
├── models/
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_exploratory_data_analysis.ipynb
│   └── data/
├── sql/
├── src/
│   └── download_data.py
├── energy_analysis.db
├── Global Energy Market Intelligence.pdf
└── README.md
```

## Limitations
- The analysis uses available historical data and is subject to missing values.
- GDP analysis uses 2022 because of better data coverage.
- The production comparison includes four sources: oil, coal, gas and nuclear; it is not a complete energy mix.
- Some dataset entities represent regional aggregates or territories.
- Forecasts are model-based estimates, not official energy-demand projections.

## Conclusion
This project demonstrates an end-to-end analytics workflow, from data preparation and SQL analysis to statistical modeling, forecasting and business intelligence dashboard development.

It highlights how data analytics can support energy-market understanding and long-term planning.