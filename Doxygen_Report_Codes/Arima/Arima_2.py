	## @file arima_full_example.py
	## @brief Full example of loading data, fitting ARIMA, and forecasting
	
	import warnings
	import pandas as pd
	from statsmodels.tsa.arima.model import ARIMA
	import matplotlib.pyplot as plt
	
	## Load dataset
	data = pd.read_csv('AirPassengers.csv', index_col='Month', parse_dates=True)
	ts = data['#Passengers']
	
	## Fit ARIMA model
	model = ARIMA(ts, order=(1,1,1))
	results = model.fit()
	
	## Forecast next 12 months
	forecast = results.forecast(steps=12)
	
	## Plot actual and forecast
	ts.plot(label='Actual')
	forecast.plot(label='Forecast', linestyle='--')
	plt.legend()
	plt.show()