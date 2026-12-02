import pandas as pd

from sklearn.model_selection import train_test_split

from sklearn.dummy import DummyClassifier

from sklearn.metrics import accuracy_score
from sklearn.metrics import f1_score

df = pd.read_csv("data/clean/model_data.csv")

df = df.drop(
    columns=[
        "subscriber_id",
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

baseline = DummyClassifier(
    strategy="most_frequent"
)

baseline.fit(X_temp, y_temp)

pred = baseline.predict(X_test)

print(
    "Baseline Accuracy:",
    round(
        accuracy_score(y_test, pred),
        3
    )
)

print(
    "Baseline F1:",
    round(
        f1_score(y_test, pred),
        3
    )
)