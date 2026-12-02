import pandas as pd
import joblib

from sklearn.model_selection import train_test_split

df = pd.read_csv(
    "data/clean/model_data.csv"
)

ids = df["subscriber_id"]

df = df.drop(
    columns=[
        "closure_request_logged",
        "next_cycle_recharge_inr"
    ]
)

X = df.drop(columns=["churned"])
y = df["churned"]

X_temp, X_test, y_temp, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

ids_temp, ids_test = train_test_split(
    ids,
    test_size=0.20,
    random_state=42,
    stratify=y
)

model = joblib.load(
    "churn_model.joblib"
)

probs = model.predict_proba(X_test)[:, 1]

preds = (probs >= 0.20).astype(int)

scores = pd.DataFrame({
    "subscriber_id": ids_test.values,
    "actual_churn": y_test.values,
    "predicted_probability": probs,
    "prediction": preds
})

scores.to_csv(
    "test_scores.csv",
    index=False
)

print(scores.head())

print("\nRows Saved:")
print(len(scores))