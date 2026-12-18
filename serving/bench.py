import sys, time, statistics, requests

# Server URL
URL = "http://localhost:8081/v1/chat/completions"

PROMPTS = [
    "Explain in 3 sentences what a KV cache is.",
    "List 5 safety checks before a night river crossing.",
    "Convert 37 knots to km/h and show the calculation.",
    "Summarize in 2 sentences: Contact A moved north at 12 knots, then stopped at 14:05.",
    "Write a 4-line status report for a patrol that is 20 minutes late.",
    "Write a 10 lines poem, ends needs to rhyme and make sense",
    "What would you say to a person believing the earth is flat? short answer.",
    "Explain in 4 sentences the French Revolution",
    "Convert 80 miles per hour in km per hour",
    "Explain in 3 sentences what are prime numbers"
]

def run_one(prompt):
    body = {
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0,      # same answer each run, so runs are comparable
        "max_tokens": 1500,     # cap the length so runs are comparable
    }
    t0 = time.perf_counter()
    r = requests.post(URL, json=body, timeout=300)
    seconds = time.perf_counter() - t0
    data = r.json()
    print(data["choices"][0]["message"].keys(), data["choices"][0]["finish_reason"])
    tokens = data["usage"]["completion_tokens"]
    answer = data["choices"][0]["message"]["content"]
    tps = tokens / seconds
    return tps, seconds, answer

if __name__ == "__main__":
    label = sys.argv[1] #which model is used
    run_one("warm_up") #first run is always slower (loads cache), so we ignore it
    results = [run_one(p) for p in PROMPTS]
    tps_list = [r[0] for r in results]
    sec_list = [r[1] for r in results]
    print(f"{label}: median {statistics.median(tps_list):.1f} tok/s, "
          f"median latency {statistics.median(sec_list):.1f} s")
    # Save answers so we can judge quality by hand later.
    with open(f"answers_{label}.txt", "w", encoding="utf-8") as f:
        for p, r in zip(PROMPTS, results):
            f.write(f"### {p}\n{r[2]}\n\n")

