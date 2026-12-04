# -*- coding: utf-8 -*-
"""
Case II: Perceptron & Neural Networks - SOLUTION
Data Science & AI, Day 2

Question: Can a neural network predict credit card default?

Data: credit_default.csv, 30,000 credit card clients of a bank in Taiwan (2005).
Target: default = 1 if the client defaults next month, otherwise 0.

Neural networks are a new, very flexible model family. In scikit-learn they
follow the same fit / predict pattern you know from Chapter 3.

Run the cells (#%%) one by one with Ctrl + Enter.
"""

#%% 0. Imports
import pandas as pd                   # tables (DataFrames)
import matplotlib.pyplot as plt       # plots
from sklearn.model_selection import train_test_split        # train / test split
from sklearn.preprocessing import StandardScaler            # scaling
from sklearn.linear_model import LogisticRegression         # one neuron
from sklearn.neural_network import MLPClassifier            # neural network
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                             f1_score, confusion_matrix)

#%% 1. Load data and first look (Stage 0: Understand)
data = pd.read_csv('/Users/ewald/Coding Local/ds-courses-lecturers/course material 2026/Data Science & AI Course/Day-2/2_4_Neural_Networks/credit_default.csv')
print(data.shape)      # (rows, columns) = (clients, variables)

#%%
# Remember from Chapter 3: 22.1% of the clients default.
# A "model" that always predicts "no default" is already right 77.9% of the time.
# Every real model has to beat this baseline.
default_rate = data['default'].mean()     # mean of 0/1 values = share of 1s
print('Default rate: ', default_rate)


#%% 2a. Select inputs and target, one-hot encode the categories (Stage 1)
# Inputs (X): everything we know about a client before the prediction.
#   LIMIT_BAL         credit limit
#   SEX, EDUCATION,   personal information (codes)
#   MARRIAGE, AGE
#   PAY_0 ... PAY_6   repayment status per month (-1 = on time, 1, 2, ... = months late)
#   BILL_AMT1 ... 6   amount of the monthly bill
#   PAY_AMT1 ... 6    amount actually paid back per month
# Not included: ID (just a number, no information) and default (the answer).
features = ['LIMIT_BAL', 'SEX', 'EDUCATION', 'MARRIAGE', 'AGE',
            'PAY_0', 'PAY_2', 'PAY_3', 'PAY_4', 'PAY_5', 'PAY_6',
            'BILL_AMT1', 'BILL_AMT2', 'BILL_AMT3', 'BILL_AMT4', 'BILL_AMT5', 'BILL_AMT6',
            'PAY_AMT1', 'PAY_AMT2', 'PAY_AMT3', 'PAY_AMT4', 'PAY_AMT5', 'PAY_AMT6']
X = data[features]       # inputs: what the model may look at
y = data['default']      # target: what the model should learn to predict

#%% One hot encoding
# SEX, EDUCATION and MARRIAGE are codes, not amounts.
# Example MARRIAGE: 1 = married, 2 = single, 3 = others (0 = not documented)
# value_counts: how many clients have each code
print(X['MARRIAGE'].value_counts().sort_index())

# "single" (2) is not twice "married" (1), but a network multiplies every
# input with a weight, so it would read the codes as amounts.
# One-hot encoding: every code gets its own 0/1 column,
# 1 = "the client belongs to this category", 0 = "does not".
marriage_onehot = pd.get_dummies(X['MARRIAGE'], prefix='MARRIAGE', dtype=int)
print(marriage_onehot.head())

#%%
# Now the same for all three category columns at once.
# get_dummies replaces SEX, EDUCATION and MARRIAGE by their 0/1 columns
# and keeps all other columns as they are.
X = pd.get_dummies(X, columns=['SEX', 'EDUCATION', 'MARRIAGE'], dtype=int)
print(X.columns.tolist())  # Also check variable explorer

#%% 2b. Split into train and test (as in Chapter 3)
# The model learns on the training data only. The test data stays hidden
# and shows how well the model works for clients it has never seen.
# 75% to train the model, 25% (7,500 clients) to test it on unseen data.
# random_state=42: the same random split every time you run the code.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42)
print('train:', X_train.shape, ' test:', X_test.shape)


