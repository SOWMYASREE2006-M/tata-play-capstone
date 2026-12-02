import pandas as pd
import re

tickets = pd.read_csv(
    "data/raw/tickets.csv"
)

def extract_subscriber_id(text):

    match = re.search(
        r"TP\d+",
        str(text)
    )

    return match.group() if match else None


def extract_issue(text):

    text = str(text).lower()

    if any(word in text for word in [
        "cancel",
        "disconnect",
        "closing"
    ]):
        return "cancellation"

    if any(word in text for word in [
        "signal",
        "picture"
    ]):
        return "signal"

    if any(word in text for word in [
        "bill",
        "money",
        "recharge",
        "auto renew"
    ]):
        return "billing"

    return "plan_change"


tickets["subscriber_id_extracted"] = (
    tickets["text"]
    .apply(extract_subscriber_id)
)

tickets["issue_extracted"] = (
    tickets["text"]
    .apply(extract_issue)
)

print(
    tickets[
        [
            "ticket_id",
            "subscriber_id_extracted",
            "issue_extracted",
            "true_category"
        ]
    ]
    .head(20)
)

accuracy = (
    tickets["issue_extracted"]
    ==
    tickets["true_category"]
).mean()

print("\nRule Accuracy:")
print(round(accuracy, 3))
import json

with open(
    "outputs/ticket_extractions.jsonl",
    "w",
    encoding="utf-8"
) as f:

    for _, row in tickets.iterrows():

        record = {
            "ticket_id": row["ticket_id"],
            "subscriber_id": row["subscriber_id_extracted"],
            "category": row["issue_extracted"]
        }

        f.write(
            json.dumps(record)
            + "\n"
        )

print(
    "\nSaved: outputs/ticket_extractions.jsonl"
)