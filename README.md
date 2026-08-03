# Phase 1.3 — Messages API Deep Dive

Building on phase 1.2: the three message roles, real multi-turn conversation history, and controlling generation with max_tokens, temperature, and stop sequences.

## What this covers
- The three roles — `system`, `user`, `assistant` — and why `system` is a separate top-level parameter, not part of `messages`
- The API is stateless: multi-turn "memory" is just resending the full message history on every call
- `max_tokens` — a hard ceiling on the response, not the input; truncation shows up as `stop_reason == "max_tokens"`, not an error
- `temperature` — when to use `0` (structured/factual) vs higher values (creative)
- Stop sequences — exact literal strings that halt generation, and why they need a system prompt override to actually demo against an instruction-tuned model
- Common bugs hit while building this (typos, wrong parameter names, appending fake assistant turns)

## Project structure
.
├── main.py                    # interactive multi-turn chat loop
├── stop_sequence_demo.py       # side-by-side demo: with vs. without stop_sequences
├── requirements.txt
├── src/
│   └── client.py               # builds and returns an authenticated Anthropic client