#%% 2c. Scaling: mandatory for neural networks
# LIMIT_BAL runs into the hundreds of thousands, PAY_0 from -2 to 8.
# Without scaling, the big numbers would dominate the weighted sums.
# StandardScaler: every column gets mean 0 and standard deviation 1.
# IMPORTANT: learn mean and std from the TRAINING data only (otherwise: leakage).
# (Trees in Chapter 3 did not need this: they only compare thresholds.)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)   # fit: learn mean and std, transform: apply
X_test_s = scaler.transform(X_test)         # only apply, with the TRAINING mean and std

#%% 3a. The perceptron: ONE neuron
# One neuron = weighted sum of all inputs + bias, followed by a sigmoid
# that turns the sum into a default probability between 0 and 1.
# This is exactly a logistic regression, so we can use LogisticRegression.
# Training = finding the weights that predict the training data best.
perceptron = LogisticRegression()
perceptron.fit(X_train_s, y_train)

#%%
# Evaluate on the test set with the imported metrics.
# predict() says "default" (1) if the probability is at least 50%.
y_pred = perceptron.predict(X_test_s)
print('accuracy =', round(accuracy_score(y_test, y_pred), 3))
print('precision =', round(precision_score(y_test, y_pred), 3))
print('recall =', round(recall_score(y_test, y_pred), 3))
# NEW: F1 = one number that balances precision and recall
# (0 = useless, 1 = perfect). High only if BOTH are good.
print('F1 =', round(f1_score(y_test, y_pred), 3))
print(confusion_matrix(y_test, y_pred))


#%% 3b. What did the perceptron learn? Look at the weights
# One weight per input column (coef_). All inputs are scaled, so the
# weights are comparable:
# positive weight -> higher default risk, negative weight -> lower risk,
# the longer the bar, the stronger the influence.
weights = pd.Series(perceptron.coef_[0], index=X.columns)
weights.sort_values().plot(kind='barh', figsize=(8, 9),
                           title='Perceptron weights (scaled features)')
plt.tight_layout()       # keeps the long column names readable
plt.show()


#%% 4a. From neuron to network: a multi-layer perceptron (MLP)
# An MLP connects many neurons in layers:
#   input layer (33 columns) -> hidden layer 1 -> hidden layer 2 -> output (1 neuron)
# Hidden layers let the network learn combinations and non-linear patterns
# that one neuron cannot capture (e.g. "late payment AND high bill").
# hidden_layer_sizes=(32, 16): hidden layer 1 with 32 neurons, layer 2 with 16.
# max_iter=30: the network goes through the training data 30 times (epochs).
# random_state=42: the start weights are random, fixed for reproducible results.
mlp = MLPClassifier(hidden_layer_sizes=(32, 16), max_iter=30, random_state=42)
mlp.fit(X_train_s, y_train)       # same fit / predict pattern as every model


#%% 
# Same evaluation as for the perceptron: is the network better?
y_pred = mlp.predict(X_test_s)
print('accuracy =', round(accuracy_score(y_test, y_pred), 3))
print('precision =', round(precision_score(y_test, y_pred), 3))
print('recall =', round(recall_score(y_test, y_pred), 3))
print('F1 =', round(f1_score(y_test, y_pred), 3))

# Confusion matrix: rows = truth, columns = prediction
#   [[correct "no default",  false alarms        ]
#    [missed defaulters,     caught defaulters   ]]
print(confusion_matrix(y_test, y_pred))


#%% 4b. Learning curve: how the error/loss falls during training
# In each epoch the network predicts, measures its error (the loss) and
# adjusts its weights a little. loss_curve_ stores the loss of every epoch.
# Falling curve -> the model learns.
# Flat curve -> more epochs bring little.
plt.plot(mlp.loss_curve_)
plt.xlabel('Epoch')
plt.ylabel('Training loss')
plt.title('MLP learning curve')
plt.show()


#%% 5. Business decision: whose credit limit do we reduce? (Stage 3: Evaluation)
# The model gives every client a default probability.
# predict_proba gives two columns: [P(no default), P(default)];
# [:, 1] takes the default probability.
probs_mlp = mlp.predict_proba(X_test_s)[:, 1]
print(probs_mlp[:10].round(2))      # default probabilities of the first 10 test clients

