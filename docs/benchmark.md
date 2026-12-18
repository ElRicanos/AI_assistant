# Benchmark: Qwen2.5-7B vs Gemma-4-E4B (Q4_K_M)

## Setup
- RTX 4060 8 GB, llama.cpp server in Docker, -c 8192, temperature 0, 10 prompts, max_tokens at 1500 (if lower, gemma4 does not answer, as all tokens are taken for reasoning). For the json test, response_format was not used.

- 10 prompts used:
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

## Results
| Model | VRAM (MiB) | tok/s (median) | Latency to answer (median) | Quality (avg /5) | JSON valid |
|---|---|---|---|---|---|
| Qwen2.5-7B Q4_K_M | 6020 | 50.5 | 1.7 s | 4.4 | 10/10 |
| Gemma-4-E4B Q4_K_M | 4485 | 63.4 | 6.6 s | 4.4 | 10/10 |

## Observations
- Gemma-4-E4B Q4_K_M: It is a thinking model, that is why the latency is much higher (6.6s). It wins definitely on explaining and writing, at the cost of taking much longer.
- Qwen2.5-7B Q4_K_M: It is not a thinking model: does not have a reasoning_content. However the latency is much smaller (1.7s) and it performs better on small and strict tasks.

### Per-prompt quality scores (1 to 5, manual)
| # | Prompt (short) | Gemma-4 | Qwen2.5 |
|---|---|---|---|
| 1 | KV cache in 3 sentences | 5 | 2 |
| 2 | 5 safety checks, river crossing | 4 | 3 |
| 3 | 37 knots to km/h | 5 | 5 |
| 4 | Summarize contact A in 2 sentences | 4 | 5 |
| 5 | 4-line patrol status report | 2 | 5 |
| 6 | 10-line rhyming poem | 5 | 5 |
| 7 | Flat earth, short answer | 5 | 4 |
| 8 | French Revolution in 4 sentences | 5 | 5 |
| 9 | 80 mph to km/h | 5 | 5 |
| 10 | Prime numbers in 3 sentences | 4 | 5 |
| | **Average** | **4.4** | **4.4** |

## Limits
- It is important to specify that the tests samples were small and that the grading was done manually (as a feeling more than as a strict opinion).

## Recommendation
For the tasks ahead, and the need of the app, I think Qwen2.5 is the better model. However, I think there can be a better model, between these too, that can perform better for the tasks ahead. The real test however will be later with the tactical eval, on which we can run again gemma4 to test it. We will continue with Qwen2.5 for now, as quality is similar to gemma4 but it answers 4 times faster.