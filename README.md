#  Credit Risk Predictor

> A machine learning–powered credit risk assessment app built with Python, scikit-learn, XGBoost, and Streamlit.

---

## Overview

Credit Risk Predictor is an end-to-end machine learning project that classifies loan applicants as **low risk (good)** or **high risk (bad)** based on personal and financial attributes. The project covers the full ML lifecycle — from exploratory data analysis and feature engineering to model selection, hyperparameter tuning, and deployment via an interactive Streamlit web app.

The final deployed model is an **Extra Trees Classifier** selected after benchmarking four algorithms (Decision Tree, Random Forest, Extra Trees, XGBoost) using 5-fold cross-validated Grid Search.

---

## Demo

![App Screenshot](1777183479801_image.png)

The app provides:
- A clean, premium-styled form for entering applicant details
- An animated **Creditworthiness Gauge** (Plotly)
- A verdict badge — `LOW RISK ✦` or `HIGH RISK ✗`
- Model confidence percentage and a plain-language risk summary

---

## Project Structure

```
credit-risk-predictor/
│
├── german_credit_data.csv          # Source dataset (German Credit Data)
├── Analysis_modeling.ipynb         # Full EDA + model training notebook
│
├── extra_trees_credit_model.pkl    # Saved best model (Extra Trees)
├── XGBoost_credit_model.pkl        # Saved XGBoost model
│
├── Sex_encoder.pkl                 # Label encoders for categorical features
├── Housing_encoder.pkl
├── Saving accounts_encoder.pkl
├── Checking account_encoder.pkl
├── target_encoder.pkl              # Encoder for target variable (Risk)
│
├── app.py                          # Minimal Streamlit app entry point
├── app_chk.py                      # Full-featured premium Streamlit app
│
└── README.md
```

---

## Dataset

**German Credit Data** — a classic benchmark dataset for credit scoring.

| Feature | Type | Description |
|---|---|---|
| Age | Numerical | Applicant's age in years |
| Sex | Categorical | `male` / `female` |
| Job | Ordinal | Employment level: 0 (unskilled) → 3 (highly skilled) |
| Housing | Categorical | `own` / `rent` / `free` |
| Saving accounts | Categorical | `little` / `moderate` / `quite rich` / `rich` |
| Checking account | Categorical | `little` / `moderate` / `rich` |
| Credit amount | Numerical | Loan amount requested |
| Duration | Numerical | Loan duration in months |
| **Risk** | **Target** | `good` (low risk) / `bad` (high risk) |

---

## Machine Learning Pipeline

### 1. Exploratory Data Analysis
- Distribution analysis of numerical features (Age, Credit Amount, Duration)
- Categorical feature analysis with count plots and risk stratification
- Outlier detection via box plots
- Correlation heatmap for numerical features
- Cross-tabulations (e.g., Credit Amount by Housing and Purpose)

### 2. Preprocessing
- Dropped rows with missing values (NaN)
- Removed unnamed index column
- Applied `LabelEncoder` to categorical features; encoders saved as `.pkl` files
- Encoded target variable (`good` → 1, `bad` → 0)
- 80/20 stratified train-test split (`random_state=1`)

### 3. Model Training & Selection

All models were tuned with **5-fold GridSearchCV** using accuracy as the scoring metric. Class imbalance was handled via `class_weight="balanced"` (tree models) and `scale_pos_weight` (XGBoost).

| Model | Hyperparameters Tuned |
|---|---|
| Decision Tree | `max_depth`, `min_samples_split`, `min_samples_leaf` |
| Random Forest | `n_estimators`, `max_depth`, `min_samples_split`, `min_samples_leaf` |
| **Extra Trees** ✅ | `n_estimators`, `max_depth`, `min_samples_split`, `min_samples_leaf` |
| XGBoost | `n_estimators`, `max_depth`, `learning_rate`, `subsample`, `colsample_bytree` |

> ✅ **Extra Trees Classifier** was selected as the final model and saved to `extra_trees_credit_model.pkl`.

---

## Getting Started

### Prerequisites

```bash
python >= 3.8
```

### Installation

```bash
git clone https://github.com/your-username/credit-risk-predictor.git
cd credit-risk-predictor
pip install -r requirements.txt
```

### Requirements

```
pandas
numpy
matplotlib
seaborn
scikit-learn
xgboost
joblib
streamlit
plotly
```

### Run the App

```bash
streamlit run app_chk.py
```

The app will open at `http://localhost:8501`.

> **Note:** Ensure all `.pkl` files are in the same directory as `app_chk.py` before running.

---

## Usage

1. Fill in the applicant's **Personal Information** (age, gender, employment level).
2. Fill in the **Financial Profile** (housing status, savings, checking account, credit amount, loan duration).
3. Click **Analyse Credit Risk**.
4. View the result — risk verdict, creditworthiness gauge, and model confidence.

---

## File Descriptions

| File | Description |
|---|---|
| `Analysis_modeling.ipynb` | Complete notebook: EDA, preprocessing, model training, evaluation |
| `app_chk.py` | Full Streamlit app with premium UI and Plotly gauge |
| `app.py` | Lightweight Streamlit app entry point |
| `extra_trees_credit_model.pkl` | Trained Extra Trees model (primary) |
| `XGBoost_credit_model.pkl` | Trained XGBoost model (alternate) |
| `*_encoder.pkl` | Fitted LabelEncoders for each categorical feature |
| `target_encoder.pkl` | Fitted LabelEncoder for the target variable |
| `german_credit_data.csv` | Raw dataset |

---

## Tech Stack

| Layer | Tools |
|---|---|
| Data & EDA | `pandas`, `numpy`, `matplotlib`, `seaborn` |
| Modeling | `scikit-learn`, `xgboost` |
| Serialization | `joblib` |
| Web App | `streamlit`, `plotly` |

---

## License

This project is for educational and portfolio purposes. The German Credit dataset is publicly available via the [UCI Machine Learning Repository](https://archive.ics.uci.edu/ml/datasets/statlog+(german+credit+data)).

---

## Author

Built with ❤️ using Python and Streamlit.
