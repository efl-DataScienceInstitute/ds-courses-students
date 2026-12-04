"""Solutions for Exercise 2: Random Forest Classification.

Run the cells (# %%) one after another.
"""

# %%
# Import packages
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, precision_score, recall_score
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
y = data['default']
X = data[['LIMIT_BAL', 'AGE', 'PAY_0']]


# %%
# Get random train and test data from data set
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42)


# %%
# Task 1: configure, fit and evaluate a forest with 50 trees
clf = RandomForestClassifier(n_estimators=50, max_depth=2,
                             max_features='sqrt', random_state=42)
clf.fit(X_train, y_train)
y_pred = clf.predict(X_test)

evaluate(y_test, y_pred)
print(confusion_matrix(y_test, y_pred))


# %%
# Task 2: use all features except the ID and the target
X = data.drop(columns=['ID', 'default'])
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42)

clf = RandomForestClassifier(n_estimators=50, max_depth=2,
                             max_features='sqrt', random_state=42)
clf.fit(X_train, y_train)
evaluate(y_test, clf.predict(X_test))


# %%
# Task 3: try different values for max_depth and n_estimators
for max_depth in [2, 5, 10, None]:
    for n_estimators in [10, 50, 200]:
        clf = RandomForestClassifier(n_estimators=n_estimators,
                                     max_depth=max_depth,
                                     max_features='sqrt',
                                     random_state=42, n_jobs=-1)
        clf.fit(X_train, y_train)
        print('depth ' + str(max_depth))
        print(str(n_estimators) + ' trees')
        evaluate(y_test, clf.predict(X_test))


# %%
# Task 4 (bonus): weight the rare class "default" higher
clf = RandomForestClassifier(n_estimators=50, max_depth=10,
                             max_features='sqrt', class_weight='balanced',
                             random_state=42, n_jobs=-1)
clf.fit(X_train, y_train)
y_pred = clf.predict(X_test)

evaluate(y_test, y_pred)
print(confusion_matrix(y_test, y_pred))
print(classification_report(y_test, y_pred))

# %%
