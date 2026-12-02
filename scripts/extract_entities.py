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

    if match:
        return match.group()

    return None

tickets["extracted_subscriber_id"] = (
    tickets["text"]
    .apply(extract_subscriber_id)
)

print(
    tickets[
        [
            "ticket_id",
            "extracted_subscriber_id",
            "true_category"
        ]
    ].head(10)
)

print(
    "\nSubscriber IDs Extracted:"
)

print(
    tickets[
        "extracted_subscriber_id"
    ].notna().sum()
)