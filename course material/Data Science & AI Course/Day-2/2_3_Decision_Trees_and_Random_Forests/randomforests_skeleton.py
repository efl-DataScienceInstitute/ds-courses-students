"""Code skeleton for Exercise 2: Random Forest Classification.

Replace every ___ with your own code, then run the cell (# %%).
"""

# %%
# Import packages
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (accuracy_score, classification_report,
                             confusion_matrix, precision_score,
                             recall_score)
from sklearn.model_selection import train_test_split


# %%
# Function: print the metrics we use in this session
def evaluate(y_true, y_pred):
    """Print accuracy, precision and recall of one model."""

    acc = accuracy_score(y_true, y_pred)
    prec = precision_score(y_true, y_pred, zero_division=0)
    rec = recall_score(y_true, y_pred)

    print("Accuracy: " + str(round(acc, 3)))
    print("Precision: " + str(round(prec, 3)))
    print("Recall: " + str(round(rec, 3)))

# %%
# Load data set
data = pd.read_csv('credit_default.csv')


# %%
# Task 1: select X and y from data set (features from Exercise 1b)
y = ___
X = ___


# %%
# Get random train and test data from data set
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42)


# %%
# Task 1: configure, fit and evaluate a forest with 50 trees
clf = ___
___
y_pred = ___

evaluate(y_test, y_pred)
print(confusion_matrix(y_test, y_pred))


# %%
# Task 2: use all features except the ID and the target
X = ___
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42)

___


# %%
# Task 3: try different values for max_depth and n_estimators
___


# %%
# Task 4 (bonus): weight the rare class "default" higher
# Hint: RandomForestClassifier(..., class_weight='balanced')
___
