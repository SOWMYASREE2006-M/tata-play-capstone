import pandas as pd

subs = pd.read_csv("data/clean/subscribers.csv")
rech = pd.read_csv("data/clean/recharges.csv")

rech["recharge_date"] = pd.to_datetime(
    rech["recharge_date"]
)

reference_date = pd.Timestamp("2026-03-31")

# successful recharges
success = (
    rech[rech["status"] == "success"]
    .groupby("subscriber_id")
    .size()
    .reset_index(name="n_success_6m")
)

# failed recharges
failed = (
    rech[rech["status"] == "failed"]
    .groupby("subscriber_id")
    .size()
    .reset_index(name="n_failed_6m")
)

# recency
last_recharge = (
    rech[rech["status"] == "success"]
    .groupby("subscriber_id")["recharge_date"]
    .max()
    .reset_index()
)

last_recharge["recency_days"] = (
    reference_date -
    last_recharge["recharge_date"]
).dt.days

features = subs.merge(
    success,
    on="subscriber_id",
    how="left"
)

features = features.merge(
    failed,
    on="subscriber_id",
    how="left"
)

features = features.merge(
    last_recharge[
        ["subscriber_id", "recency_days"]
    ],
    on="subscriber_id",
    how="left"
)

features["n_success_6m"] = (
    features["n_success_6m"]
    .fillna(0)
)

features["n_failed_6m"] = (
    features["n_failed_6m"]
    .fillna(0)
)

print(features[
    [
        "subscriber_id",
        "n_success_6m",
        "n_failed_6m",
        "recency_days"
    ]
].head())

print("\nMissing Recency:")
print(
    features["recency_days"]
    .isna()
    .sum()
)

features.to_csv(
    "data/clean/model_data.csv",
    index=False
)

print("\nSaved model_data.csv")