import pandas as pd

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

df = pd.read_csv(
    "data/clean/model_data.csv"
)

X = df[
    [
        "tenure_months",
        "monthly_recharge_inr",
        "hours_watched_per_week"
    ]
]

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

kmeans = KMeans(
    n_clusters=2,
    random_state=42,
    n_init=10
)

df["segment"] = kmeans.fit_predict(
    X_scaled
)
segment_names = {
    0: "Premium_Engaged",
    1: "Casual_Users"
}

df["segment_name"] = df["segment"].map(
    segment_names
)

print(
    df.groupby("segment")[
        [
            "tenure_months",
            "monthly_recharge_inr",
            "hours_watched_per_week"
        ]
    ].mean()
)

print("\nSegment Counts:")

print(
    df["segment"]
    .value_counts()
)

df.to_csv(
    "data/clean/segments.csv",
    index=False
)

print("\nSaved segments.csv")