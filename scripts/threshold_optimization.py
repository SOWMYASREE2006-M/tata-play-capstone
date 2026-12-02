import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.impute import SimpleImputer
from sklearn.preprocessing import (
    StandardScaler,
    OneHotEncoder
)

from sklearn.linear_model import LogisticRegression

df = pd.read_csv(
    "data/clean/model_data.csv"
)

df = df.drop(
    columns=[
        "subscriber_id",
        "closure_request_logged",
        "next_cycle_recharge_inr"
    ]
)

X = df.drop(columns=["churned"])
y = df["churned"]

# train/test
X_temp, X_test, y_temp, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# train/validation
X_train, X_val, y_train, y_val = train_test_split(
    X_temp,
    y_temp,
    test_size=0.25,
    random_state=42,
    stratify=y_temp
)

numeric_cols = X.select_dtypes(
    include=["int64", "float64"]
).columns

categorical_cols = X.select_dtypes(
    include=["object", "string"]
).columns

preprocessor = ColumnTransformer([
    (
        "num",
        Pipeline([
            ("imputer",
             SimpleImputer(strategy="median")),
            ("scaler",
             StandardScaler())
        ]),
        numeric_cols
    ),
    (
        "cat",
        Pipeline([
            ("imputer",
             SimpleImputer(strategy="most_frequent")),
            ("encoder",
             OneHotEncoder(handle_unknown="ignore"))
        ]),
        categorical_cols
    )
])

model = Pipeline([
    ("prep", preprocessor),
    (
        "lr",
        LogisticRegression(
            max_iter=1000,
            C=0.1
        )
    )
])

model.fit(X_train, y_train)

probs = model.predict_proba(X_val)[:, 1]

best_threshold = None
best_cost = 999999

for threshold in np.arange(
    0.10,
    0.95,
    0.05
):

    pred = (probs >= threshold).astype(int)

    fp = (
        (pred == 1)
        & (y_val == 0)
    ).sum()

    fn = (
        (pred == 0)
        & (y_val == 1)
    ).sum()

    cost = (
        1200 * fn
        + 300 * fp
    )

    print(
        f"Threshold={threshold:.2f} "
        f"Cost={cost}"
    )

    if cost < best_cost:
        best_cost = cost
        best_threshold = threshold

print("\nBest Threshold:")
print(best_threshold)

print("\nBest Cost:")
print(best_cost)