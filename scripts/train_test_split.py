import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("data/clean/model_data.csv")

X = df.drop(columns=["churned"])
y = df["churned"]

# Test set (20%)
X_temp, X_test, y_temp, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Validation set (25% of remaining 80%)
X_train, X_val, y_train, y_val = train_test_split(
    X_temp,
    y_temp,
    test_size=0.25,
    random_state=42,
    stratify=y_temp
)

print("Train Size:", len(X_train))
print("Validation Size:", len(X_val))
print("Test Size:", len(X_test))

print("\nChurners")

print("Train:", y_train.sum())
print("Validation:", y_val.sum())
print("Test:", y_test.sum())
