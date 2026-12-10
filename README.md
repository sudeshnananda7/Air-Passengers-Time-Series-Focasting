# 📈 Air Passenger Forecast using ARIMA & SARIMA

This project presents a **comprehensive time series forecasting system** for predicting monthly air passenger volumes in Russia using the **Russian Passenger Air Service dataset (2007–2020)**. The project leverages **ARIMA and SARIMA models** to capture both trends and seasonality in the data. 

The system includes a **main HTML-based graphical user interface (GUI)** for detailed forecasting visualization and user interaction, along with an additional **Streamlit-based GUI as a delighter feature** for quick, interactive forecasting.

---

## 🧩 Problem Description

Air passenger demand forecasting is essential for **airlines, airports, and policymakers** to make critical decisions in **capacity planning, resource allocation, revenue management, and infrastructure development**.

### Project Objectives:
- Build accurate time series forecasting models for monthly air passenger traffic.
- Address challenges like non-stationarity, seasonal fluctuations, outliers, and missing data.
- Automate the complete forecasting process from data ingestion to model training and result visualization.
- Provide a **user-friendly HTML-based GUI** for primary forecasting operations.
- Offer a **Streamlit-based delighter GUI** for lightweight forecasting and quick explorations.

### Problem Statement:
**"How can air passenger traffic in Russian airports be accurately forecasted using SARIMA, considering seasonal patterns, anomalies, and structural shifts in the data?"**

---

## 📚 Methodology

### 1. **Data Acquisition and Preprocessing**
- Dataset: **Russian Passenger Air Service (2007–2020)** from Kaggle.
- Data processing:
  - Standardizing airport names.
  - Handling missing values.
  - Outlier and anomaly detection using **Z-Score (threshold > 3)**.

### 2. **Exploratory Data Analysis (EDA)**
- Visualization of trends, seasonality, and outliers.
- Seasonal decomposition (additive and multiplicative) to separate trend, seasonality, and residuals.

### 3. **Stationarity Testing and Transformation**
- **Augmented Dickey-Fuller (ADF) Test** to check stationarity.
- Differencing applied to achieve stationarity.

### 4. **Model Building and Tuning**
- ARIMA and SARIMA models developed:
  - ARIMA for baseline modeling.
  - SARIMA for seasonal pattern modeling.
- Hyperparameter tuning via manual grid search based on **AIC (Akaike Information Criterion)**.

### 5. **Forecasting and Evaluation**
- Forecast future air passenger volumes using SARIMA.
- Model evaluation using:
  - **Root Mean Squared Error (RMSE)**
  - **Mean Absolute Error (MAE)**
- Time series cross-validation for robust performance validation.

### 6. **GUI Development**
#### ✅ Primary Interface:
- **HTML-based passenger analysis dashboard.**
- File Path:  
  `...\Code\APFS\passenger_analysis_dashboard.html`
- Features:
  - Interactive visualization of forecasts.
  - Custom airport and date selection.
  - Downloadable forecast reports.

#### 🎯 Delighter Feature:
- **Streamlit-based GUI** (Supplementary)
- Features:
  - Quick CSV uploads.
  - Rapid forecasting previews.
  - Lightweight, real-time user interaction.

### 7. **Monitoring and Updating**
- Pipeline for:
  - Continuous data integration.
  - Anomaly detection.
  - Scheduled model retraining.
- Supports data ingestion from CSV files, APIs, or scheduled cron jobs.
- Automated test and validation functions ensure system robustness.

---

## 📊 Dataset

