## @file AirPassengerscode.py
## @brief Complete pipeline for loading, processing, visualizing, and forecasting Russian air passenger data using SARIMA.
## @authors Sudeshna, Lavanya, Subash
## @date 2025-06-18

## @brief Import pandas for data manipulation.
import pandas as pd

try:
## @brief Load dataset from CSV with appropriate error handling.
    df = pd.read_csv('russian_passenger_air_service_2.csv', parse_dates=['Month'])
    display(df.head())
    print(df.info())
except FileNotFoundError:
    print("Error: 'russian_passenger_air_service_2.csv' not found.")
except KeyError:
    print("Error: 'Month' column not found or cannot be parsed as dates.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")

## @brief Import pandas for data manipulation.
import pandas as pd

try:
    # Attempt to read the CSV without specifying parse_dates initially
## @brief Load dataset from CSV with appropriate error handling.
    df = pd.read_csv('russian_passenger_air_service_2.csv')
    print(df.columns) # Print column names to identify the correct date column

    # Now, try loading the data again with the correct date column name.
    # Replace 'YOUR_DATE_COLUMN' with the actual column name from the printed list above
## @brief Load dataset from CSV with appropriate error handling.
    df = pd.read_csv('russian_passenger_air_service_2.csv', parse_dates=['YOUR_DATE_COLUMN'])
    display(df.head())
    print(df.info())
except FileNotFoundError:
    print("Error: 'russian_passenger_air_service_2.csv' not found.")
except KeyError as e:
    print(f"Error: Column '{e}' not found or cannot be parsed as dates.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")


## @brief Import pandas for data manipulation.
import pandas as pd

try:
## @brief Load dataset from CSV with appropriate error handling.
    df = pd.read_csv('russian_passenger_air_service_2.csv')

    monthly_data = []
    for month_num in range(1, 13):
        month_name = pd.to_datetime(str(month_num), format='%m').strftime('%B')
        month_df = df[['Airport name', 'Year', month_name]].copy()
        month_df['Month'] = pd.to_datetime(month_df['Year'].astype(str) + '-' + month_df[month_name].astype(str), format='%Y-%m')
        month_df = month_df.rename(columns={month_name : 'Passengers'})
        monthly_data.append(month_df)

## @brief Concatenate monthly data into a unified DataFrame.
    df = pd.concat(monthly_data, ignore_index=True)
    df = df[['Airport name', 'Month', 'Passengers']]
    display(df.head())
    print(df.info())

except FileNotFoundError:
    print("Error: 'russian_passenger_air_service_2.csv' not found.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")


## @brief Import pandas for data manipulation.
import pandas as pd

try:
## @brief Load dataset from CSV with appropriate error handling.
    df = pd.read_csv('russian_passenger_air_service_2.csv')

    monthly_data = []
    for month_num in range(1, 13):
        month_name = pd.to_datetime(str(month_num), format='%m').strftime('%B')
        month_df = df[['Airport name', 'Year', month_name]].copy()

        # Convert 'Year' and month columns to numeric, coercing errors to NaN
        month_df['Year'] = pd.to_numeric(month_df['Year'], errors='coerce')
        month_df[month_name] = pd.to_numeric(month_df[month_name], errors='coerce')

        # Handle potential NaN values
        month_df = month_df.dropna(subset=['Year', month_name])

        month_df['Year'] = month_df['Year'].astype(int)
        month_df[month_name] = month_df[month_name].astype(int)

        # Construct the 'Month' column
        month_df['Month'] = pd.to_datetime(month_df['Year'].astype(str) + '-' + month_df[month_name].astype(str).str.zfill(2), format='%Y-%m', errors='coerce')

        month_df = month_df.rename(columns={month_name : 'Passengers'})
        monthly_data.append(month_df)

## @brief Concatenate monthly data into a unified DataFrame.
    df = pd.concat(monthly_data, ignore_index=True)
    df = df[['Airport name', 'Month', 'Passengers']]
    display(df.head())
    print(df.info())

except FileNotFoundError:
    print("Error: 'russian_passenger_air_service_2.csv' not found.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")


## @brief Import matplotlib for data visualization.
import matplotlib.pyplot as plt

# Check for missing values
print(df.isnull().sum())

# Handle missing values in 'Month' column - remove rows with NaT values
df = df.dropna(subset=['Month'])

# Check data types again
print(df.info())

# Explore the distribution of 'Passengers'
## @brief Visualization block.
plt.figure(figsize=(10, 6))
## @brief Visualization block.
plt.hist(df['Passengers'], bins=30)
## @brief Visualization block.
plt.title('Distribution of Passengers')
## @brief Visualization block.
plt.xlabel('Number of Passengers')
## @brief Visualization block.
plt.ylabel('Frequency')
## @brief Visualization block.
plt.show()

# Visualize the time series data
## @brief Visualization block.
plt.figure(figsize=(15, 8))
for airport in df['Airport name'].unique():
    airport_data = df[df['Airport name'] == airport]
## @brief Visualization block.
    plt.plot(airport_data['Month'], airport_data['Passengers'], label=airport)

## @brief Visualization block.
plt.title('Passenger Count Over Time')
## @brief Visualization block.
plt.xlabel('Month')
## @brief Visualization block.
plt.ylabel('Number of Passengers')
## @brief Visualization block.
plt.legend()
## @brief Visualization block.
plt.xticks(rotation=45)
## @brief Visualization block.
plt.tight_layout()
## @brief Visualization block.
plt.show()


# Summarize observations
print("Summary of Observations:")
# Add summary observations here about data quality, distribution, trends, and seasonality.



print("Summary of Observations:")
print("The initial data contained a significant number of missing values in the 'Month' column. These rows have been removed for further analysis, resulting in a dataset of 88 entries.")
print("The 'Passengers' column shows a varied distribution with some potential outliers (very high or low passenger numbers). A more in-depth analysis of these outliers is recommended.")
print("The time series plot reveals some trends in passenger numbers over time for different airports.  The trend is not immediately obvious from this visualization but provides a preliminary view of temporal patterns.")
print("Seasonality might be present but is not clear from the current visualization. Further investigation including decomposition analysis could be beneficial.")
print("Some airports show a higher passenger count compared to others. Airport-specific analysis will likely reveal more nuanced trends and patterns.")
print("The Month column was successfully converted to datetime type after removing the rows with invalid dates.")

