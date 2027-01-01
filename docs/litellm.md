# LiteLLM router

Single OpenAI-compatible endpoint: `127.0.0.1:4000` (inside Docker: `http://litellm:4000/v1`).
Config: `services/litellm/config.yaml`.

| Alias        | llama-swap model | Use                              |
| ------------ | ---------------- | -------------------------------- |
| local-vl     | qwen-4b-vl       | food vision and health summaries |
| local-reason | qwen-9b          | nightly investing                |

## Env (.env, names only)

- `LITELLM_MASTER_KEY`: proxy admin key, used to create and delete keys (admin only)
- `LITELLM_API_KEY`: virtual key used by FastAPI, mapped to LLM_API_KEY in compose

## One-time setup

    CREATE DATABASE litellm;

## New virtual key

`POST /key/generate` with the master key, plus key_alias, models, max_budget and budget_duration

## Gotchas

- Thinking is on by default; send `chat_template_kwargs: {"enable_thinking": false}`.
- `DATABASE_URL` is overridden for this service because .env holds the API's postgresql+psycopg URL, which LiteLLM rejects.
