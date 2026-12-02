Tata Play Subscriber Retention & Support Copilot
Overview

This project builds an end-to-end Subscriber Retention and Support Copilot for Tata Play. The solution cleans and validates subscriber data, predicts customer churn, segments subscribers, estimates revenue at risk, classifies support tickets, and provides policy-grounded assistance using a Retrieval-Augmented Generation (RAG) workflow.

The project consists of four parts:

Part A: Data Foundation
Part B: Churn Prediction
Part C: Segment Analysis and Revenue Intelligence
Part D: Support Copilot
Reproduce
Create a virtual environment

python -m venv venv

Activate the environment

Windows:

venv\Scripts\activate

Install dependencies

pip install -r requirements.txt

Generate synthetic datasets

python generate_data.py

Run Part A scripts

python scripts/part_a_audit.py

python scripts/clean_subscribers.py

python scripts/clean_recharges.py

python scripts/create_database.py

Run Part B scripts

python scripts/create_features.py

python scripts/logistic_regression_model.py

python scripts/random_forest_model.py

python scripts/generate_test_scores.py

Run Part C scripts

python scripts/kmeans_silhouette.py

python scripts/create_segments.py

python scripts/revenue_models.py

python scripts/revenue_at_risk.py

Run Part D scripts

python scripts/call_llm.py

python scripts/prompt_classifier.py

python scripts/ticket_validation.py

python scripts/chroma_load.py

python scripts/policy_assistant.py

python scripts/retention_briefs.py

Part A – Data Foundation
Data Audit

Subscribers:

Total Rows: 2415
Exact Duplicates: 15
Missing Ages: 99
Missing Payment Modes: 116

Recharges:

Total Rows: 13055
Exact Duplicates: 60
Data Cleaning

Final city counts:

Mumbai: 524
Delhi: 436
Chennai: 391
Bengaluru: 386
Hyderabad: 262
Pune: 245
Kolkata: 156

Auto Renew:

No: 1355
Yes: 1045

Recharge Status:

Success: 11442
Failed: 1422
Pending: 121

Total Successful Recharge Revenue:

INR 6,457,573
Database

Created:

data/tataplay.db

SQL Queries

Implemented:

Revenue by Plan
Never Recharged Subscribers
Ranking within Cities
Running Total for TP00010
Part B – Churn Prediction
Feature Engineering

Created:

n_success_6m
n_failed_6m
recency_days
Data Split
Train: 1440
Validation: 480
Test: 480
Leakage Analysis

With Leakage:

Accuracy: 0.992
F1 Score: 0.980

Without Leakage:

Accuracy: 0.840
F1 Score: 0.446
Models

Majority Baseline:

Accuracy: 0.785
F1 Score: 0.000

Logistic Regression:

Accuracy: 0.838
F1 Score: 0.552

Random Forest:

Accuracy: 0.833
F1 Score: 0.512
Cross Validation

Best Parameter:

C = 0.1

Best Cross Validation F1:

0.513
Threshold Optimization
Best Threshold: 0.20
Best Cost: 55,800
Outputs

outputs/churn_model.joblib

outputs/test_scores.csv

Part C – Segments and Revenue Intelligence
Customer Segmentation

Best K:

2

Silhouette Score:

0.420

Segments:

Premium_Engaged
Casual_Users
Revenue Prediction

Linear Regression:

MAE: 20.08
R²: 0.993

Ridge Regression:

MAE: 20.05
R²: 0.993

Lasso Regression:

MAE: 20.08
R²: 0.993

Selected Model:

Ridge Regression
Revenue At Risk

Generated:

outputs/segments.csv

outputs/retention_priority.csv

Part D – Support Copilot
Ticket Classification

Accuracy:

0.967

Categories:

billing
signal
plan_change
cancellation
Validated Extraction

Implemented:

TicketRecord Pydantic model
Category validation
Urgency validation
Retry logic
Manual Review workflow
Policy Assistant

Implemented:

Chunk Size: 400
Overlap: 60
ChromaDB storage
Retrieval
Grounded policy answers
Retention Briefs

Generated retention recommendations for high-priority subscribers using policy-grounded retrieval.

Outputs

outputs/ticket_classification.csv

outputs/ticket_extractions.jsonl

outputs/rag_eval.csv

outputs/retention_briefs.jsonl

Limitations and Next Steps
Limitations

Synthetic datasets are used and may not fully represent real subscriber behavior.

Churn modeling uses only a single observation period and one churn evaluation window.

The project relies on a deterministic mock language model instead of a production-grade LLM.

Revenue-at-risk prioritization is based on historical outcomes that would not be known in future production scenarios.

Some retrieval decisions depend on a small similarity margin between retrieved chunks.

Next Steps
Replace synthetic datasets with real Tata Play subscriber data.

Train models using multiple historical periods.

Integrate a real hosted LLM.

Improve retrieval quality using hybrid search and reranking strategies.

Deploy the support copilot as a production web application with monitoring and user feedback.
