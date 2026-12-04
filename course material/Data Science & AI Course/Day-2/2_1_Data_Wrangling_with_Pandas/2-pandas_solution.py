# -*- coding: utf-8 -*-
"""
@author: Name
@since: 2026-12-03
@update: 2026-12-03
@version: v.0.0.3
"""

#%% Day 2: Working with data
# Today we analyse a real dataset: 30,000 credit card clients of a bank in Taiwan.
# File: credit_default.csv
# Original source: UCI Machine Learning Repository, "Default of Credit Card Clients"
# https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients
#
# For this we use libraries. A library is a collection of ready-made code
# that others have written and tested. We only have to import it.

# pandas: the most popular library for tables. "as pd" gives it a short nickname.
import pandas as pd

# numpy: the library for numbers that pandas is built on. We need it for np.nan.
import numpy as np

#%% Why libraries? Remember f_mean from Day 1 (lecture 1.4)
def f_mean(lst):
    total = 0
    for x in lst:
        total += x
    return total / len(lst)

ages = [24, 26, 34, 37, 57]
print(f_mean(ages))

# With pandas, the same calculation is one ready-made method:
data = pd.DataFrame([24, 26, 34, 37, 57])
print(data.mean())

#%% 1. Reading the dataset
# Save credit_default.csv in the same folder as this script.
# In Spyder, the working directory (top right) must point to that folder.

# read_csv() reads a CSV file (values separated by commas) into a table
# read_excel() can be used when working with excel files 
df = pd.read_csv('credit_default.csv')

# df stands for DataFrame. This is what pandas calls a table
print(df)

# Notice: pandas only prints the beginning and the end of a long table.
# Open df in the Variable Explorer to see the whole table.

#%% 2. Shape, columns and rows
# When working with an unknown dataset, it is important to understand which
# information is included and what we can possibly do with the data.

# How big is our table? shape gives (rows, columns)
print(df.shape)

# shape is a tuple (Day 1, lecture 1.2!)
print('Rows:', df.shape[0])
print('Columns:', df.shape[1])

# The names of all columns
print(df.columns)

# The row labels (the index). By default they count from 0. 
# The index is set automatically when importing the csv file.
print(df.index)

#%% 3. Info and data types
# info() gives an overview: column names, number of values and data types
df.info()

# Only the data types
print(df.dtypes)

# What do you notice?
# - There seem to be no missing values: every column has 30000 non-null values
# - Every column is int64 - but SEX, EDUCATION and MARRIAGE are codes, not numbers
#   you can calculate with. And default is really a yes/no question.

#%% Changing data types --> remember we did type casting
# default is 1 (yes) or 0 (no) --> that is a bool

df['default'].astype(bool)
# we got an output on the console, surely it worked, right?
# check the variable explorer
df['default'] = df['default'].astype(bool)


# Check the result
print(df.dtypes)


#%% 4. Missing values
# isna() checks every cell: True = missing. sum() counts the Trues.
print(df.isna().sum())

# Zero everywhere - no missing values? Let's look closer at EDUCATION.
# value_counts() counts how often every value occurs
# we use sort_index() so it automatically orders the output
print(df['EDUCATION'].value_counts().sort_index())

# The documentation only knows 1 = graduate school, 2 = university,
# 3 = high school, 4 = others. The codes 0, 5 and 6 are not explained.
# The same for MARRIAGE: only 1 = married, 2 = single, 3 = others.
print(df['MARRIAGE'].value_counts().sort_index())

#%% Hidden missing values
# We replace the unknown codes with NaN (Not a Number) - the marker for "missing"
df['EDUCATION'] = df['EDUCATION'].replace([0, 5, 6], np.nan)
df['MARRIAGE'] = df['MARRIAGE'].replace(0, np.nan)

# Now pandas sees them
print(df.isna().sum())

#%% Option 1: Drop rows with missing values
# dropna() removes every row that has at least one missing value
df_complete = df.dropna()
print(df_complete.shape)

#%% Option 2: Fill missing values
# fillna() replaces missing values with a value we choose.
# Both columns have a code for "others" - we use it for the unknown values.
df['EDUCATION'] = df['EDUCATION'].fillna(4)
df['MARRIAGE'] = df['MARRIAGE'].fillna(3)


# Check if we treated all missing values
print(df.isna().sum())

#%% 5. Head and tail
# Let's start looking at the actual data in our table.
# we can use the variable explorer to do so, however, loading large datasets 
# this way can take some time.
# Instead we can do this: 
    
# head() shows the first 5 rows, tail() the last 5 rows
print(df.head())
print(df.tail())

# You can also choose how many rows you want to see
print(df.head(10))
print(df.tail(3))

#%% 6. Selecting data with loc and iloc
# loc selects by label (the name of the row and column)
print(df.loc[0, 'AGE'])

# Several rows and columns: with loc the end index (4) is included!
print(df.loc[0:4, ['LIMIT_BAL', 'AGE', 'default']])

