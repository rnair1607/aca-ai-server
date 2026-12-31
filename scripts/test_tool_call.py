import json, httpx, sys
from aca_ai import config

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_price",
            "description": "Get current price for ticker",
            "parameters": {
                "type": "object",
                "properties": {"ticker": {"type": "string"}},
                "required": ["ticker"],
            },
        },
    }
]


def post(messages):
    body = {
        "model": sys.argv[1],
        "messages": messages,
        "tools": TOOLS,
        "chat_template_kwargs": {"enable_thinking": False},
    }
    r = httpx.post(
        f"{config.LLM_BASE_URL}/chat/completions",
        json=body,
        headers={"Authorization": f"Bearer {config.LLM_API_KEY}"},
        timeout=config.LLM_TIMEOUT,
    )
    r.raise_for_status()
    d = r.json()["choices"][0]
    return d


msgs = [{"role": "user", "content": "What is the price of AAPL?"}]
first = post(msgs)

print(first["finish_reason"], first["message"].get("tool_calls"))
call = first["message"]["tool_calls"][0]
msgs.append(first["message"])
msgs.append(
    {
        "role": "tool",
        "tool_call_id": call["id"],
        "content": json.dumps({"price": 123.45}),
    }
)
print(post(msgs)["message"]["content"])
