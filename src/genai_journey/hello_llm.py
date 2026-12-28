"""Send one prompt to several LLM providers through the OpenAI-compatible API."""

import os
import sys
from dataclasses import dataclass

from dotenv import load_dotenv
from openai import OpenAI, OpenAIError


@dataclass(frozen=True)
class Provider:
    name: str
    base_url: str
    key_env: str
    model: str
    # Paid-tier USD per 1M tokens, used only for the estimate. Free tier costs $0.
    input_price: float
    output_price: float


# Prices checked 2026-12-28.
PROVIDERS = [
    Provider(
        "Gemini",
        "https://generativelanguage.googleapis.com/v1beta/openai/",
        "GEMINI_API_KEY",
        # The larger gemini-3.8-flash often returned 503 (overloaded) on 2026-12-28.
        "gemini-3.5-flash-lite",
        0.30,
        2.50,
    ),
    Provider(
        "Groq",
        "https://api.groq.com/openai/v1",
        "GROQ_API_KEY",
        "openai/gpt-oss-20b",
        0.17,
        0.36,
    ),
]


def estimate_cost(provider: Provider, input_tokens: int, output_tokens: int) -> float:
    return (
        input_tokens * provider.input_price + output_tokens * provider.output_price
    ) / 1_000_000


def ask(provider: Provider, api_key: str, prompt: str) -> None:
    client = OpenAI(api_key=api_key, base_url=provider.base_url, timeout=60)
    response = client.chat.completions.create(
        model=provider.model,
        messages=[{"role": "user", "content": prompt}],
    )
    print(response.choices[0].message.content)

    if response.usage:
        input_tokens = response.usage.prompt_tokens
        # total - input also counts thinking tokens, which are billed as output.
        output_tokens = response.usage.total_tokens - input_tokens
        cost = estimate_cost(provider, input_tokens, output_tokens)
        print(f"tokens: {input_tokens} in, {output_tokens} out")
        print(f"paid-tier estimate: ${cost:.6f}")


def main() -> int:
    # Windows consoles may not default to UTF-8, and replies can contain emoji.
    sys.stdout.reconfigure(encoding="utf-8")
    load_dotenv()
    prompt = " ".join(sys.argv[1:]) or "Say hello and explain what an LLM is in one sentence."

    failed = False
    for provider in PROVIDERS:
        print(f"\n=== {provider.name} ({provider.model}) ===")
        api_key = os.getenv(provider.key_env)
        if not api_key:
            print(f"Skipped: {provider.key_env} is not set in .env")
            failed = True
            continue
        try:
            ask(provider, api_key, prompt)
        except OpenAIError as error:
            print(f"Failed: {type(error).__name__}: {error}")
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