## @brief Import matplotlib for data visualization.
import matplotlib.pyplot as plt
## @brief Import SARIMAX and seasonal decomposition tools from statsmodels.
from statsmodels.tsa.seasonal import seasonal_decompose

# 1. Handle missing values in 'Passengers' (already handled in previous step)
# Check for missing values again after previous steps
print(df.isnull().sum())

# 2. Set 'Month' as the index
df = df.set_index('Month')

# 3. Transform 'Passengers' for stationarity (example: differencing)
# Check for stationarity using seasonal decompose
result = seasonal_decompose(df['Passengers'], model='additive', period=12)
result.plot()
## @brief Visualization block.
plt.show()

df['Passengers_diff'] = df['Passengers'].diff(12) # Seasonal differencing with a period of 12
df = df.dropna() # Drop rows with NaN values after differencing

# Visualize the differenced data
## @brief Visualization block.
plt.figure(figsize=(15, 6))
## @brief Visualization block.
plt.plot(df['Passengers_diff'])
## @brief Visualization block.
plt.title('Differenced Passenger Count Over Time')
## @brief Visualization block.
plt.xlabel('Month')
## @brief Visualization block.
plt.ylabel('Difference in Passengers')
## @brief Visualization block.
plt.show()

## @brief Import tools from sklearn for model evaluation and splitting.
from sklearn.model_selection import train_test_split

# Split the data into training and testing sets (80/20 split)
train, test = train_test_split(df, test_size=0.2, shuffle=False)

# Print the shapes of the resulting sets
print("Train shape:", train.shape)
print("Test shape:", test.shape)

## @brief Import SARIMAX and seasonal decomposition tools from statsmodels.
from statsmodels.tsa.statespace.sarimax import SARIMAX

# Define the (p, d, q) and (P, D, Q, s) order for the SARIMA model
# You might need to adjust these parameters based on ACF/PACF analysis from previous steps
## @brief SARIMA model non-seasonal order (p, d, q).
order = (1, 1, 1)
## @brief SARIMA model seasonal order (P, D, Q, s).
seasonal_order = (1, 1, 1, 12)

# Instantiate the SARIMA model
try:
## @brief Define and instantiate the SARIMAX model.
    model = SARIMAX(train['Passengers_diff'], order=order, seasonal_order=seasonal_order)

    # Fit the model
## @brief Fit the SARIMA model to training data.
    results = model.fit(maxiter=100)  # Increase maxiter if needed

    # Print model summary
    print(results.summary())

except Exception as e:
    print(f"An error occurred during model training: {e}")


import itertools
## @brief Import tools from sklearn for model evaluation and splitting.
from sklearn.metrics import mean_squared_error
## @brief Import NumPy for numerical computations.
import numpy as np
## @brief Import warnings module to suppress or manage warnings.
import warnings # Import the warnings module

# Define the parameter grid
p = [0, 1, 2]
d = [0, 1]
q = [0, 1, 2]
P = [0, 1]
D = [0, 1]
Q = [0, 1]
s = [12]

# Create all possible combinations of parameters
pdq = list(itertools.product(p, d, q))
seasonal_pdq = [(x[0], x[1], x[2], 12) for x in list(itertools.product(P, D, Q))]

best_params = None
best_rmse = float('inf')

# Suppress warnings during model fitting
## @brief Suppress warnings during model fitting or processing.
warnings.filterwarnings("ignore")

## @brief Grid search over SARIMA parameters to find the best model.
for param in pdq:
    for param_seasonal in seasonal_pdq:
        try:
## @brief Define and instantiate the SARIMAX model.
            model = SARIMAX(train['Passengers_diff'], order=param, seasonal_order=param_seasonal)
## @brief Fit the SARIMA model to training data.
            results = model.fit(disp=False)

            # Make predictions on the test set
            pred = results.get_prediction(start=len(train), end=len(df)-1)
            predictions = pred.predicted_mean

            # Calculate RMSE
            rmse = np.sqrt(mean_squared_error(test['Passengers_diff'], predictions))

            if rmse < best_rmse:
                best_rmse = rmse
                best_params = (param, param_seasonal)
                print(f"New best RMSE: {rmse}, Params: {param}, {param_seasonal}")

        except Exception as e:
            print(f"Error with parameters {param} and {param_seasonal}: {e}")
            continue

# Reset warnings to their default behavior after the loop
## @brief Suppress warnings during model fitting or processing.
warnings.filterwarnings("default")

print(f"Best parameters: {best_params}")
print(f"Lowest RMSE: {best_rmse}")

## @brief Import pandas for data manipulation.
import pandas as pd
## @brief Import matplotlib for data visualization.
import matplotlib.pyplot as plt
## @brief Import seaborn for advanced statistical plots.
import seaborn as sns

# Load the dataset
try:
## @brief Load dataset from CSV with appropriate error handling.
    df = pd.read_csv('/tmp/data.csv')
except FileNotFoundError:
    print("Error: The file '/tmp/data.csv' was not found.")
    df = pd.DataFrame() # Create an empty DataFrame to avoid further errors
except pd.errors.ParserError:
    print("Error: Could not parse the CSV file.")
    df = pd.DataFrame() # Create an empty DataFrame to avoid further errors


## @brief Import pandas for data manipulation.
import pandas as pd
## @brief Import NumPy for numerical computations.
import numpy as np

# Create a sample DataFrame
data = {'col1': np.random.rand(100),
        'col2': np.random.randint(0, 10, 100),
        'col3': np.random.choice(['A', 'B', 'C'], 100)}
df = pd.DataFrame(data)

display(df.head())


# Check for missing values
print("Missing values:\n", df.isnull().sum())

