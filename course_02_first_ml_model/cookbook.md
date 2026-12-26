# Course 2 Cookbook: Building Your First Machine Learning Model

Audience: IT and Computer Science students.

Language style: English technical terms, French explanation during the workshop.

## Before the workshop

1. Read the PPT once to understand the workflow.
2. Open Google Colab and make sure your Google account works.
3. Do not upload a notebook or dataset yet. We will share them during the workshop.
4. Do not install anything. Colab already has pandas, matplotlib and scikit-learn.

## What you will build

You will train a first supervised ML model for churn prediction.

- Target: `Churn`
- Features: customer service and billing columns
- Model: Logistic Regression
- Evaluation: accuracy, confusion matrix, precision, recall and F1-score

## Key vocabulary

- `X`: features used by the model.
- `y`: target to predict.
- `train_test_split`: separates learning data from evaluation data.
- `Pipeline`: groups preprocessing and model training.
- `OneHotEncoder`: turns categories into numeric columns.
- `Confusion Matrix`: shows correct predictions and mistakes.
- `Recall`: among real churners, how many the model catches.

## Workshop steps

The dataset and notebook will be shared live during the workshop.

1. Load the CSV and inspect `df.shape`, `df.info()` and `df["Churn"].value_counts()`.
2. Define `X` and `y`.
3. Calculate the baseline accuracy.
4. Split into train and test data.
5. Build preprocessing with `ColumnTransformer`.
6. Train Logistic Regression inside a `Pipeline`.
7. Evaluate with metrics and confusion matrix.
8. Rank customers by `churn_probability`.
9. Complete the mini challenge with extra features or another model.

## What to remember

Split before preprocessing. Do not use identifiers as features. Do not report accuracy alone. Explain model mistakes in business language.