# The bank decides: reduce the credit limit if the default risk is at least 60%.
# Try other thresholds (0.7, 0.5, 0.3, 0.2): which one would you choose?
threshold = 0.6
reduce_limit = (probs_mlp >= threshold).astype(int)   # 1 = reduce, 0 = keep

# Confusion matrix: rows = truth (0 = no default, 1 = default),
# columns = decision (0 = keep limit, 1 = reduce limit).
# cm[row, column] picks one number.
cm = confusion_matrix(y_test, reduce_limit)
tn = cm[0, 0]     # true negatives:  good client, limit kept
fp = cm[0, 1]     # false positives: good client, limit reduced (false alarm)
fn = cm[1, 0]     # false negatives: defaulter, limit kept (missed)
tp = cm[1, 1]     # true positives:  defaulter, limit reduced (caught)

print('Limits reduced:              ', tp + fp)
print('  of these really defaulted: ', tp)
print('  good clients hit:          ', fp)
print('Defaulters missed:           ', fn)


#%% 6. Prediction for one client (Stage 4: Prediction)
# New data must get exactly the same preparation: same columns, same scaler.
# iloc[[0]]: the first test client (double brackets keep it a table with 1 row)
client = X_test.iloc[[0]]
print(client)
prob = mlp.predict_proba(scaler.transform(client))[0, 1]   # row 0, P(default)
print('Predicted default probability:', round(prob * 100, 1), '%')

#%% ### 7. Exercise 1: ### what happens without scaling?
# In 2c we said: scaling is mandatory for neural networks. Let's test it.
# a) Train the same MLP as in 4a (hidden_layer_sizes=(32, 16), max_iter=30,
#    random_state=42), but use the UNSCALED data X_train instead of X_train_s.
# b) Predict on the unscaled test data X_test and print accuracy, precision,
#    recall, F1 and the confusion matrix (as in 4a).
# c) Compare with the scaled network from 4a and with the 77.9% of the
#    "never default" baseline. What happened? Look at the confusion matrix:
#    how many clients does the network flag as "default"?
mlp_unscaled = MLPClassifier(hidden_layer_sizes=(32, 16), max_iter=30, random_state=42)
mlp_unscaled.fit(X_train, y_train)                # unscaled training data

y_pred = mlp_unscaled.predict(X_test)             # unscaled test data
print('accuracy =', round(accuracy_score(y_test, y_pred), 3))
print('precision =', round(precision_score(y_test, y_pred), 3))
print('recall =', round(recall_score(y_test, y_pred), 3))
print('F1 =', round(f1_score(y_test, y_pred), 3))
print(confusion_matrix(y_test, y_pred))

# Answer: without scaling the network fails. Columns like LIMIT_BAL and
# BILL_AMT (hundreds of thousands) dominate the weighted sums, the small
# columns (PAY_0, the 0/1 columns) hardly count, and training gets unstable.
# The network flags far too many clients as "default": accuracy drops
# below the "never default" baseline.


#%% 8. ### Exercise 2: ### try different network sizes
# Like Task 3 in Chapter 3 (different max_depth / n_estimators):
# a) Use a for loop over the network sizes below. In each round: build an
#    MLPClassifier with these hidden_layer_sizes (max_iter=30, random_state=42),
#    fit it on the scaled training data and compute the F1 on the training
#    and on the test data. Which size has the highest test F1?
# b) Compare training and test F1. Where does the network start to
#    memorize the training data (overfitting)?
#    Hint: training F1 rising while test F1 falls = overfitting.
# (8,) = one hidden layer with 8 neurons, (32, 16) = two hidden layers, ...
for layers in [(8,), (32,), (32, 16), (128, 64), (256, 128, 64)]:
    model = MLPClassifier(hidden_layer_sizes=layers, max_iter=30, random_state=42)
    model.fit(X_train_s, y_train)
    train_f1 = f1_score(y_train, model.predict(X_train_s))   # data it learned from
    test_f1 = f1_score(y_test, model.predict(X_test_s))      # unseen data
    print(layers, '| train F1 =', round(train_f1, 3), '| test F1 =', round(test_f1, 3))

# Answer: the training F1 keeps rising with bigger networks, the test F1 is
# highest for (32, 16) and falls for bigger networks -> they start to
# memorize the training data (overfitting). Bigger is not always better.




# %%
