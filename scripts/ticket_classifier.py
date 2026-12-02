import pandas as pd

from sklearn.model_selection import train_test_split

from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.linear_model import LogisticRegression

from sklearn.pipeline import Pipeline

from sklearn.metrics import (
    accuracy_score,
    classification_report
)

tickets = pd.read_csv(
    "data/raw/tickets.csv"
)

X = tickets["text"]
y = tickets["true_category"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

model = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            stop_words="english"
        )
    ),
    (
        "clf",
        LogisticRegression(
            max_iter=1000
        )
    )
])

model.fit(X_train, y_train)

pred = model.predict(X_test)
results = pd.DataFrame({
    "ticket_text": X_test,
    "true_category": y_test,
    "predicted_category": pred
})

results.to_csv(
    "ticket_classification.csv",
    index=False
)

print(
    "Accuracy:",
    round(
        accuracy_score(
            y_test,
            pred
        ),
        3
    )
)

print("\nClassification Report\n")

print(
    classification_report(
        y_test,
        pred
    )
)