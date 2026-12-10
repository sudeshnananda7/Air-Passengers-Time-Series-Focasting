# Install necessary packages if not already installed
	pip install pandas matplotlib statsmodels scikit-learn
	
	import pandas as pd
	import numpy as np
	import matplotlib.pyplot as plt
	from statsmodels.tsa.statespace.sarimax import SARIMAX
	from sklearn.metrics import r2_score
	
	# Load AirPassengers dataset
	url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/airline-passengers.csv"
	df = pd.read_csv(url)
	df['Month'] = pd.to_datetime(df['Month'])
	df.set_index('Month', inplace=True)
	data = df['Passengers']
	
	# Train-test split
	train = data[:'1959-12']
	test = data['1960-01':]
	
	# Define SARIMA hyperparameters
	p, d, q = 1, 1, 1
	P, D, Q, s = 1, 1, 1, 12
	
	# Fit SARIMA model
	model = SARIMAX(train,
	order=(p, d, q),
	seasonal_order=(P, D, Q, s),
	enforce_stationarity=False,
	enforce_invertibility=False)
	
	results = model.fit(disp=False)
	
	# Forecast the next 12 months
	forecast = results.forecast(steps=12)
	
	# Evaluate R^2 score
	r2 = r2_score(test, forecast)
	print(f"R^2 score on test data: {r2:.4f}")
	
	# Plot results
	plt.figure(figsize=(10, 5))
	plt.plot(train, label='Training Data')
	plt.plot(test, label='Actual Test Data', color='green')
	plt.plot(forecast, label='Forecasted Data', color='red', linestyle='--')
	plt.title('SARIMA Forecast on AirPassengers Data')
	plt.xlabel('Date')
	plt.ylabel('Number of Passengers')
	plt.legend()
	plt.tight_layout()
	plt.show()