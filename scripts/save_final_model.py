import pandas as pd
import joblib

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
            C=0.1,
            max_iter=1000
        )
    )
])

model.fit(X, y)

import os

save_path = os.path.join(
    os.getcwd(),
    "churn_model.joblib"
)

print("Saving to:")
print(save_path)
import os

print("Outputs Exists:")
print(os.path.exists("outputs"))

print("Outputs Absolute Path:")
print(os.path.abspath("outputs"))

joblib.dump(model, save_path)

print("Model Saved Successfully!")