"""Solutions for Exercise 1: Decision Tree Classification.

Run the cells (# %%) one after another.
"""

# %%
# Import packages
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree


# %%
""" Some info on the dataset
X1: Amount of the given credit (NT dollar)
X2: Gender (1 = male; 2 = female).
X3: Education (1 = graduate school; 2 = university; 3 = high school; 4 = others).
X4: Marital status (1 = married; 2 = single; 3 = others).
X5: Age (year).
X6 - X11: History of past payment. Past monthly payment records (from April to September, 2005) as follows: X6 = the repayment status in September, 2005; X7 = the repayment status in August, 2005; . . .;X11 = the repayment status in April, 2005. 
The measurement scale for the repayment status is: -1 = pay duly; 1 = payment delay for one month; 2 = payment delay for two months; . . .; 8 = payment delay for eight months; 9 = payment delay for nine months and above.
X12-X17: Amount of bill statement (NT dollar). X12 = amount of bill statement in September, 2005; X13 = amount of bill statement in August, 2005; . . .; X17 = amount of bill statement in April, 2005. 
X18-X23: Amount of previous payment (NT dollar). X18 = amount paid in September, 2005; X19 = amount paid in August, 2005; . . .;X23 = amount paid in April, 2005.
"""
# Load data set
data = pd.read_csv('credit_default.csv')

print(data.shape)
print(data['default'].value_counts(normalize=True))
print(data.columns)

# %%
# Select X (=['LIMIT_BAL', 'AGE']) and y (='default') from data set
y = data['default']
X = data[['LIMIT_BAL', 'AGE']]


# %%
# Get random train and test data from data set
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42)


# %%
# Configure model
clf = DecisionTreeClassifier(max_depth=2, random_state=42)


# %%
# Fit classification model
clf.fit(X_train, y_train)


# %%
# Predict
y_pred = clf.predict(X_test)


# %%
# Evaluation
acc = accuracy_score(y_test, y_pred)
print('DT: accuracy =', round(acc, 3))


# %%
# Plot tree
plt.figure(figsize=(10, 5))
plot_tree(clf, filled=False, feature_names=list(X.columns), fontsize=7,
          class_names=["no default", "default"])
plt.show()


# %%
# Export tree to text
tree_text = export_text(clf, feature_names=list(X_train.columns))
print(tree_text)


# %%
# Exercise 1b: a closer look at the accuracy
# Baseline: a "model" that always predicts the most frequent class
baseline = (y_test == 0).mean()
print('Baseline (always "no default"): accuracy =', round(baseline, 3))

# Confusion matrix: rows = true class, columns = predicted class
print(confusion_matrix(y_test, y_pred))

# zero_division=0 avoids a warning when the model never predicts a default
print('precision =', precision_score(y_test, y_pred, zero_division=0))
print('recall =', recall_score(y_test, y_pred))


# %%
# Exercise 1b: add the repayment status of the last month (PAY_0)
X = data[['LIMIT_BAL', 'AGE', 'PAY_0']]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42)

clf = DecisionTreeClassifier(max_depth=2, random_state=42)
clf.fit(X_train, y_train)
y_pred = clf.predict(X_test)

print('accuracy =', round(accuracy_score(y_test, y_pred), 3))
print('precision =', round(precision_score(y_test, y_pred), 3))
print('recall =', round(recall_score(y_test, y_pred), 3))
print(confusion_matrix(y_test, y_pred))
print(export_text(clf, feature_names=list(X.columns)))

# %%
