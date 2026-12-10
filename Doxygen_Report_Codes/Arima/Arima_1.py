## @file arima_forecast.py
	## @brief Fit ARIMA model and forecast future values
	
	model = ARIMA(ts, order=(2, 1, 2))   ## Define ARIMA model with parameters p=2, d=1, q=2
	fit_model = model.fit()               ## Fit the model to the data
	forecast = fit_model.forecast(steps=12)  ## Forecast next 12 time points
	
	import matplotlib.pyplot as plt
	
	plt.figure(figsize=(10, 4))
	plt.plot(ts, label='Original')        ## Plot original time series
	plt.plot(forecast, label='Forecast', linestyle='--')  ## Plot forecasted values
	plt.title('ARIMA Forecast')
	plt.xlabel('Month')
	plt.ylabel('Passengers')
	plt.legend()
	plt.tight_layout()
	plt.show()