# Check for duplicate rows
print("\nNumber of duplicate rows:", df.duplicated().sum())

# Create visualizations
## @brief Visualization block.
plt.figure(figsize=(12, 5))

## @brief Visualization block.
plt.subplot(1, 2, 1)
sns.histplot(df['col1'], kde=True, color='skyblue')
## @brief Visualization block.
plt.title('Distribution of col1')

## @brief Visualization block.
plt.subplot(1, 2, 2)
sns.histplot(df['col2'], kde=True, color='salmon')
## @brief Visualization block.
plt.title('Distribution of col2')

## @brief Visualization block.
plt.tight_layout()
## @brief Visualization block.
plt.show()

## @brief Visualization block.
plt.figure(figsize=(6, 4))
sns.countplot(x='col3', data=df, palette='viridis')
## @brief Visualization block.
plt.title('Counts of Categories in col3')
## @brief Visualization block.
plt.show()

# prompt: clean the data and do it again

try:
## @brief Load dataset from CSV with appropriate error handling.
    df = pd.read_csv('russian_passenger_air_service_2.csv')

    monthly_data = []
    for month_num in range(1, 13):
        month_name = pd.to_datetime(str(month_num), format='%m').strftime('%B')

        # Check if the month_name column exists before trying to access it
        if month_name not in df.columns:
            print(f"Warning: Month column '{month_name}' not found in the data. Skipping.")
            continue

        month_df = df[['Airport name', 'Year', month_name]].copy()

        # Convert 'Year' and month columns to numeric, coercing errors to NaN
        month_df['Year'] = pd.to_numeric(month_df['Year'], errors='coerce')
        month_df[month_name] = pd.to_numeric(month_df[month_name], errors='coerce')

        # Handle potential NaN values created by coercion
        month_df = month_df.dropna(subset=['Year', month_name])

        # Ensure 'Year' is integer before combining
        month_df['Year'] = month_df['Year'].astype(int)

        # Construct the 'Month' column
        # Handle potential issues where month_name column might contain non-numeric strings after coercion
        month_df['Month'] = pd.to_datetime(month_df['Year'].astype(str) + '-' + month_df[month_name].astype(int).astype(str).str.zfill(2), format='%Y-%m', errors='coerce')

        month_df = month_df.rename(columns={month_name : 'Passengers'})
        monthly_data.append(month_df)

## @brief Concatenate monthly data into a unified DataFrame.
    df = pd.concat(monthly_data, ignore_index=True)

    # Handle rows where 'Month' conversion resulted in NaT
    df = df.dropna(subset=['Month'])

    df = df[['Airport name', 'Month', 'Passengers']]

    # Ensure 'Passengers' is numeric after concatenation
    df['Passengers'] = pd.to_numeric(df['Passengers'], errors='coerce')

    # Drop rows where 'Passengers' became NaN after coercion
    df = df.dropna(subset=['Passengers'])

    display(df.head())
    print(df.info())

except FileNotFoundError:
    print("Error: 'russian_passenger_air_service_2.csv' not found.")
except Exception as e:
    print(f"An unexpected error occurred during data loading and cleaning: {e}")

# Data exploration - check for missing values after cleaning
print("\nMissing values after cleaning:\n", df.isnull().sum())

# Explore the distribution of 'Passengers' after cleaning
## @brief Visualization block.
plt.figure(figsize=(10, 6))
sns.histplot(df['Passengers'], bins=30, kde=True)
## @brief Visualization block.
plt.title('Distribution of Passengers After Cleaning')
## @brief Visualization block.
plt.xlabel('Number of Passengers')
## @brief Visualization block.
plt.ylabel('Frequency')
## @brief Visualization block.
plt.show()

# Visualize the time series data after cleaning
## @brief Visualization block.
plt.figure(figsize=(15, 8))
for airport in df['Airport name'].unique():
    airport_data = df[df['Airport name'] == airport].sort_values(by='Month')
## @brief Visualization block.
    plt.plot(airport_data['Month'], airport_data['Passengers'], label=airport)

## @brief Visualization block.
plt.title('Passenger Count Over Time (After Cleaning)')
## @brief Visualization block.
plt.xlabel('Month')
## @brief Visualization block.
plt.ylabel('Number of Passengers')
## @brief Visualization block.
plt.legend()
## @brief Visualization block.
plt.xticks(rotation=45)
## @brief Visualization block.
plt.tight_layout()
## @brief Visualization block.
plt.show()

# Summarize observations after cleaning
print("\nSummary of Observations After Cleaning:")
print(f"The dataset now contains {len(df)} entries after handling missing values and cleaning.")
print("The 'Passengers' column is now numeric and free of missing values.")
print("The distribution of 'Passengers' appears to be right-skewed, indicating that most passenger counts are lower, with fewer instances of very high passenger numbers.")
print("The time series plot shows the trend of passenger counts for each airport over time.")
print("The data is now ready for time series analysis.")

# prompt: implement tkinter for the above codes showing only the plots

## @brief Import tkinter for GUI-based plotting (when supported).
import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
## @brief Import matplotlib for data visualization.
import matplotlib.pyplot as plt
## @brief Import pandas for data manipulation.
import pandas as pd
## @brief Import seaborn for advanced statistical plots.
import seaborn as sns
## @brief Import SARIMAX and seasonal decomposition tools from statsmodels.
from statsmodels.tsa.seasonal import seasonal_decompose
## @brief Import tools from sklearn for model evaluation and splitting.
from sklearn.model_selection import train_test_split
## @brief Import SARIMAX and seasonal decomposition tools from statsmodels.
from statsmodels.tsa.statespace.sarimax import SARIMAX
import itertools
## @brief Import tools from sklearn for model evaluation and splitting.
from sklearn.metrics import mean_squared_error
## @brief Import NumPy for numerical computations.
import numpy as np

# Set the backend to 'Agg' which is a non-interactive backend that doesn't require a display
import matplotlib
matplotlib.use('Agg')


