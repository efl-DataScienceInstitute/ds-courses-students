---
marp: true
theme: default
footer: "efl - the Data Science Institute | By Dr. Benjamin Henrich"
paginate: true
size: 16:9

style: |
  section {
    position: relative;
    background: #ffffff;
    color: #000000;
    font-size: 24px !important;
    padding: 60px 50px;
    overflow: hidden;
  }

  section::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 22px;
    background: #ff8400;
    z-index: 0;
  }

  section::after {
    content: "";
    position: absolute;
    bottom: 0;
    left: 0;
    width: 100%;
    height: 32px;
    background: #ff8400;
    z-index: 0;
  }

  h1, h2, h3 {
    color: #000000;
  }

  ul, ol, li {
    font-size: 24px !important;
  }

  footer {
    position: absolute;
    bottom: 6px;
    left: 25px;
    right: 25px;
    color: #000000;
    font-size: 13px;
    z-index: 1;
  }

  code {
    font-size: 18px !important;
  }

  pre {
    font-size: 16px !important;
    background: #f5f5f5;
    padding: 12px;
    border-radius: 6px;
  }

  table {
    font-size: 20px !important;
  }

  .source {
    font-size: 14px !important;
    color: #555555;
    margin-top: 10px;
  }
---

<!-- paginate: false -->

# Introduction to Data Science  
# & Machine Learning

**From Question → Data → Insights → Decision**

Version: 3.0  
Dataset: Default of Credit Card Clients (UCI)

<!-- paginate: true -->

---

# Agenda

1. Learning Goals
2. What is Data Science?
3. History of Data Science (at a Glance)
4. Roles and Skills
5. A Data Science Process (KDD)
6. **Data Science by Example** (Credit Card Default)
   - The Question
   - Get the Data
   - Data Pre-processing
   - Feature Engineering
   - Modelling (Perceptron example)
   - Evaluation
7. Data Visualization & Board Presentation
8. Lessons Learned

---

# Learning Goals

By the end of this session you will be able to:

- Define Data Science and distinguish it from related fields
- Apply a structured process (KDD / CRISP-DM style)
- Load, inspect and clean a real dataset in Python
- Perform basic feature engineering
- Train a simple model (Perceptron) and evaluate it
- Present findings in a board-ready way

---

# What is Data Science?

---

# Core Definition

> Data Science uses scientific methods, processes and systems  
> to extract knowledge and insights from data.

It is **interdisciplinary**:

- Statistics & Mathematics
- Computer Science / Programming
- Domain Expertise
- Communication & Decision Support

<p class="source">U.S. Census Bureau / Harvard SEAS definition</p>

![bg blur:0px right:50% 99%](src/what_is_data_science.jpg)

---

# Purpose

Turn messy, real-world data into **better decisions**.

In our example today:  
**Can we predict which credit card clients are likely to default next month?**

---

# History of Data Science (at a Glance)

- **1962** – John Tukey: “The Future of Data Analysis”
- **1974** – Peter Naur introduces the term “data science”
- **1997** – Jeff Wu: Statistics should become Data Science
- **2001** – William Cleveland: broader applied vision
- **2009** – Yeh & Lien: Credit card default study (our dataset)
- **2012** – AlexNet → Deep Learning breakthrough
- **2017** – Transformers → Foundation Models / LLMs

Progress has been **non-linear**.

![bg blur:0px right:40% 99%](src/history_of_data_science.jpg)


---

# Roles and Skills (Example, not Limited)

| Role                    | Main Focus                              |
|-------------------------|-----------------------------------------|
| Data Analyst / BI       | Descriptive insights & reporting        |
| Data Scientist          | End-to-end problem solving & modelling  |
| ML Engineer / MLOps     | Productionizing models                  |
| Data Engineer           | Reliable data pipelines & infrastructure|


**Key skills**: Domain understanding, statistical thinking, coding (Python), communication.

![bg blur:0px right:40% 110%](src/roles.jpg)

---

# A Data Science Process (Example)

