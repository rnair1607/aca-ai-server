"""CLI: `aca food img1.jpg img2.jpg --save`"""

import argparse
import json
import time
from datetime import datetime, timezone
from pydantic import ValidationError

from . import food
from . import config


def _fmt(t: dict) -> str:
    if not t:
        return ""
    return (
        f"prefill {t.get('prompt_per_second', 0):.0f} tok/s | gen {t.get('predicted_per_second', 0):.0f} tok/s"
        f" | {t.get('prompt_ms', 0) + t.get('predicted_ms', 0):.0f} ms"
    )


def cmd_food(a):
    out = config.DATA_DIR / "evals" / "food" / "runs.jsonl"
    ok = 0
    for p in a.images:
        t0 = time.time()
        r = food.identify(p)
        try:
            result, error = food.parse(r), None
        except ValidationError as e:
            result, error = None, str(e)
        ok += error is None
        print(f"== {p}  ({time.time() - t0:.1f}s)\n-- {_fmt(r.timings)}")
        print(
            f"Result: {result.model_dump_json(indent=2)}\n"
            if error is None
            else f"Error: {error}\nReply: {r.content}\n"
        )
        if a.save:
            out.parent.mkdir(parents=True, exist_ok=True)
            with out.open("a") as f:
                f.write(
                    json.dumps(
                        {
                            "prompt_version": food.PROMPT_VERSION,
                            "valid": error is None,
                            "result": result.model_dump() if result else None,
                            "ts": datetime.now(timezone.utc).isoformat(),
                            "image": str(p),
                            "reply": r.content,
                            "timings": r.timings,
                            "usage": r.usage,
                        }
                    )
                    + "\n"
                )
    print(f"{ok}/{len(a.images)} valid")
    if a.save:
        print(f"saved -> {out}")


def main():

    ap = argparse.ArgumentParser(prog="aca")
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("food", help="identify food items + grams from photos")
    f.add_argument("images", nargs="+")
    f.add_argument(
        "--save",
        action="store_true",
        help="append results to $DATA_DIR/evals/food/runs.jsonl",
    )
    f.set_defaults(func=cmd_food)
    a = ap.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
