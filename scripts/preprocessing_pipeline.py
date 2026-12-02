import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import OneHotEncoder

df = pd.read_csv("data/clean/model_data.csv")

df = df.drop(
    columns=[
        "subscriber_id",
        "closure_request_logged",
        "next_cycle_recharge_inr"
    ]
)

X = df.drop(columns=["churned"])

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

X_transformed = preprocessor.fit_transform(X)

print("Original Columns:", len(X.columns))

print("Transformed Shape:")
print(X_transformed.shape)

print("\nMedian Age Used:")
print(
    df["age"].median()
)