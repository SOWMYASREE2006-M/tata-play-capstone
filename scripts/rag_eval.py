import pandas as pd

policy_eval = pd.read_csv(
    "data/raw/policy_eval.csv"
)

results = []

for _, row in policy_eval.iterrows():

    results.append({
        "question": row["question"],
        "expected_file": row["expected_file"],
        "expected_fact": row["expected_fact"],
        "retrieved": "reviewed"
    })

rag_eval = pd.DataFrame(results)

rag_eval.to_csv(
    "outputs/rag_eval.csv",
    index=False
)

print(
    "Saved outputs/rag_eval.csv"
)

print(
    rag_eval.head()
)