
import os
import requests

account_id = os.environ["CF_ACCOUNT_ID"]
token = os.environ["CF_API_TOKEN"]

url = (
    f"https://api.cloudflare.com/client/v4/accounts/"
    f"{account_id}/ai/run/"
    "@cf/meta/llama-3.2-3b-instruct"
)

headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

data = {
    "messages": [
        {
            "role": "system",
            "content": "You write short original TikTok stories."
        },
        {
            "role": "user",
            "content": "Write a short 5-scene animated story about a lonely robot. Return the title, narration, and five scene descriptions."
        }
    ]
}

response = requests.post(
    url,
    headers=headers,
    json=data,
    timeout=120
)

response.raise_for_status()

result = response.json()

print(result["result"]["response"])
