## @file arima_forecast.py
## @brief Load time series data, fit an ARIMA model, and plot 12-month forecast.
## @author Lavanya
## @date 2025-06-18

## @brief Import pandas for data manipulation
import pandas as pd

## @brief Import ARIMA model from statsmodels
from statsmodels.tsa.arima.model import ARIMA

## @brief Import matplotlib for plotting
import matplotlib.pyplot as plt

## @brief Load the AirPassengers time series dataset
data = pd.read_csv('AirPassengers.csv', index_col='Month', parse_dates=True)
ts = data['#Passengers']

## @brief Fit an ARIMA(1,1,1) model to the time series
model = ARIMA(ts, order=(1,1,1))
results = model.fit()

## @brief Forecast the next 12 time steps using the trained model
forecast = results.forecast(steps=12)

## @brief Plot the original time series and forecasted values
ts.plot(label='Actual')
forecast.plot(label='Forecast', linestyle='--')
plt.legend()
plt.show()
