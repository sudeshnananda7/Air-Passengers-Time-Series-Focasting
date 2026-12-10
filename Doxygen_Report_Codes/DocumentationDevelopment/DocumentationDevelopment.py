## @file logistic_model.py
#  @brief Trains and evaluates a logistic regression classifier using scikit-learn.
#  @details This script reads data from a CSV file, splits it into training and testing sets,
#  trains a Logistic Regression model, and prints the accuracy score.

from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pandas as pd

## @brief Load dataset from a CSV file.
data = pd.read_csv('data.csv')

## @brief Feature matrix (X) and target vector (y).
X = data.drop('label', axis=1)  #: Feature variables
y = data['label']               #: Target labels

## @brief Split the data into training and testing sets.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

## @brief Initialize and train the Logistic Regression model.
model = LogisticRegression()
model.fit(X_train, y_train)

## @brief Predict labels for the test set.
y_pred = model.predict(X_test)

## @brief Evaluate the model and print accuracy.
accuracy = accuracy_score(y_test, y_pred)
print('Accuracy:', accuracy)
