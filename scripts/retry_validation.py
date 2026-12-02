from pydantic import (
    BaseModel,
    Field,
    ValidationError
)

from typing import (
    Optional,
    Literal
)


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


records = [
    {
        "subscriber_id": "TP001",
        "category": "billing",
        "urgency": 3,
        "wants_refund": True
    },
    {
        "subscriber_id": "TP002",
        "category": "refund",
        "urgency": 9,
        "wants_refund": True
    }
]

valid = 0
manual_review = 0

for record in records:

    success = False

    for attempt in range(3):

        try:

            TicketRecord(**record)

            success = True

            valid += 1

            break

        except ValidationError:

            continue

    if not success:

        manual_review += 1

print(
    "Valid:",
    valid
)

print(
    "Manual Review:",
    manual_review
)