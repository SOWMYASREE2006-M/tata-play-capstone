import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

import mock_llm
import time

def call_llm(messages,
             model="mock-model",
             max_tokens=300):

    payload = {
        "model": model,
        "messages": messages,
        "max_tokens": max_tokens
    }

    headers = {
        "Authorization": "Bearer demo-key",
        "Content-Type": "application/json"
    }

    retries = 0

    while retries <= 2:

        resp = mock_llm.post(
            mock_llm.URL,
            headers=headers,
            json=payload
        )

        if resp.status_code == 200:

            data = resp.json()

            content = (
                data["choices"][0]
                ["message"]["content"]
            )

            finish = (
                data["choices"][0]
                ["finish_reason"]
            )

            if finish == "length":
                print(
                    "WARNING: response truncated"
                )

            return content

        elif resp.status_code == 429:

            retries += 1

            print(
                f"Retry {retries} after rate limit"
            )

            time.sleep(0.1)

            continue

        elif resp.status_code == 400:
            raise Exception(
                "400 Bad Request"
            )

        elif resp.status_code == 401:
            raise Exception(
                "401 Unauthorized"
            )

        elif resp.status_code == 404:
            raise Exception(
                "404 Not Found"
            )

        raise Exception(
            f"Unexpected: {resp.status_code}"
        )

    raise Exception(
        "Too many retries"
    )


if __name__ == "__main__":

    result = call_llm(
        [
            {
                "role": "system",
                "content": "You are helpful"
            },
            {
                "role": "user",
                "content": "Hello"
            }
        ]
    )

    print(result)
    