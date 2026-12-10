	import pandas as pd
	
	# Create a DataFrame from a dictionary
	data = {
		'Name': ['Alice', 'Bob', 'Charlie'],
		'Age': [25, 30, 35],
		'Occupation': ['Engineer', 'Doctor', 'Artist']
	}
	
	df = pd.DataFrame(data)
	
	# Display the DataFrame
	print(df)
	
	# Calculate the average age
	average_age = df['Age'].mean()
	print(f'Average Age: {average_age}')