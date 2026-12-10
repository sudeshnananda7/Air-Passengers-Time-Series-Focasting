## @file seaborn_custom_scatter.py
#  @brief Generates a customized scatter plot using Seaborn and Matplotlib.

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

## @brief Create a small sample dataset with total bill, tip, sex, and smoker status.
data = pd.DataFrame({
    "total_bill": [10, 20, 30, 15, 25, 35],
    "tip": [1, 3, 5, 2, 4, 6],
    "sex": ["Male", "Female", "Male", "Female", "Male", "Female"],
    "smoker": ["Yes", "No", "No", "Yes", "Yes", "No"]
})

## @brief Set Seaborn theme for cleaner visualization.
sns.set_theme(style="whitegrid")

## @brief Create a scatter plot with color by sex and style by smoker status.
plt.figure(figsize=(6, 4))
sns.scatterplot(data=data, x="total_bill", y="tip", hue="sex", style="smoker")
plt.title("Tip vs Total Bill by Sex and Smoking Status")
plt.tight_layout()

## @brief Save the plot to a PNG file and close the figure.
plt.savefig("seaborn_custom_scatter.png")
plt.close()
