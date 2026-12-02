import pandas as pd
import json
import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from call_llm import call_llm

df = pd.read_csv(
    "retention_priority.csv"
)

# Top 15 highest risk subscribers
top15 = df.head(15)
output_file = open(
    "outputs/retention_briefs.jsonl",
    "w",
    encoding="utf-8"
)

for _, row in top15.iterrows():

    if row["revenue_at_risk"] >= 1000:
        risk_band = "High"
    elif row["revenue_at_risk"] >= 500:
        risk_band = "Medium"
    else:
        risk_band = "Low"

    policy_context = ""

    for file in [
        "data/policies/retention_offers_policy.txt"
    ]:
        with open(
            file,
            "r",
            encoding="utf-8"
        ) as f:
            policy_context += (
                f"[{os.path.basename(file)}]\n"
                + f.read()
                + "\n"
            )

    prompt = f"""
subscriber_id: {row['subscriber_id']}
risk_band: {risk_band}
tenure_months: {int(row['tenure_months'])}
failed_recharges_6m: {int(row['n_failed_6m'])}

POLICY CONTEXT:
{policy_context}
"""

    result = call_llm([
        {
            "role": "system",
            "content": "RETENTION BRIEF"
        },
        {
            "role": "user",
            "content": prompt
        }
    ])

    print(result)

output_file.write(
    result + "\n"
)
output_file.close()

print(
    "\nSaved: outputs/retention_briefs.jsonl"
)
