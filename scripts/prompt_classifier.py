import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)
import pandas as pd
import mock_llm
from call_llm import call_llm

mock_llm.reset()

tickets = pd.read_csv(
    "data/raw/tickets.csv"
)

sample_ticket = tickets.iloc[0]["text"]

# Prompt 1: Zero-shot
prompt1 = [
    {
        "role": "system",
        "content": (
            "TICKET CLASSIFIER\n"
            "Return only the label."
        )
    },
    {
        "role": "user",
        "content": sample_ticket
    }
]

# Prompt 2: Reasoning
prompt2 = [
    {
        "role": "system",
        "content": (
            "TICKET CLASSIFIER\n"
            "Explain your reasoning before the label."
        )
    },
    {
        "role": "user",
        "content": sample_ticket
    }
]

# Prompt 3: Few-shot
prompt3 = [
    {
        "role": "system",
        "content": """
TICKET CLASSIFIER

Ticket: Money deducted after recharge
Label: billing

Ticket: No signal on TV
Label: signal

Ticket: Please cancel my account
Label: cancellation

Return only the label.
"""
    },
    {
        "role": "user",
        "content": sample_ticket
    }
]

print("ZERO SHOT")
print(call_llm(prompt1))

print("\nREASONING")
print(call_llm(prompt2))

print("\nFEW SHOT")
print(call_llm(prompt3))