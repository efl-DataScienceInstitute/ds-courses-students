# Machine Learning 
# Pre-Condition:
# If Spyder is used and the kernel is not runing ->
# Use the local python and pip3 option. 
# Install dependecy: /usr/local/bin/python3.13 -m pip install "spyder-kernels==3.1.*"
# Set the new Kernal path: /usr/local/bin/python3.13
# @author: Dr. Benjamin M. Henrich
# @since: 2026-12-03
# @version: 2026-12-03

#%% Load the dataset (after downloading from UCI)
# Get the Data
# Dependency: /usr/local/bin/python3.13 -m pip install xlrd openpyxl
import pandas as pd
import os
print(os.getcwd())

# df = pd.read_excel("default of credit card clients.xls", header=1)
df = pd.read_csv('credit_default.csv')

# Quick overview
print(df.shape)          # (30000, 25)
print(df.columns.tolist())
df.head()


#%% 
#Clean the Datan

# Check missing values
df.isnull().sum()

# Check duplicates
df.duplicated().sum()
df = df.drop_duplicates()

# Rename target for convenience
df = df.rename(columns={"default payment next month": "default"})

#%% 
# Feature Engineering Ideas
df["bill_to_limit"] = df["BILL_AMT1"] / (df["LIMIT_BAL"] + 1)
df["pay_to_bill"]  = df["PAY_AMT1"] / (df["BILL_AMT1"] + 1)


# %% 
# Get a Model
from sklearn.linear_model import Perceptron
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
model = make_pipeline(
    StandardScaler(),
    Perceptron(max_iter=1000, random_state=42, verbose=1)
)

# %%
# Train and Test Data
# X = features
# Y = target
# default = 0 => The client paid as required (no default).
# default = 1 => The client did not pay the amount they owed (they defaulted).

from sklearn.model_selection import train_test_split


features = ["LIMIT_BAL", "AGE", "PAY_0", "PAY_2", "BILL_AMT1", "PAY_AMT1"]
X = df[features]
y = df["default"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

model.fit(X_train, y_train)


# %%
# Model Performance
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))
