from pydantic import BaseModel, Field, ValidationError
from typing import Optional, Literal

class TicketRecord(BaseModel):

    subscriber_id: Optional[str]

    category: Literal[
        "billing",
        "signal",
        "plan_change",
        "cancellation",
        "other"
    ]

    urgency: int = Field(
        ge=1,
        le=5
    )

    wants_refund: bool


examples = [
    {
        "subscriber_id": "TP00123",
        "category": "billing",
        "urgency": 3,
        "wants_refund": True
    },
    {
        "subscriber_id": "TP00124",
        "category": "signal",
        "urgency": 9,
        "wants_refund": False
    },
    {
        "subscriber_id": "TP00125",
        "category": "refund",
        "urgency": 2,
        "wants_refund": "yes"
    }
]

valid_first = 0
manual_review = 0

for i, item in enumerate(examples, start=1):

    try:
        TicketRecord(**item)

        print(
            f"Record {i}: VALID"
        )

        valid_first += 1

    except ValidationError as e:

        print(
            f"Record {i}: FAILED"
        )

        print(e)

        manual_review += 1

print("\nSummary")
print(
    f"Valid First Time: {valid_first}"
)

print(
    f"Manual Review: {manual_review}"
)