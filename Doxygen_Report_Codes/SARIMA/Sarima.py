	## @file warnings_example.py
	## @brief Example demonstrating Python warning generation and filtering
	##
	## @details
	## This script shows how to generate warnings in Python,
	## how to filter them out so they don't appear, and
	## verifies program continues execution after warnings.
	
	import warnings
	
	## @brief Generate a simple warning message.
	##
	## This will display a warning to the user.
	warnings.warn("This is a warning!")
	
	## @brief Set filter to ignore all warnings.
	##
	## After this, warnings generated will not be shown.
	warnings.filterwarnings('ignore')
	
	## @brief Generate a warning that will be ignored due to filter.
	warnings.warn("This warning will be ignored.")
	
	print("Program continues after warning!")