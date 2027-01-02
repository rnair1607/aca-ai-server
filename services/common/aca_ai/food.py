"""Food photo -> items + estimated grams. Macros come later from the nutrition DB (D17/D18)."""

from pathlib import Path

from . import images
from . import llm
from . import schemas

PROMPT_VERSION = "1.0"
SYSTEM = (
    "You identify food in photos for a nutrition log. "
    "List each food or drink item, including visible sauces and oils. "
    "est_grams is the estimated weight of the portion shown. "
    "confidence is how sure you are about the item and its weight. "
    "cooking_method is how it was prepared; use unknown if you cannot tell. "
    "Never output calories or macros. "
    "If the photo contains no food or drink, return an empty items list. "
    "notes is one short sentence."
)
PROMPT = "Identify the food items in this photo and estimate their grams."

RESPONSE_FORMAT = {
    "type": "json_schema",
    "json_schema": {
        "name": "food_result",
        "strict": True,
        "schema": schemas.FoodResult.model_json_schema(),
    },
}


def parse(reply: llm.Reply):
    return schemas.FoodResult.model_validate_json(reply.content)


def identify(path: str | Path, **kw) -> llm.Reply:
    url = images.to_data_url(images.prepare(path))
    return llm.vision(
        PROMPT,
        url,
        system=SYSTEM,
        response_format=RESPONSE_FORMAT,
        temperature=0.1,
        max_tokens=1024,
        **kw,
    )