- **Dataset Name:** Russian Passenger Air Service (2007–2020)
- **Source:** [Kaggle - Russian Passenger Air Service Dataset](https://www.kaggle.com/datasets/vitaliymalev/russian-passenger-air-service-20072020)
- **Size:** ~5,120 records from over 100 airports
- **Fields:**
  - Year, Month
  - Airport Name
  - Monthly Passenger Count

---

## 🔧 Technologies Used

- **Programming Language:** Python
- **Libraries:**
  - Pandas, NumPy – Data processing and computation
  - Matplotlib, Seaborn – Data visualization
  - Statsmodels – ARIMA and SARIMA modeling
  - Scipy – Statistical analysis
  - Sklearn – Model evaluation
  - Streamlit – Delighter GUI development
- **Tools:**
  - Jupyter Notebook – Development environment
  - HTML – Primary GUI
  - Cron Jobs (Optional) – Scheduling for monitoring pipeline

---

## 📝 Results

- SARIMA model provided **highly accurate forecasts** with low RMSE and MAE.
- Successfully modeled **seasonal patterns and anomalies**.
- Developed a **robust HTML-based GUI** for the main forecasting dashboard.
- Streamlit GUI provided an additional, quick-forecasting interface.
- Time series cross-validation validated the model’s generalization capability.
- Monitoring pipeline enables **automatic updates and anomaly detection**.

---

## 🧑‍💻 Authors

- Sudeshna Nanda (7026003)
- Subash Karapparambu Suresh Kumar (7026794)
- Lavanya Srinivas (7026797)

---

## 🧑‍🏫 Examiner

- **Prof. Dr. Elmar Wings**

---

## 🚀 Application Features

### Main GUI (HTML-Based Dashboard)
- 📂 CSV data upload.
- ✈️ Airport-specific forecasting.
- 📊 Visualization of predicted trends.
- 📅 Custom forecast horizon selection.
- 💾 Forecast report download.

### Delighter GUI (Streamlit)
- Quick CSV uploads.
- Rapid forecast generation.
- Simple, lightweight interaction.

### Monitoring System
- 🔄 Automated data ingestion and model updates.
- ✅ Outlier and anomaly detection.
- 📅 Scheduled model retraining.
- 🔍 Automated testing and system validation.

---

## ✅ Future Enhancements

- Integration with live air traffic APIs for real-time forecasts.
- Support for multivariate time series forecasting.
- Cloud-based deployment for broader accessibility.
- Advanced anomaly detection and alert mechanisms.

---


## 📂 Project Folder Structure

```text
BA25-03-Time-Series/
├── Code/
│   ├── APFS/
│   │   ├── AirPassengerForecasting_WithTests.ipynb
│   │   ├── AirPassengerForecastingUsingSARIMA.ipynb
│   │   ├── differenced_passenger_count_over_time.png
│   │   ├── distribution_of_passengers_after_cleaning.png
│   │   ├── passenger_analysis_dashboard.html
│   │   ├── passenger_count_over_time_after_cleaning.png
│   │   ├── russian_passenger_air_service_2.xlsx
│   │   ├── sarima_forecast_2020_2025.png
│   │   ├── sarima_forecast_focus_2020_2025.png
│   │   └── seasonal_decomposition.png
│   ├── Doxygen/
│   │   ├── docbook/
│   │   ├── html/
│   │   ├── latex/
│   │   ├── rtf/
│   │   ├── xml/
│   │   ├── AirPassengerscode_doxygen_full.py
│   │   └── Doxyfile
│   ├── Doxygen_Report_Codes/
│   ├── HelloWorld/
│   ├── SampleCode/
│   │   ├── AirPassengerForecastingUsingSARIMA.ipynb
│   │   ├── RusAirPasCode.ipynb
│   │   ├── russian_air_service_CARGO_AND_PARCELS.xlsx
│   │   └── russian_passenger_air_service_2.xlsx
│   └── SARIMAExampleCode.py
├── Documents/
│   ├── LiteraturePresentation/
│   │   ├── Documents/
│   │   ├── img/
│   │   ├── slides/
│   │   └── LiteraturePresentation.[aux|bbl|pdf|tex|...]
│   ├── LiteratureResearch/
│   ├── Manuals/
│   ├── Literature.bib
│   └── MyLiterature.bib
├── Doxygen_Report_Codes/
├── Manual/
│   ├── Chapters/
│   ├── General/
│   ├── APFManual.pdf
│   └── APFManual.tex
├── ManualStreamLitGUI/
│   ├── Chapters/
│   ├── General/
│   ├── APFManual.pdf
│   └── APFManual.tex
├── Poster/
├── Presentations/
├── ProjectManagement/
├── report/
│   ├── Contents/
│   ├── General/
│   ├── Images/
│   ├── tikz/
│   └── AirPassengerForecast.[aux|bbl|pdf|...]
├── .gitignore
├── .Rhistory
├── author.xlsx
└── README.md

