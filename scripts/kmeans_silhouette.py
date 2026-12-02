import pandas as pd

from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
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

for k in range(2, 9):

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(X_scaled)

    score = silhouette_score(
        X_scaled,
        labels
    )

    print(
        f"K = {k} | "
        f"Silhouette = {score:.3f}"
    )