## @file simple_plot.py
#  @brief Creates a simple line plot using matplotlib.

import matplotlib.pyplot as plt

## @brief Define x and y data points.
x = [1, 2, 3, 4, 5]
y = [1, 4, 9, 16, 25]

## @brief Create a line plot of y vs x.
plt.plot(x, y)

## @brief Set the title and axis labels for the plot.
plt.title('Simple Line Plot')
plt.xlabel('X-axis')
plt.ylabel('Y-axis')

## @brief Display the plot window.
plt.show()