**Knowledge Discovery in Databases (KDD)**

Business Understanding  
→ Data Selection  
→ Pre-processing / Cleaning  
→ Transformation / Feature Engineering  
→ Data Mining / Modelling  
→ Interpretation / Evaluation  
→ Deployment / Action

Closely related to **CRISP-DM**.

<p class="source">Fayyad, Piatetsky-Shapiro & Smyth (1996)</p>

![bg blur:0px right:50% 100%](src/KDD.jpg)


---

# Data Science by Example

**Dataset**: Default of Credit Card Clients  
UCI Machine Learning Repository (Yeh & Lien, 2009)

- 30,000 clients (Taiwan)
- Target: `default payment next month` (1 = Yes, 0 = No)
- Features: credit limit, demographics, repayment history, bill amounts, payment amounts

---

# The Question

**Business question**:  
Which clients are likely to default on their credit card payment next month?

**Analytics framing**:
- This is a **binary classification** problem
- Goal is **prediction** (not pure exploration)
- Clear direction → we can define success metrics later (Accuracy, Precision, Recall, AUC…)

> Exploration vs. Clear Direction  
> Always decide early whether you are exploring or answering a specific decision question.

---

# Get the Data

```python
#%% Load the dataset (after downloading from UCI)
# Get the Data
# Dependency: /usr/local/bin/python3.13 -m pip install xlrd openpyxl
import pandas as pd
import os
print(os.getcwd())

df = pd.read_excel("default of credit card clients.xls", header=1)

# Quick overview
print(df.shape)          # (30000, 25)
print(df.columns.tolist())
df.head()
```

Target column is usually named:  
`default payment next month`

---

# First Look at the Data

```python
df.describe()

df["default payment next month"].value_counts(normalize=True)
# Typical class distribution ≈ 22% default, 78% non-default
```

**Key variables**:
- `LIMIT_BAL` – Amount of given credit
- `SEX`, `EDUCATION`, `MARRIAGE`, `AGE`
- `PAY_0` … `PAY_6` – Repayment status (recent months)
- `BILL_AMT1` … `BILL_AMT6` – Bill statement amounts
- `PAY_AMT1` … `PAY_AMT6` – Previous payment amounts

---
# Data Pre-processing
> The Goal is to have useful data points.
![bg blur:0px right:50% 100%](src/data_pre_process_goal.png)

---
# Data Pre-processing

Common steps for this dataset:

```python
# Check missing values
df.isnull().sum()

# Check duplicates
df.duplicated().sum()
df = df.drop_duplicates()

# Rename target for convenience
df = df.rename(columns={"default payment next month": "default"})
```

**Reality**: Pre-processing is often 60–80% of the work.

---
# The Problem of Pre-Processing
![bg blur:0px right:50% 100%](src/pre_processing_trade_off.png)


---

# Feature Engineering Ideas
## Possible engineered features:

- Payment status trends (worsening / improving)
- Bill-to-limit ratio
- Payment-to-bill ratio
- Average payment delay
- Age groups / bins
- Interaction: `LIMIT_BAL` × recent payment behaviour


Good features often matter more than fancy algorithms.


--- 
# Feature Engineering Idea: Bill to Limit
> Idea: How much of the customer’s credit limit is currently used?

- High value (close to 1 or higher) => Customer is using almost all (or more than) their available credit → higher risk

- Low value => Customer only uses a small part of their limit => lower risk

```python
df["bill_to_limit"] = df["BILL_AMT1"] / (df["LIMIT_BAL"] + 1)
```

--- 
# Feature Engineering Idea: Pay to Bill

> Idea: How much of the last bill the customer actually paid.
- High value (close to 1 or higher) => Customer paid most or all of the bill => good payment behavior.

- Low value => Customer paid only a small part of the bill => possible payment problems

```python
df["pay_to_bill"]  = df["PAY_AMT1"] / (df["BILL_AMT1"] + 1)
```

---

# Data Modelling – Types