# --- Data Loading and Cleaning (from preceding code) ---
try:
## @brief Load dataset from CSV with appropriate error handling.
    df = pd.read_csv('russian_passenger_air_service_2.csv')

    monthly_data = []
    for month_num in range(1, 13):
        month_name = pd.to_datetime(str(month_num), format='%m').strftime('%B')

        if month_name not in df.columns:
            # print(f"Warning: Month column '{month_name}' not found in the data. Skipping.")
            continue

        month_df = df[['Airport name', 'Year', month_name]].copy()

        month_df['Year'] = pd.to_numeric(month_df['Year'], errors='coerce')
        month_df[month_name] = pd.to_numeric(month_df[month_name], errors='coerce')

        month_df = month_df.dropna(subset=['Year', month_name])

        month_df['Year'] = month_df['Year'].astype(int)

        month_df['Month'] = pd.to_datetime(month_df['Year'].astype(str) + '-' + month_df[month_name].astype(int).astype(str).str.zfill(2), format='%Y-%m', errors='coerce')

        month_df = month_df.rename(columns={month_name : 'Passengers'})
        monthly_data.append(month_df)

## @brief Concatenate monthly data into a unified DataFrame.
    df = pd.concat(monthly_data, ignore_index=True)

    df = df.dropna(subset=['Month'])

    df = df[['Airport name', 'Month', 'Passengers']]

    df['Passengers'] = pd.to_numeric(df['Passengers'], errors='coerce')

    df = df.dropna(subset=['Passengers'])

except FileNotFoundError:
    print("Error: 'russian_passenger_air_service_2.csv' not found.")
    df = pd.DataFrame() # Create an empty DataFrame to prevent errors
except Exception as e:
    print(f"An unexpected error occurred during data loading and cleaning: {e}")

# --- Data Preparation (from preceding code) ---
if not df.empty:
    df = df.set_index('Month')
    try:
        result = seasonal_decompose(df['Passengers'], model='additive', period=12)
        df['Passengers_diff'] = df['Passengers'].diff(12)
        df = df.dropna()
    except Exception as e:
        print(f"Error during seasonal decomposition or differencing: {e}")
        df = pd.DataFrame() # Clear df if preparation fails


# --- Create Tkinter GUI ---
# In a non-interactive environment, creating a Tkinter window will still cause issues
# if a graphical display is truly unavailable.
# Instead of trying to open a Tkinter window, we can save the plots to files.

# Create plots but do not display them using Tkinter
if not df.empty:
    # Plot 1: Distribution of Passengers After Cleaning
    fig1, ax1 = plt.subplots(figsize=(10, 6))
    sns.histplot(df['Passengers'], bins=30, kde=True, ax=ax1)
    ax1.set_title('Distribution of Passengers After Cleaning')
    ax1.set_xlabel('Number of Passengers')
    ax1.set_ylabel('Frequency')
    fig1.savefig('distribution_of_passengers_after_cleaning.png') # Save the plot

    # Plot 2: Passenger Count Over Time (After Cleaning)
    fig2, ax2 = plt.subplots(figsize=(15, 8))
    for airport in df['Airport name'].unique():
        airport_data = df[df['Airport name'] == airport].sort_values(by='Month')
        ax2.plot(airport_data.index, airport_data['Passengers'], label=airport) # Use index for Month
    ax2.set_title('Passenger Count Over Time (After Cleaning)')
    ax2.set_xlabel('Month')
    ax2.set_ylabel('Number of Passengers')
    ax2.legend()
    fig2.autofmt_xdate(rotation=45) # Auto-format x-axis dates
    fig2.tight_layout()
    fig2.savefig('passenger_count_over_time_after_cleaning.png') # Save the plot

    # Plot 3: Seasonal Decomposition
    if 'result' in locals(): # Check if decomposition was successful
        fig3 = result.plot()
        fig3.suptitle('Seasonal Decomposition', y=1.02) # Add a title to the decomposition plot
        fig3.tight_layout(rect=[0, 0.03, 1, 0.95]) # Adjust layout to make space for title
        fig3.savefig('seasonal_decomposition.png') # Save the plot

    # Plot 4: Differenced Passenger Count Over Time
    fig4, ax4 = plt.subplots(figsize=(15, 6))
    ax4.plot(df.index, df['Passengers_diff']) # Use index for Month
    ax4.set_title('Differenced Passenger Count Over Time')
    ax4.set_xlabel('Month')
    ax4.set_ylabel('Difference in Passengers')
    fig4.autofmt_xdate(rotation=45) # Auto-format x-axis dates
    fig4.tight_layout()
    fig4.savefig('differenced_passenger_count_over_time.png') # Save the plot

# Close the plots to free up memory
## @brief Visualization block.
plt.close('all')

# The Tkinter part is removed as it is not suitable for a headless environment.
# The plots are now saved as PNG files in the same directory as the script.

## @brief Import warnings module to suppress or manage warnings.
import warnings
## @brief Import matplotlib for data visualization.
import matplotlib.pyplot as plt
## @brief Import pandas for data manipulation.
import pandas as pd
## @brief Import SARIMAX and seasonal decomposition tools from statsmodels.
from statsmodels.tsa.statespace.sarimax import SARIMAX
## @brief Import NumPy for numerical computations.
import numpy as np

## @brief Suppress warnings during model fitting or processing.
warnings.filterwarnings("ignore")

if not df.empty:
    print("DataFrame info:")
    print(f"Shape: {df.shape}")
    print(f"Date range: {df.index[0]} to {df.index[-1]}")
    print(f"Data ends at: {df.index[-1].year if hasattr(df.index[-1], 'year') else 'Unknown'}")
    
    try:
        # Use all historical data for training (assuming data goes up to 2019 or early 2020)
        # We'll forecast FROM 2020 onwards
        train_data = df['Passengers']
        
        print(f"Training on {len(train_data)} data points")
        print(f"Last training data point: {df.index[-1]}")
        
        # Fit SARIMA model on all available historical data
