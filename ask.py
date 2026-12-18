import requests  # library for sending web requests

# 1. Where the server listens (same address as in curl)
URL = "http://localhost:8081/v1/chat/completions"

# 2. The request body: same JSON as request.json, now as a Python dict
payload = {
    "messages": [
        {"role": "user", "content": "Say Hello."}
    ]
}

# 3. Send it (json=payload converts the dict to JSON for us)
response = requests.post(URL, json=payload)

# 4. Turn the reply back into a Python dict
data = response.json()

# 5. Dig out the answer: choices -> first item -> message -> content
answer = data["choices"][0]["message"]["content"]
usage = data["timings"]["predicted_per_second"]
print(f"reply is:{answer}, consumption per second is: {usage}")