| Type              | Goal                              | Example in our case              |
|-------------------|-----------------------------------|----------------------------------|
| **Classification**| Predict a category                | Default (Yes/No)                 |
| **Regression**    | Predict a continuous value        | Probability of default / loss    |
| **Clustering**    | Find groups                       | Client segments                  |
| **Anomaly Detection** | Find unusual cases            | Unusual payment patterns         |

Today we focus on **binary classification**.

---
# Modelling Ideas
![bg blur:0px right:70% 100%](src/modelling_ideas.jpg)

---

# Model Selection – Why a Perceptron?

The **Perceptron** is the simplest neural network unit.

- Linear classifier
- Easy to understand and implement
- Good didactic starting point before Logistic Regression, Trees, or Neural Nets
- Shows the core idea: weighted sum + threshold

Later we can compare it with stronger models.

---

# Perceptron – Concept
The perceptron is an algorithm for supervised learning of binary classifiers. 
$$
\hat{y} = \begin{cases}
1 & \text{if } \mathbf{w}^\top \mathbf{x} + b \ge 0 \\
0 & \text{otherwise}
\end{cases}
$$

- $(\mathbf{w})$: weights  
- $(b)$: bias  
- Learning rule updates weights when prediction is wrong

* The bias is like the intercept in a line. With bias, the model can shift up or down freely.

---

# Perceptron – Concept
![bg blur:0px right:70% 90%](src/Perceptron.png)

---
# Perceptron - This is the Magic
```python
from sklearn.linear_model import Perceptron
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
model = make_pipeline(
    StandardScaler(),
    Perceptron(max_iter=1000, random_state=42, verbose=1)
)
```

Note: The Pipeline combines two steps into one object. > 
StandardScaler => scales the data; StandardScaler for every column sets the mean to 0; standard deviation to 1
Perceptron => trains the model

---

![bg blur:0px right:70% 100%](src/modelling_ideas.jpg)



---
# From Modelling to Traning

![bg blur:0px right:70% 80%](src/data_science_modelling.png)

---
# Train-Test Split 

```python
from sklearn.model_selection import train_test_split

# Train and Test Data
# X = features
# Y = target
# default = 0 => The client paid as required (no default).
# default = 1 => The client did not pay the amount they owed (they defaulted).


features = ["LIMIT_BAL", "AGE", "PAY_0", "PAY_2", "BILL_AMT1", "PAY_AMT1"]
X = df[features]
y = df["default"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y,
)

model.fit(X_train, y_train)
```

Note: `stratify=y`: Keep the same distribution of the target variable (y) in both the training and the test set.

---

# Evaluation

```python
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))
```

---
# Watching a Model Tran
```bash
-- Epoch 5
Norm: 14.47, NNZs: 6, Bias: -7.000000, T: 112500, Avg. loss: 1.041413
```
| Term            | Meaning |
|-----------------|--------|
| **Epoch 5**     | The model has completed 5 full passes through the training data. |
| **Norm**        | Size (length) of the weight vector. Shows how large the weights are. |
| **NNZs**        | Number of Non-Zero weights. Here: 6 features are being used (none were driven to exactly zero). |
| **Bias**        | The bias term (intercept) of the Perceptron. Currently -7.0. The weighted sum of the features needs to be quite high (at least +7) before the model predicts “Default |
| **T**           | Total number of weight updates so far (number of samples processed). 112.500 = 5 epochs × 22.500 training samples. |
| **Avg. loss**   | Average number of mistakes (misclassifications) per sample in this epoch. Lower is better. |

---
# Example 

```python

              precision    recall  f1-score   support

           0       0.78      0.95      0.85      5841
           1       0.18      0.04      0.07      1659

    accuracy                           0.75      7500
   macro avg       0.48      0.49      0.46      7500
weighted avg       0.64      0.75      0.68      7500
```
---
# Detailed Explanation 
Precision: 
- Class 0: When the model predicts “No Default”, it is correct 78% of the time.
- Class 1: When the model predicts “Default”, it is correct only 18% of the time.
>  Many false alarms.

