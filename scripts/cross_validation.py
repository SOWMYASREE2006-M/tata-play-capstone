import pandas as pd

from sklearn.model_selection import (
    train_test_split,
    GridSearchCV,
    StratifiedKFold
)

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

X_temp, X_test, y_temp, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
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

pipeline = Pipeline([
    ("prep", preprocessor),
    ("lr", LogisticRegression(max_iter=1000))
])

param_grid = {
    "lr__C": [0.01, 0.1, 1, 10, 100]
}

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

grid = GridSearchCV(
    pipeline,
    param_grid,
    cv=cv,
    scoring="f1"
)

grid.fit(X_temp, y_temp)

print("Best C:", grid.best_params_)

print("Best F1:",
      round(grid.best_score_, 3))