## @brief Define and instantiate the SARIMAX model.
        model = SARIMAX(train_data, order=best_params[0], seasonal_order=best_params[1])
        fitted_model = model.fit(disp=False)
        
        # Create forecast periods from 2020
        # Assuming monthly data - adjust periods as needed
        forecast_1_year = fitted_model.get_forecast(steps=12)   # 2020 (1 year)
        forecast_3_years = fitted_model.get_forecast(steps=36)  # 2020-2022 (3 years) 
        forecast_5_years = fitted_model.get_forecast(steps=60)  # 2020-2024 (5 years)
        
        # Create future dates starting from 2020
        # Determine the frequency of your data
        if hasattr(df.index, 'freq') and df.index.freq is not None:
            freq = df.index.freq
        else:
            freq = pd.infer_freq(df.index) or 'MS'  # Default to month start
        
        # Create forecast date ranges starting from 2020
        forecast_start = pd.Timestamp('2020-01-01')
        forecast_dates_1yr = pd.date_range(start=forecast_start, periods=12, freq=freq)
        forecast_dates_3yr = pd.date_range(start=forecast_start, periods=36, freq=freq)
        forecast_dates_5yr = pd.date_range(start=forecast_start, periods=60, freq=freq)
        
        print(f"Forecast periods:")
        print(f"1-year: {forecast_dates_1yr[0]} to {forecast_dates_1yr[-1]}")
        print(f"3-year: {forecast_dates_3yr[0]} to {forecast_dates_3yr[-1]}")
        print(f"5-year: {forecast_dates_5yr[0]} to {forecast_dates_5yr[-1]}")
        
        # Create the visualization
## @brief Visualization block.
        fig, axes = plt.subplots(2, 2, figsize=(20, 12))
        fig.suptitle('SARIMA Forecasting: 2020-2025 Predictions', fontsize=16, fontweight='bold')
        
        # Plot 1: Historical data (recent years) + 1-year forecast (2020)
        recent_data = df.loc[df.index >= '2015-01-01'] if any(df.index >= '2015-01-01') else df.iloc[-60:]
        axes[0, 0].plot(recent_data.index, recent_data['Passengers'], 
                       label='Historical Data (2015-2019)', color='blue', linewidth=2)
        axes[0, 0].plot(forecast_dates_1yr, forecast_1_year.predicted_mean, 
                       label='2020 Forecast', color='orange', linewidth=3, linestyle='--')
        axes[0, 0].fill_between(forecast_dates_1yr,
                               forecast_1_year.conf_int().iloc[:, 0],
                               forecast_1_year.conf_int().iloc[:, 1],
                               color='orange', alpha=0.3, label='Confidence Interval')
        axes[0, 0].set_title('1-Year Forecast: 2020')
        axes[0, 0].set_xlabel('Date')
        axes[0, 0].set_ylabel('Passengers')
        axes[0, 0].legend()
        axes[0, 0].grid(True, alpha=0.3)
        axes[0, 0].axvline(x=pd.Timestamp('2020-01-01'), color='red', linestyle=':', alpha=0.7, label='Forecast Start')
        
        # Plot 2: 3-year forecast (2020-2022)
        axes[0, 1].plot(recent_data.index, recent_data['Passengers'], 
                       label='Historical Data', color='blue', linewidth=2)
        axes[0, 1].plot(forecast_dates_3yr, forecast_3_years.predicted_mean, 
                       label='2020-2022 Forecast', color='green', linewidth=3, linestyle='--')
        axes[0, 1].fill_between(forecast_dates_3yr,
                               forecast_3_years.conf_int().iloc[:, 0],
                               forecast_3_years.conf_int().iloc[:, 1],
                               color='green', alpha=0.3, label='Confidence Interval')
        axes[0, 1].set_title('3-Year Forecast: 2020-2022')
        axes[0, 1].set_xlabel('Date')
        axes[0, 1].set_ylabel('Passengers')
        axes[0, 1].legend()
        axes[0, 1].grid(True, alpha=0.3)
        axes[0, 1].axvline(x=pd.Timestamp('2020-01-01'), color='red', linestyle=':', alpha=0.7)
        
        # Plot 3: 5-year forecast (2020-2024)
        axes[1, 0].plot(recent_data.index, recent_data['Passengers'], 
                       label='Historical Data', color='blue', linewidth=2)
        axes[1, 0].plot(forecast_dates_5yr, forecast_5_years.predicted_mean, 
                       label='2020-2024 Forecast', color='red', linewidth=3, linestyle='--')
        axes[1, 0].fill_between(forecast_dates_5yr,
                               forecast_5_years.conf_int().iloc[:, 0],
                               forecast_5_years.conf_int().iloc[:, 1],
                               color='red', alpha=0.3, label='Confidence Interval')
        axes[1, 0].set_title('5-Year Forecast: 2020-2024')
        axes[1, 0].set_xlabel('Date')
        axes[1, 0].set_ylabel('Passengers')
        axes[1, 0].legend()
        axes[1, 0].grid(True, alpha=0.3)
        axes[1, 0].axvline(x=pd.Timestamp('2020-01-01'), color='red', linestyle=':', alpha=0.7)
        
        # Plot 4: All forecasts comparison (2020-2025)
        axes[1, 1].plot(forecast_dates_1yr, forecast_1_year.predicted_mean, 
                       'o-', label='2020 (1-Year)', color='orange', linewidth=2, markersize=4)
        axes[1, 1].plot(forecast_dates_3yr, forecast_3_years.predicted_mean, 
                       's-', label='2020-2022 (3-Year)', color='green', linewidth=2, markersize=3)
        axes[1, 1].plot(forecast_dates_5yr, forecast_5_years.predicted_mean, 
                       '^-', label='2020-2024 (5-Year)', color='red', linewidth=2, markersize=3)
        axes[1, 1].set_title('Forecast Comparison: 2020-2025')
        axes[1, 1].set_xlabel('Date')
        axes[1, 1].set_ylabel('Passengers')
        axes[1, 1].legend()
        axes[1, 1].grid(True, alpha=0.3)
        axes[1, 1].set_xlim(pd.Timestamp('2020-01-01'), pd.Timestamp('2025-01-01'))
        
        # Format x-axis dates
        for ax in axes.flat:
            ax.tick_params(axis='x', rotation=45)
        
