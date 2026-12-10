## @file preprocess_passenger_data.py
#  @brief Preprocesses Russian air passenger data for time series modeling.
#  @details Loads the dataset, handles missing values, creates time-based features, 
#  and scales the data using MinMaxScaler.

import pandas as pd
from sklearn.preprocessing import MinMaxScaler

## @brief URL to the CSV dataset containing Russian air passenger data.
url = 'https://example.com/russian-air-passengers.csv'

## @brief Load the dataset into a pandas DataFrame.
df = pd.read_csv(url)

## @brief Convert the 'Month' column to datetime format and set it as index.
df['Month'] = pd.to_datetime(df['Month'])
df.set_index('Month', inplace=True)

## @brief Handle missing values by linear interpolation.
df['Passengers'].interpolate(method='linear', inplace=True)

## @brief Extract year and month as new features.
df['year'] = df.index.year              #: Extracted year from date index
df['month'] = df.index.month            #: Extracted month from date index

## @brief Create a lag feature with a 12-month shift to capture seasonality.
df['lag_12'] = df['Passengers'].shift(12)

## @brief Drop rows with NaN values generated due to lagging.
df.dropna(inplace=True)

## @brief Initialize MinMaxScaler and scale all features.
scaler = MinMaxScaler()
df[df.columns] = scaler.fit_transform(df)  #: Scaled dataframe values between 0 and 1