Recall:
- Class 0: The model correctly finds 95% of all actual “No Default” cases.
- Class 1: The model only finds 4% of the actual defaults. 
- > It misses almost all real defaults (very poor performance).

---
# Precision vs. Recall
#### Positive class = Default (class 1)
Precision (Default) = 0.18
> When the model says “This customer will default”, it is only right 18% of the time.
> Many false alarms.

#### Recall (Default) = 0.04
Of all customers who actually defaulted, the model only caught 4% of them.
> It missed almost all real defaults.

---
F1-Score
- Harmonic mean of Precision and Recall.
- Extremely low for class 1 (0.07) because both Precision and Recall are bad.

----
# Overall Picture of the Model Performance:
- Accuracy = 75% looks acceptable at first glance.
- However, the model almost always predicts “No Default”.
- As a result, it fails to detect the important cases (actual defaults).

Conclusion:
> The Perceptron is basically useless for detecting defaults here. It is too weak for this problem (and/or the features are not informative enough). Stronger models such as Logistic Regression, Random Forest or XGBoost, combined with better feature engineering, would deliver much better Recall for the default class.
ermMeaning


---
**Important metrics for default prediction**:
- Precision / Recall for the default class
- AUC-ROC (later)
- Business cost of False Negatives vs. False Positives

Accuracy alone is often misleading with imbalanced data.

---
# Evaluation A General Challenge

![bg blur:0px right:70% 80%](src/useless_kpis.png)

---


# Data Visualization & Board Presentation

![bg blur:0px right:70% 80%](src/cover_lecture_guided_group_keynote.jpeg)

---

# The Art of Board Presentation

Most people show **all their work**.  
Executives want a **clear decision**.

**5-Step Pattern**:

1. **Cut delays** – Start where the story starts
2. **Powerful hook** – One sentence that states the opportunity/risk
3. **Story structure** – Hook → Build → Insight → Recommendation
4. **Strong recommendation** – Action + Reason + Expected Result
5. **Close with momentum** – Next step + Owner + Timeline

---

# Hook Example (Credit Default)

**Weak**:  
“Today I will present our analysis of the credit card default dataset.”

**Strong**:  
“We can reduce expected credit losses by identifying high-risk clients early.  
Here is a simple model that already flags a large share of future defaults.”

---

# Recommendation Structure

1. **Action**: What should we do?
2. **Reason**: Why does the data support it?
3. **Result**: What impact do we expect?

Example:  
“We recommend piloting a risk-based limit adjustment for the top 10% riskiest clients.  
The model identifies them with X% recall.  
Expected impact: lower default rate while protecting good customers.”

---

# Lessons Learned

1. Start with a clear business question
2. Data quality and feature engineering often beat complex models
3. Choose the right problem type (classification vs. regression…)
4. Simple models (Perceptron) are excellent for understanding
5. Always evaluate with business-relevant metrics
6. Presentation quality determines whether insights create impact
7. The goal is better decisions — not perfect models

---

# Bridge to Next Sessions

**Today**: Shared language + end-to-end example with real data

**Next**:
- Deeper Feature Engineering
- Stronger models (Trees, Ensembles, Neural Nets)
- From classical ML to modern approaches
- Hands-on group work with the dataset

---

# Questions & Discussion

What remains unclear?  
Where do you see the biggest opportunities in your organisation?

---

# Thank You

Dr. Benjamin Henrich  
efl – the Data Science Institute

---

# Selected References

- Yeh, I. C., & Lien, C. H. (2009). The comparisons of data mining techniques for the predictive accuracy of probability of default of credit card clients. *Expert Systems with Applications*.
- UCI Machine Learning Repository – Default of Credit Card Clients
- Fayyad, U., Piatetsky-Shapiro, G., & Smyth, P. (1996). From Data Mining to Knowledge Discovery in Databases.
- Donoho, D. (2015). 50 Years of Data Science.
- Harvard SEAS – What Is Data Science?
- Classic literature on Perceptron (Rosenblatt) and modern scikit-learn documentation