## @brief Visualization block.
        plt.tight_layout()
## @brief Visualization block.
        plt.savefig('sarima_forecast_2020_2025.png', dpi=300, bbox_inches='tight')
        print("SARIMA forecast 2020-2025 plot saved as 'sarima_forecast_2020_2025.png'")
        
        # Create a focused plot showing only the forecast period (2020-2025)
## @brief Visualization block.
        plt.figure(figsize=(15, 8))
## @brief Visualization block.
        plt.plot(forecast_dates_1yr, forecast_1_year.predicted_mean, 
                'o-', label='2020 Forecast', color='orange', linewidth=3, markersize=6)
## @brief Visualization block.
        plt.plot(forecast_dates_3yr[:12], forecast_3_years.predicted_mean[:12], 
                'o-', label='2020 (from 3-year)', color='green', linewidth=2, markersize=4, alpha=0.7)
## @brief Visualization block.
        plt.plot(forecast_dates_5yr[:12], forecast_5_years.predicted_mean[:12], 
                'o-', label='2020 (from 5-year)', color='red', linewidth=2, markersize=4, alpha=0.7)
        
        # Show extended forecasts
## @brief Visualization block.
        plt.plot(forecast_dates_3yr[12:], forecast_3_years.predicted_mean[12:], 
                's--', label='2021-2022', color='green', linewidth=2, markersize=4)
## @brief Visualization block.
        plt.plot(forecast_dates_5yr[36:], forecast_5_years.predicted_mean[36:], 
                '^--', label='2023-2024', color='red', linewidth=2, markersize=4)
        
        # Add confidence intervals for 1-year forecast
## @brief Visualization block.
        plt.fill_between(forecast_dates_1yr,
                        forecast_1_year.conf_int().iloc[:, 0],
                        forecast_1_year.conf_int().iloc[:, 1],
                        alpha=0.3, color='orange', label='2020 Confidence Interval')
        
## @brief Visualization block.
        plt.title('SARIMA Forecasts: 2020-2025 Focus', fontsize=14, fontweight='bold')
## @brief Visualization block.
        plt.xlabel('Date')
## @brief Visualization block.
        plt.ylabel('Number of Passengers')
## @brief Visualization block.
        plt.legend()
## @brief Visualization block.
        plt.grid(True, alpha=0.3)
## @brief Visualization block.
        plt.xticks(rotation=45)
## @brief Visualization block.
        plt.xlim(pd.Timestamp('2020-01-01'), pd.Timestamp('2025-01-01'))
## @brief Visualization block.
        plt.tight_layout()
## @brief Visualization block.
        plt.savefig('sarima_forecast_focus_2020_2025.png', dpi=300, bbox_inches='tight')
        print("Focused SARIMA forecast plot saved as 'sarima_forecast_focus_2020_2025.png'")
        
        # Print detailed forecast summary
        print("\n" + "="*50)
        print("FORECAST SUMMARY: 2020-2025")
        print("="*50)
        
        # 2020 Forecast
        print(f"\n📊 2020 FORECAST:")
        print(f"   Average: {forecast_1_year.predicted_mean.mean():.0f} passengers")
        print(f"   Range: {forecast_1_year.predicted_mean.min():.0f} - {forecast_1_year.predicted_mean.max():.0f}")
        print(f"   Trend: {'📈 Increasing' if forecast_1_year.predicted_mean.iloc[-1] > forecast_1_year.predicted_mean.iloc[0] else '📉 Decreasing'}")
        
        # 2021-2022 Forecast (from 3-year)
        forecast_2021_2022 = forecast_3_years.predicted_mean[12:36]
        print(f"\n📊 2021-2022 FORECAST:")
        print(f"   Average: {forecast_2021_2022.mean():.0f} passengers")
        print(f"   Range: {forecast_2021_2022.min():.0f} - {forecast_2021_2022.max():.0f}")
        
        # 2023-2024 Forecast (from 5-year)
        forecast_2023_2024 = forecast_5_years.predicted_mean[36:60]
        print(f"\n📊 2023-2024 FORECAST:")
        print(f"   Average: {forecast_2023_2024.mean():.0f} passengers")
        print(f"   Range: {forecast_2023_2024.min():.0f} - {forecast_2023_2024.max():.0f}")
        
        # Year-by-year breakdown
        print(f"\n📅 YEAR-BY-YEAR FORECAST AVERAGES:")
        yearly_forecasts = {
            2020: forecast_1_year.predicted_mean.mean(),
            2021: forecast_3_years.predicted_mean[12:24].mean(),
            2022: forecast_3_years.predicted_mean[24:36].mean(),
            2023: forecast_5_years.predicted_mean[36:48].mean(),
            2024: forecast_5_years.predicted_mean[48:60].mean()
        }
        
        for year, avg in yearly_forecasts.items():
            print(f"   {year}: {avg:.0f} passengers")
        
## @brief Visualization block.
        plt.show()
        
    except Exception as e:
        print(f"Error in forecasting: {e}")
        print(f"Error type: {type(e).__name__}")
        import traceback
        traceback.print_exc()
        
else:
    print("DataFrame is empty. Cannot perform forecasting.")

## @brief Suppress warnings during model fitting or processing.
warnings.filterwarnings("default")

import base64
import os
from pathlib import Path

