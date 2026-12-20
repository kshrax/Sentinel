# SENTINEL
### Intelligent Customer Churn Prediction & Business Decision Support System

An end-to-end machine learning application that predicts customer churn, identifies at-risk customers, explains important churn factors, and supports data-driven customer retention decisions.

---

## 1. Project Overview

Customer churn is a major challenge for subscription-based businesses. Losing existing customers can affect revenue, customer relationships, and long-term business growth.

**Sentinel** is an AI-powered customer intelligence and decision support system designed to identify customers who are likely to discontinue a service.

Using machine learning, Sentinel estimates customer churn probability, categorizes customers into risk segments, and provides actionable retention recommendations.

The system combines predictive analytics, customer segmentation, interactive visualizations, and business intelligence in a unified Streamlit application.

## 2. Objectives

- Predict the likelihood of customer churn using machine learning.
- Identify high-risk, medium-risk, and low-risk customers.
- Analyze customer behavior and churn patterns.
- Understand the features influencing churn predictions.
- Generate actionable customer retention recommendations.
- Provide an interactive business intelligence dashboard.
- Support data-driven customer retention strategies.

## 3. Key Features

### Executive Overview
- Overall customer and churn statistics.
- Customer risk distribution.
- Business performance indicators.
- High-level retention insights.

### Customer Analytics
- Interactive customer segmentation.
- Filtering by contract, internet service, payment method, and churn status.
- Analysis of tenure and monthly charges.
- Customer-level data exploration.

### Churn Prediction
- Individual customer churn prediction.
- Batch prediction through CSV uploads.
- Churn probability estimation.
- Customer risk classification.
- Retention recommendations.

### Risk & Retention
- High-, medium-, and low-risk customer segmentation.
- Identification of priority customers.
- Monthly billing exposure analysis.
- Suggested retention strategies.

### Model Insights
- Model performance evaluation.
- Classification metrics.
- Feature importance visualization.
- Interpretation of important churn factors.

## 4. Dataset

Sentinel uses the **IBM Telco Customer Churn dataset**, a publicly available telecommunications customer dataset.

**Dataset source:**  
https://www.kaggle.com/datasets/blastchar/telco-customer-churn

### Dataset Information

| Attribute | Description |
|---|---|
| Dataset | IBM Telco Customer Churn |
| Total records | 7,043 |
| Total columns | 21 |
| Target variable | Churn |
| Positive class | Yes |
| Negative class | No |
| Domain | Telecommunications |

### Important Features

- Customer tenure
- Contract type
- Internet service
- Monthly charges
- Total charges
- Payment method
- Online security
- Tech support
- Streaming services
- Paperless billing

### Target Variable

The target variable is `Churn`.

- `Yes (1)` – Customer discontinued the service.
- `No (0)` – Customer continued the service.

### Class Distribution

| Customer Status | Customers | Percentage |
|---|---:|---:|
| No Churn | 5,174 | 73.46% |
| Churn | 1,869 | 26.54% |

The dataset exhibits class imbalance, which is considered during model evaluation.

*Dataset attribution and applicable usage terms should be retained with the original dataset source.*

## 5. Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend / Interface | Streamlit |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn, XGBoost |
| Data Visualization | Plotly, Matplotlib |
| Model Persistence | Joblib / Pickle |
| Development Environment | Visual Studio Code |
| Version Control | Git, GitHub |

## 6. Machine Learning Methodology

Sentinel follows an end-to-end machine learning workflow.

1. **Data Collection:** Obtain the publicly available IBM Telco Customer Churn dataset.
2. **Data Understanding:** Inspect dataset dimensions, data types, target distribution, and data quality.
3. **Data Preprocessing:** Handle missing values, inconsistent values, categorical variables, and numerical features.
4. **Feature Engineering:** Prepare numerical and categorical features for model training.
5. **Data Splitting:** Separate training and testing data using a stratified splitting strategy.
6. **Model Training:** Train a supervised classification model using XGBoost.
7. **Model Evaluation:** Evaluate predictions using accuracy, precision, recall, F1-score, and balanced accuracy.
8. **Prediction:** Generate churn probabilities for individual customers and uploaded customer datasets.
9. **Business Recommendations:** Translate customer risk information into suggested retention actions.

### Model Selection

The current deployed model is **XGBoost Classifier**, a gradient-boosting algorithm suitable for structured tabular classification problems.

A preprocessing pipeline is used to handle numerical and categorical features before prediction.

The pipeline includes:
- Numerical feature scaling using StandardScaler.
- Categorical feature encoding using OneHotEncoder.
- XGBoost classification.

The saved model is stored as:

`models/xgb_pipeline.pkl`

### Classification Threshold

Sentinel currently uses a classification threshold of **0.40**.

