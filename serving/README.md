# Serving: local LLM with llama.cpp

## Hardware and limits
RTX 4060 8 GB VRAM, 16 GB RAM.
=> Limits: VRAM of 8GB is quite low, I am limited to 8B param models and Q4 (maybe Q5). this does not fill the whole memory available, but add KV cache and maybe dynamic UI on top of it and that's enough.

## Model choice
| Model | Q4_K_M size | License | Max context | Tools |
|---|---|---|---|---|
| Qwen2.5-7B-Instruct | 3.99GB | Apache-2.0 | 128k | yes |
| Gemma-4-E4B-it | 4.98 GB | Apache-2.0 | 128k | yes |

Note: for the Qwen model, 3.99GB is the size of the first gguf (part 1 of 2) which is the one I used in the step0. If you add the second part, it is around 4.6GB.

## Quantization Trade-Off
Quantization allow me to install and run a small model on my machine, which has a decent domestic GPU. The model is smaller and faster, but looses accuracy.

## Memory: why it fits
weights = params x bits / 8 -> with Q4: 4.6GB, with Q8: 8.1GB
KV cache = ~56 KiB per token for Qwen2.5-7B -> total VRAM used: 5.7 GB at -c 2048, 6.5 GB at -c 16384. Default mode (without setting context size) is 7.2GB, that is why I always set up -c.

Decision, based on the needs (let's say 80 contacts using each 100 tokens, plus the answer), is to stay at -c 8192 (see below for start command)

## How to start it
docker compose up llm containing command block:
    command: ["-m", "/models/qwen2.5-7b-instruct-q4_k_m-00001-of-00002.gguf",
              "--host", "0.0.0.0",
              "--port", "8080", "--jinja", "-ngl", "99", -c, "8192"]

## How to call it
Small python call to get the tokens per second used with a small request to the LLM:

                #####################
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
                #####################