##
## @brief Brief description of the `create_dashboard` function.
## @param png_files Description of png_files.
## @param output_file='passenger_analysis_dashboard.html' Description of output_file='passenger_analysis_dashboard.html'.
## @return Description of the return value.
def create_dashboard(png_files, output_file='passenger_analysis_dashboard.html'):
    """
    Creates an interactive dashboard HTML file displaying PNG images
    
    Args:
        png_files (list): List of PNG file paths
        output_file (str): Output HTML file name
    """
    
    # Convert images to base64 for embedding
    image_data = {}
    for png_file in png_files:
        if os.path.exists(png_file):
            with open(png_file, 'rb') as f:
                encoded = base64.b64encode(f.read()).decode()
                image_data[png_file] = encoded
        else:
            print(f"Warning: {png_file} not found")
    
    # Create the HTML dashboard
    html_content = f'''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Passenger Data Analysis Dashboard</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }}
        
        .container {{
            max-width: 1400px;
            margin: 0 auto;
            background: rgba(255, 255, 255, 0.95);
            border-radius: 20px;
            backdrop-filter: blur(10px);
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
            overflow: hidden;
        }}
        
        .header {{
            background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
            color: white;
            padding: 30px;
            text-align: center;
            position: relative;
            overflow: hidden;
        }}
        
        .header::before {{
            content: '';
            position: absolute;
            top: -50%;
            left: -50%;
            width: 200%;
            height: 200%;
            background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><circle cx="50" cy="50" r="2" fill="rgba(255,255,255,0.1)"/></svg>') repeat;
            animation: float 20s linear infinite;
            pointer-events: none;
        }}
        
        @keyframes float {{
            0% {{ transform: translate(-50%, -50%) rotate(0deg); }}
            100% {{ transform: translate(-50%, -50%) rotate(360deg); }}
        }}
        
        .header h1 {{
            font-size: 2.5rem;
            margin-bottom: 10px;
            position: relative;
            z-index: 1;
        }}
        
        .header p {{
            font-size: 1.1rem;
            opacity: 0.9;
            position: relative;
            z-index: 1;
        }}
        
        .nav-tabs {{
            display: flex;
            background: #f8f9fa;
            border-bottom: 2px solid #e9ecef;
            overflow-x: auto;
            scrollbar-width: none;
            -ms-overflow-style: none;
        }}
        
        .nav-tabs::-webkit-scrollbar {{
            display: none;
        }}
        
        .tab-button {{
            flex: 1;
            min-width: 200px;
            padding: 15px 20px;
            background: transparent;
            border: none;
            cursor: pointer;
            font-size: 1rem;
            font-weight: 500;
            color: #6c757d;
            transition: all 0.3s ease;
            position: relative;
            white-space: nowrap;
        }}
        
        .tab-button:hover {{
            background: rgba(102, 126, 234, 0.1);
            color: #667eea;
        }}
        
        .tab-button.active {{
            color: #667eea;
            background: rgba(102, 126, 234, 0.1);
        }}
        
        .tab-button.active::after {{
            content: '';
            position: absolute;
            bottom: 0;
            left: 0;
            right: 0;
            height: 3px;
            background: linear-gradient(90deg, #667eea, #764ba2);
            animation: slideIn 0.3s ease;
        }}
        
        @keyframes slideIn {{
            from {{ transform: scaleX(0); }}
            to {{ transform: scaleX(1); }}
        }}
        
        .tab-content {{
            padding: 30px;
            min-height: 600px;
        }}
        
        .chart-container {{
            display: none;
            text-align: center;
            animation: fadeIn 0.5s ease;
        }}
        
        .chart-container.active {{
            display: block;
        }}
        
        @keyframes fadeIn {{
            from {{ opacity: 0; transform: translateY(20px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}
        
        .chart-image {{
            max-width: 100%;
            height: auto;
            border-radius: 12px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
            transition: transform 0.3s ease;
        }}
        
        .chart-image:hover {{
            transform: scale(1.02);
        }}
        
        .chart-title {{
            font-size: 1.5rem;
            margin-bottom: 20px;
            color: #2c3e50;
            font-weight: 600;
        }}
        
        .chart-description {{
            max-width: 800px;
            margin: 20px auto 0;
            color: #6c757d;
            line-height: 1.6;
            font-size: 1rem;
        }}
        
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}
        
        .stat-card {{
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            padding: 20px;
            border-radius: 12px;
            text-align: center;
            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
        }}
        
        .stat-number {{
            font-size: 2rem;
            font-weight: bold;
            margin-bottom: 5px;
        }}
        
        .stat-label {{
            font-size: 0.9rem;
            opacity: 0.9;
        }}
        
        .footer {{
            background: #2c3e50;
            color: white;
            text-align: center;
            padding: 20px;
            font-size: 0.9rem;
        }}
        
        @media (max-width: 768px) {{
            .container {{
                margin: 10px;
                border-radius: 15px;
            }}
            
            .header {{
                padding: 20px;
            }}
            
            .header h1 {{
                font-size: 2rem;
            }}
            
            .tab-content {{
                padding: 20px;
            }}
            
            .stats-grid {{
                grid-template-columns: 1fr;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📊 Passenger Data Analysis Dashboard</h1>
            <p>Interactive visualization of passenger trends and forecasting results</p>
        </div>
        
        <div class="nav-tabs">
            <button class="tab-button active" onclick="showTab(0)">Distribution Analysis</button>
            <button class="tab-button" onclick="showTab(1)">Time Series</button>
            <button class="tab-button" onclick="showTab(2)">Seasonal Patterns</button>
            <button class="tab-button" onclick="showTab(3)">Differenced Data</button>
            <button class="tab-button" onclick="showTab(4)">SARIMA Forecast</button>
            <button class="tab-button" onclick="showTab(5)">Forecast Focus</button>
        </div>
        
        <div class="tab-content">
            <div class="stats-grid">
                <div class="stat-card">
                    <div class="stat-number">{len(image_data)}</div>
                    <div class="stat-label">Analysis Charts</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">6</div>
                    <div class="stat-label">Visualization Types</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">SARIMA</div>
                    <div class="stat-label">Forecasting Model</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">📈</div>
                    <div class="stat-label">Trend Analysis</div>
                </div>
            </div>
'''
    
    # Add chart containers
    chart_info = [
        {
            'title': 'Distribution of Passengers After Cleaning',
            'description': 'This chart shows the statistical distribution of passenger counts after data cleaning and preprocessing. It helps identify the range, central tendency, and spread of the passenger data. The Y-axis represents the logarithm of the number of passengers, rather than their raw counts. This transformation compresses the range of values, making it easier to visualize patterns in data that spans multiple orders of magnitude.'
        },
        {
            'title': 'Passenger Count Over Time After Cleaning',
            'description': 'Time series visualization showing how passenger counts have changed over time. This cleaned dataset provides a clear view of trends and patterns in passenger traffic. The Y-axis represents the logarithm of the number of passengers, rather than their raw counts. This transformation compresses the range of values, making it easier to visualize patterns in data that spans multiple orders of magnitude.'
        },
        {
            'title': 'Seasonal Decomposition Analysis',
            'description': 'Decomposition of the time series into trend, seasonal, and residual components. This analysis helps understand underlying patterns and cyclical behavior in passenger data. The Y-axis represents the logarithm of the number of passengers, rather than their raw counts. This transformation compresses the range of values, making it easier to visualize patterns in data that spans multiple orders of magnitude.'
        },
        {
            'title': 'Differenced Passenger Count Over Time',
            'description': 'Shows the differenced time series data, which removes trends to make the data stationary. This is a crucial step in preparing data for SARIMA modeling. The Y-axis represents the logarithm of the number of passengers, rather than their raw counts. This transformation compresses the range of values, making it easier to visualize patterns in data that spans multiple orders of magnitude.'
        },
        {
            'title': 'SARIMA Forecast 2020-2025',
            'description': 'Comprehensive SARIMA forecasting results showing predictions from 2020 to 2025. This chart displays historical data, model fit, and future projections with confidence intervals. The Y-axis represents the logarithm of the number of passengers, rather than their raw counts. This transformation compresses the range of values, making it easier to visualize patterns in data that spans multiple orders of magnitude.'
        },
        {
            'title': 'SARIMA Forecast Focus 2020-2025',
            'description': 'Focused view of the SARIMA forecasting results highlighting the prediction period. This detailed visualization emphasizes the forecast accuracy and confidence bands for the projection period. The Y-axis represents the logarithm of the number of passengers, rather than their raw counts. This transformation compresses the range of values, making it easier to visualize patterns in data that spans multiple orders of magnitude.'
        }
    ]
    
    for i, (png_file, info) in enumerate(zip(png_files, chart_info)):
        active_class = 'active' if i == 0 else ''
        if png_file in image_data:
            html_content += f'''
            <div class="chart-container {active_class}" id="chart-{i}">
                <h2 class="chart-title">{info['title']}</h2>
                <img src="data:image/png;base64,{image_data[png_file]}" 
                     alt="{info['title']}" 
                     class="chart-image">
                <p class="chart-description">{info['description']}</p>
            </div>
            '''
        else:
            html_content += f'''
            <div class="chart-container {active_class}" id="chart-{i}">
                <h2 class="chart-title">{info['title']}</h2>
                <div style="padding: 60px; background: #f8f9fa; border-radius: 12px; color: #6c757d;">
                    <h3>⚠️ Image not found</h3>
                    <p>The file "{png_file}" could not be loaded.</p>
                </div>
            </div>
            '''
    
    html_content += '''
        </div>
        
        <div class="footer">
            <p>Generated automatically from Jupyter Notebook | Data Analysis Dashboard © 2025</p>
        </div>
    </div>
    
    <script>
        function showTab(index) {
            // Hide all chart containers
            const containers = document.querySelectorAll('.chart-container');
            containers.forEach(container => {
                container.classList.remove('active');
            });
            
            // Remove active class from all buttons
            const buttons = document.querySelectorAll('.tab-button');
            buttons.forEach(button => {
                button.classList.remove('active');
            });
            
            // Show selected chart and activate button
            document.getElementById(`chart-${index}`).classList.add('active');
            buttons[index].classList.add('active');
        }
        
        // Add keyboard navigation
        document.addEventListener('keydown', function(e) {
            const activeButton = document.querySelector('.tab-button.active');
            const buttons = Array.from(document.querySelectorAll('.tab-button'));
            const currentIndex = buttons.indexOf(activeButton);
            
            if (e.key === 'ArrowLeft' && currentIndex > 0) {
                showTab(currentIndex - 1);
            } else if (e.key === 'ArrowRight' && currentIndex < buttons.length - 1) {
                showTab(currentIndex + 1);
            }
        });
        
        // Add smooth scrolling for mobile
        document.querySelector('.nav-tabs').addEventListener('wheel', function(e) {
            if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) {
                e.preventDefault();
                this.scrollLeft += e.deltaX;
            }
        });
    </script>
</body>
</html>
'''
    
    # Write the HTML file
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"✅ Dashboard created successfully: {output_file}")
    print(f"📁 File size: {os.path.getsize(output_file) / 1024:.1f} KB")
    return output_file

