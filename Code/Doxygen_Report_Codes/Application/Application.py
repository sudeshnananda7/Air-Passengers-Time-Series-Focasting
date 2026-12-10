## @brief Import necessary libraries for statistical analysis and visualization
from scipy.stats import zscore
import seaborn as sns

## @brief Select monthly passenger columns from the DataFrame for outlier detection
monthly_columns = df.columns[2:14]

## @brief Calculate absolute Z-scores for each value in monthly columns to detect outliers
z_scores = np.abs(zscore(df[monthly_columns]))

## @brief Identify rows with any Z-score greater than 3 as potential outliers
outliers = (z_scores > 3).any(axis=1)
print(f"\nPotential outliers (Z-score > 3): {outliers.sum()}")

## @brief Plot distributions and boxplots for each monthly column
for col in monthly_columns:
    plt.figure(figsize=(10, 4))

    ## @brief Plot histogram with KDE for current month's data
    plt.subplot(1, 2, 1)
    sns.histplot(df[col], kde=True)
    plt.title(f'{col} Distribution')

    ## @brief Plot boxplot to visualize outliers for current month's data
    plt.subplot(1, 2, 2)
    sns.boxplot(x=df[col])
    plt.title(f'{col} Boxplot')

    plt.tight_layout()
    plt.show()

## @brief Display the cleaned DataFrame after outlier inspection
print("\nCleaned DataFrame:\n")
print(df.head())
