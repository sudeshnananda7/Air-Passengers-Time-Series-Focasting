## @file numpy_vs_list_speed.py
#  @brief Compares the execution time of multiplying elements using Python lists vs NumPy arrays.

import time
import numpy as np

## @brief Create a list of 1,000,000 integers.
python_list = list(range(1000000))

## @brief Measure and print the time taken to multiply each element in the list by 2 using list comprehension.
start_time = time.time()
result = [x * 2 for x in python_list]
print(f"Python list time: {time.time() - start_time:.5f} seconds")

## @brief Create a NumPy array with 1,000,000 integers.
numpy_array = np.arange(1000000)

## @brief Measure and print the time taken to multiply each element in the array by 2 using vectorized NumPy operations.
start_time = time.time()
result = numpy_array * 2
print(f"NumPy array time: {time.time() - start_time:.5f} seconds")
