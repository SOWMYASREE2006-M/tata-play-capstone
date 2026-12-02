# Tata Play Subscriber Retention & Support Copilot

## Overview

This project builds an end-to-end Subscriber Retention and Support Copilot for Tata Play. The solution cleans and validates subscriber data, predicts customer churn, segments subscribers, estimates revenue at risk, classifies support tickets, and provides policy-grounded assistance using a Retrieval-Augmented Generation (RAG) workflow.

The project is divided into four parts:

- Part A: Data Foundation
- Part B: Churn Prediction
- Part C: Segments, Revenue Prediction and Revenue-at-Risk
- Part D: Support Copilot (Prompting, Validation, Retrieval and Retention Briefs)

---

## Reproduce

1. Create a virtual environment

python -m venv venv

2. Activate the virtual environment

Windows:

venv\Scripts\activate

3. Install required packages

pip install -r requirements.txt

4. Generate the synthetic datasets

python generate_data.py

5. Run Part A scripts

python scripts/part_a_audit.py

python scripts/clean_subscribers.py

python scripts/clean_recharges.py

python scripts/create_database.py

6. Run Part B scripts

python scripts/create_features.py

python scripts/logistic_regression_model.py

python scripts/random_forest_model.py

python scripts/generate_test_scores.py

7. Run Part C scripts

python scripts/kmeans_silhouette.py

python scripts/create_segments.py

python scripts/revenue_models.py

python scripts/revenue_at_risk.py

8. Run Part D scripts

python scripts/call_llm.py

python scripts/prompt_classifier.py

python scripts/ticket_validation.py

python scripts/chroma_load.py

python scripts/policy_assistant.py

python scripts/retention_briefs.py


## Part A – Data Foundation

### Data Audit

Subscribers:

- Total Rows: 2415
- Exact Duplicates: 15
- Missing Ages: 99
- Missing Payment Modes: 116

Recharges:

- Total Rows: 13055
- Exact Duplicates: 60

### Data Cleaning

Subscribers:

- Removed duplicates
- Standardized city names
- Standardized auto-renew values
- Invalid ages converted to missing values

Final city counts:

- Mumbai: 524
- Delhi: 436
- Chennai: 391
- Bengaluru: 386
- Hyderabad: 262
- Pune: 245
- Kolkata: 156

Auto Renew:

- No: 1355
- Yes: 1045

Recharges:

- Cleaned recharge amounts
- Standardized status values
- Removed unknown subscribers
- Parsed recharge dates

Final recharge records:

- 12985 rows

Recharge Status:

- Success: 11442
- Failed: 1422
- Pending: 121

Total Successful Recharge Revenue:

- INR 6,457,573

### Database

Created:

```text
data/tataplay.db
```

### SQL Queries

Implemented:

- Revenue by Plan
- Subscribers with No Successful Recharge
- Ranking within Cities
- Running Total for Subscriber TP00010

---

## Part B – Churn Prediction

### Feature Engineering

Created:

- n_success_6m
- n_failed_6m
- recency_days

### Train / Validation / Test Split

- Train: 1440
- Validation: 480
- Test: 480

### Leakage Analysis

Leakage Columns:

- closure_request_logged
- next_cycle_recharge_inr

Results:

With Leakage:

- Accuracy: 0.992
- F1 Score: 0.980

Without Leakage:

- Accuracy: 0.840
- F1 Score: 0.446

### Models

Majority Baseline:

- Accuracy: 0.785
- F1 Score: 0.000

Logistic Regression:

- Accuracy: 0.838
- F1 Score: 0.552

Random Forest:

- Accuracy: 0.833
- F1 Score: 0.512

### Cross Validation

Best Logistic Regression Parameter:

- C = 0.1

Best Cross Validation F1:

- 0.513

### Threshold Optimization

Best Threshold:

- 0.20

Best Cost:

- INR 55,800

### Model Output

Created:

```text
outputs/churn_model.joblib
outputs/test_scores.csv
```

---

## Part C – Segments and Revenue Intelligence

### Customer Segmentation

Features:

- tenure_months
- monthly_recharge_inr
- hours_watched_per_week

Best K:

- 2

Silhouette Score:

- 0.420

Segments:

1. Premium_Engaged
2. Casual_Users

### Revenue Prediction

Linear Regression:

- MAE: 20.08
- R²: 0.993

Ridge Regression:

- MAE: 20.05
- R²: 0.993

Lasso Regression:

- MAE: 20.08
- R²: 0.993

Selected Model:

- Ridge Regression

### Revenue at Risk

Generated:

```text
outputs/segments.csv
outputs/retention_priority.csv
```

---

## Part D – Support Copilot

### Reliable Client

Implemented:

- Status 200 handling
- Status 400 handling
- Status 401 handling
- Status 404 handling
- Status 429 retry handling
- Length response handling

### Ticket Classification

Classification Accuracy:

- 0.967

Categories:

- billing
- signal
- plan_change
- cancellation

### Validated Extraction

Implemented:

- TicketRecord Pydantic model
- Category validation
- Urgency validation
- Retry logic
- Manual review workflow

### Policy Assistant

Implemented:

- Chunk Size = 400
- Overlap = 60
- ChromaDB Storage
- Retrieval
- Grounded Answer Generation

### Retention Briefs

Generated retention recommendations for high-priority subscribers using policy-guided recommendations.

### Outputs

Created:

```text
outputs/ticket_classification.csv
outputs/ticket_extractions.jsonl
outputs/rag_eval.csv
outputs/retention_briefs.jsonl
```

---

## Limitations and Next Steps

### Limitations

1. Synthetic datasets are used and may not fully represent real subscriber behaviour.

2. Churn modelling uses only a single observation period and one churn evaluation window.

3. The project relies on a deterministic mock language model instead of a production-grade LLM.

4. Revenue-at-risk and retention prioritization use historical outcomes that would not be known in a future production environment.

5. Some retrieval decisions depend on small similarity margins between retrieved chunks.

### Next Steps

1. Replace synthetic datasets with real subscriber data.

2. Train models using multiple historical periods.

3. Integrate a real hosted LLM.
