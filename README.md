# genai-journey

## Setup

1. Install [uv](https://docs.astral.sh/uv/), then run `uv sync`.
2. Copy `.env.example` to `.env` and add free API keys from
   [Google AI Studio](https://aistudio.google.com/apikey) and
   [Groq](https://console.groq.com/keys). `.env` is git-ignored; never commit it.
3. Say hello to both models:

   ```
   uv run python -m genai_journey.hello_llm
   uv run python -m genai_journey.hello_llm "Your own prompt"
   ```

## Database

`docker compose up -d` starts Postgres with pgvector on `localhost:5433`.