A lower threshold than the conventional 0.50 is used to increase sensitivity towards potential churn customers. This involves a trade-off between identifying more actual churners and generating additional false-positive predictions.

## 7. Model Evaluation

The current model was evaluated on a held-out test dataset.

### Performance Metrics

| Metric | Score |
|---|---:|
| Accuracy | 78.64% |
| Precision | 58.80% |
| Recall | 65.24% |
| F1-Score | 61.85% |
| Balanced Accuracy | 74.36% |

### Interpretation

- **Accuracy:** Measures the proportion of correctly classified customers.
- **Precision:** Measures how many customers predicted to churn actually churned.
- **Recall:** Measures how many actual churn customers were successfully identified.
- **F1-Score:** Balances precision and recall.
- **Balanced Accuracy:** Accounts for performance across both target classes.

Recall is particularly relevant because failing to identify a customer who is likely to churn may result in a missed retention opportunity.

These metrics represent the current held-out test results at the 0.40 threshold.

## 8. Business Insights

The dataset analysis highlights several patterns associated with customer churn.

1. **Contract Type:** Month-to-month customers exhibit substantially higher churn (42.71%) than customers on one-year (11.27%) and two-year contracts (2.83%).

2. **Internet Service:** Fiber optic customers show a churn rate of 41.89%, compared with 18.96% for DSL customers.

3. **Payment Method:** Customers using electronic checks have a churn rate of 45.29%, higher than customers using automatic bank transfers (16.71%) or automatic credit cards (15.24%).

4. **Customer Tenure:** Customer tenure is an important variable in understanding customer retention patterns.

5. **Service Adoption:** Features such as online security and technical support contribute to the model's churn predictions and provide useful areas for further customer analysis.

These observations describe associations in the dataset and should not be interpreted as proof of causation.

## 9. Retention Recommendations

Sentinel provides rule-based business recommendations based on customer attributes and predicted risk.

Examples include:

- Offering suitable contract incentives to month-to-month customers.
- Reviewing service experience for customers using fiber optic internet.
- Encouraging convenient automatic payment options.
- Prioritizing proactive engagement with high-risk customers.
- Reviewing support and security service adoption.

Recommendations are decision-support suggestions, not guaranteed churn-prevention outcomes. Final retention decisions should involve business review and customer context.

## 10. Project Structure

```text
Sentinel/
│
├── app.py
│
├── pages/
│   ├── 1_Executive_Overview.py
│   ├── 2_Customer_Analytics.py
│   ├── 3_Churn_Prediction.py
│   ├── 4_Risk_Retention.py
│   └── 5_Model_Insights.py
│
├── components/
│   ├── __init__.py
│   ├── sidebar.py
│   ├── cards.py
│   └── charts.py
│
├── src/
│   ├── __init__.py
│   ├── theme.py
│   ├── data_loader.py
│   ├── prediction.py
│   └── recommendations.py
│
├── data/
│   ├── raw/
│   └── processed/
│       ├── cleaned_customer_churn.csv
│       ├── customer_profiles.pkl
│       └── customer_recommendations.csv
│
├── models/
│   └── xgb_pipeline.pkl
│
├── notebooks/
│
├── reports/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 11. Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- Visual Studio Code (recommended)

### Step 1: Clone the repository

```bash
git clone https://github.com/kshrax/Sentinel.git
```

### Step 2: Navigate to the project directory

```bash
cd Sentinel
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

`http://localhost:8501`

### Important

The application requires the processed data files and trained model artefacts in their expected locations.

The raw dataset is excluded from the Git repository. Download it from the original source and follow the preprocessing workflow if you need to reproduce the processed files.

## 12. Limitations

- The model is trained on a publicly available telecommunications dataset and may not generalize to other industries.
- Predictions are based on historical customer data and may not reflect future customer behavior.
- Model performance depends on data quality and feature availability.
- Feature importance indicates predictive relevance, not causation.
- Retention recommendations are rule-based and require business validation.
- Churn probabilities are estimates, not guarantees.

## 13. Future Scope

- Integration with live customer data sources.
- Model comparison and hyperparameter optimization.
- Advanced explainability using SHAP.
- Automated retention campaign integration.
- Customer lifetime value estimation.
- Continuous model monitoring and retraining.
- Deployment through a cloud platform.

## 14. Responsible AI and Acknowledgements

This project uses a publicly available IBM Telco Customer Churn dataset for educational and assessment purposes.

Third-party libraries and frameworks are used under their respective licences.

AI assistance was used during parts of development for guidance, code debugging, documentation, and refinement. Generated suggestions were reviewed and adapted as part of the implementation. The project methodology, code, and results should be understood and explained by the project developer.

## 15. Author

**Norah (Shravani Kadu)**

AI & Data Science Engineering Student

GitHub: https://github.com/kshrax

---

**Sentinel — Turning Customer Data into Retention Intelligence.**
