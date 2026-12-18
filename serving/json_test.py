import sys, json, requests

URL = "http://localhost:8081/v1/chat/completions"

# One fixed task: extract a contact from a sentence as JSON.
SENTENCES = [
    "Contact ALPHA-1, a vessel, was seen at 43.30 N, 5.37 E moving at 12 knots.",
    "Bravo-7 is a helicopter at 43.5 N, 5.1 E, speed 90 knots, heading 270.",
    "Charlie-3, a truck, reported at 43.10 N, 5.60 E, speed 35 knots.",
    "Delta-9 is a small boat located at 43.25 N, 5.45 E; its speed is unknown.",
    "Echo-2, a drone, was seen at 43.40 N, 5.20 E moving at 25 knots.",
    "Foxtrot-5 is a fishing vessel at 43.15 N, 5.50 E, drifting at 2 knots.",
    "An unidentified aircraft was detected at 43.60 N, 5.00 E at 300 knots.",
    "Golf-8, a patrol vehicle, is at 43.22 N, 5.33 E.",
    "Hotel-4 is a ferry heading 090 at 18 knots, last position 43.05 N, 5.70 E.",
    "Contact India-6 (type: tank) is at 43.35 N, 5.15 E and stationary."
]

INSTRUCTION = ('Reply ONLY with JSON like {"name": str, "kind": str, "lat": float, '
               '"lon": float, "speed_kn": float or null}. No other text.')

def is_valid(text):
    try:
        d = json.loads(text)
    except json.JSONDecodeError:
        return False # not even JSON (e.g. extra words or ``` fences)
    if "lat" not in d:
        return False
    return True

ok = 0
for s in SENTENCES:
    body = {"messages": [{"role": "system", "content": INSTRUCTION},
                         {"role": "user", "content": s}],
            "temperature": 0, "max_tokens": 150}
    text = requests.post(URL, json=body, timeout=300).json()["choices"][0]["message"]["content"]
    good = is_valid(text)
    ok += good
    print(good, text[:80].replace("\n", " "))
print(f"{sys.argv[1]}: {ok}/{len(SENTENCES)} valid")