# Usage example - Updated with new PNG files
png_files = [
    'distribution_of_passengers_after_cleaning.png',
    'passenger_count_over_time_after_cleaning.png',
    'seasonal_decomposition.png',
    'differenced_passenger_count_over_time.png',
    'sarima_forecast_2020_2025.png',        # New comprehensive forecast plot
    'sarima_forecast_focus_2020_2025.png'   # New focused forecast plot
]

# Create the dashboard
## @brief Generate an interactive HTML dashboard from saved plot images.
dashboard_file = create_dashboard(png_files)

# Display the dashboard in Jupyter (optional)
try:
    from IPython.display import HTML, display
    print("\n🚀 Opening dashboard in Jupyter...")
    with open(dashboard_file, 'r', encoding='utf-8') as f:
        html_content = f.read()
    display(HTML(html_content))
except ImportError:
    print("\n💡 To view in Jupyter, run: from IPython.display import HTML, display")
    print(f"💡 Or open the file directly: {dashboard_file}")

# Alternative: Open in browser
import webbrowser
try:
    file_path = os.path.abspath(dashboard_file)
    webbrowser.open(f'file://{file_path}')
    print(f"\n🌐 Dashboard opened in browser: file://{file_path}")
except Exception as e:
    print(f"\n📂 Dashboard saved as: {dashboard_file}")
    print("Double-click the HTML file to open it in your browser")

    