# A whole column
print(df['AGE'])

#%% iloc selects by position (the number of the row and column)
# First row --> similar to what we do with lists
print(df.iloc[0])

# Rows 0 to 4 and columns 1 to 5: with iloc the end index (6) is NOT included, same as with lists!
print(df.iloc[0:4, 1:6])

# Negative numbers count from the end: -1 is the last row
print(df.iloc[-1])

#%% Filtering with loc
# loc can also select all rows that meet a condition
young = df.loc[df['AGE']<25]
print(young.shape)

defaulters = df.loc[df['default'] == True]
print(defaulters.shape)

#%% Exercise 1
# a) Show the last 3 clients.
# b) Use iloc to show the 100th client. 
# c) Use loc to show LIMIT_BAL and AGE of the rows 10 to 15.
# d) Bonus: How many clients are older than 60?

# a)
print(df.tail(3))
# b)
print(df.iloc[99])
# c)
print(df.loc[10:15, ['LIMIT_BAL', 'AGE']])
# d)
old = df.loc[df['AGE'] > 60]
print(old.shape)

#%% 7. Descriptive statistics
# describe() summarises all number columns at once - here we choose four
cols = ['LIMIT_BAL', 'AGE', 'BILL_AMT1', 'PAY_AMT1']
print(df[cols].describe().round(0))

#%% Single statistics for one column
print('Minimum:', df['LIMIT_BAL'].min())
print('Maximum:', df['LIMIT_BAL'].max())
print('Mean:', round(df['LIMIT_BAL'].mean(), 2))
print('Standard deviation:', round(df['LIMIT_BAL'].std(), 2))

# A quantile splits the data: 25% of the clients have a limit below this value
print('25% quantile:', df['LIMIT_BAL'].quantile(0.25))
print('Median (50%):', df['LIMIT_BAL'].quantile(0.5))

# The mean of a bool column is the share of True values:
# here the share of clients who defaulted
print('Default rate:', round(df['default'].mean(), 4))

#%% Exercise 2
# a) What is the average age of the clients?
# b) What are the lowest and the highest credit limit (LIMIT_BAL)?
# c) Which credit limit do 90% of the clients stay below? 

# a)
print(df['AGE'].mean())
# b)
print(df['LIMIT_BAL'].min())
print(df['LIMIT_BAL'].max())
# c)
print(df['LIMIT_BAL'].quantile(0.9))

#%% 8. Visualisation
# A chart often shows at a glance what a table hides.
# matplotlib is the standard library for charts. We need its part pyplot,
# and plt is its short nickname - just like pd for pandas.
import matplotlib.pyplot as plt

# Histogram: how are the ages of the clients distributed?
# bins=30 splits the ages into 30 groups - try 10 or 60 and compare!
plt.hist(df['AGE'], bins=10)
plt.title('Age of the clients')
plt.xlabel('Age')
plt.ylabel('Number of clients')
plt.show()

# In Spyder, charts appear in the Plots pane (top right).

#%% Bar chart: how many clients defaulted?
# value_counts() counts how often each value occurs
# we have to define which data to use for our plot
counts = df['default'].value_counts()
print(counts)

plt.bar(counts.index.astype(str), counts.values)
plt.title('Did the client default?')
plt.xlabel('default')
plt.ylabel('Number of clients')
plt.show()

#%% Seaborn: a glimpse of what is possible
# seaborn builds on matplotlib and makes good-looking statistical charts with
# little code. sns is its usual nickname. We will not go into detail today -
# run the cell, look at the result and try to change things at home.
import seaborn as sns

# One figure with 2 x 2 charts. axes[row, column] chooses where a chart goes.
fig, axes = plt.subplots(2, 2, figsize=(14, 8))

# 1) Age distribution, split by default (hue = colour by group)
sns.histplot(data=df, x='AGE', hue='default', kde=True, ax=axes[0, 0])
axes[0, 0].set_title('Age distribution by default')

# 2) Credit limit per education level, split by default
sns.boxplot(data=df, x='EDUCATION', y='LIMIT_BAL', hue='default', ax=axes[0, 1])
axes[0, 1].set_title('Credit limit by education and default')

# 3) Default rate per payment status in September (PAY_0)
sns.barplot(data=df, x='PAY_0', y='default', errorbar=None, ax=axes[1, 0])
axes[1, 0].set_title('Default rate by payment status in September')
axes[1, 0].set_ylabel('Default rate')

# 4) Correlations between some columns: how strongly do they move together?
cols = ['LIMIT_BAL', 'AGE', 'PAY_0', 'BILL_AMT1', 'PAY_AMT1', 'default']
sns.heatmap(df[cols].corr(), annot=True, fmt='.2f', cmap='coolwarm', ax=axes[1, 1])
axes[1, 1].set_title('Correlations')

fig.suptitle('What seaborn can do')
plt.tight_layout()
plt.show()
