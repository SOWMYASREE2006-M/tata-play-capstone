import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import OneHotEncoder

from sklearn.tree import DecisionTreeClassifier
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

# 1440 / 480 / 480 split
X_temp, X_test, y_temp, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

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
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler())
        ]),
        numeric_cols
    ),
    (
        "cat",
        Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore"))
        ]),
        categorical_cols
    )
])

for depth in range(1, 11):

    model = Pipeline([
        ("prep", preprocessor),
        (
            "tree",
            DecisionTreeClassifier(
                max_depth=depth,
                random_state=42
            )
        )
    ])

    model.fit(X_train, y_train)

    train_pred = model.predict(X_train)
    val_pred = model.predict(X_val)

    train_acc = accuracy_score(
        y_train,
        train_pred
    )

    val_f1 = f1_score(
        y_val,
        val_pred
    )

    print(
        f"Depth {depth} | "
        f"Train Accuracy {train_acc:.3f} | "
        f"Validation F1 {val_f1:.3f}"
    )