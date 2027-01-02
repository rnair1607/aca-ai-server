from typing import Literal
from pydantic import BaseModel, ConfigDict, Field

CookingMethod = Literal[
    "raw",
    "boiled",
    "steamed",
    "baked",
    "roasted",
    "grilled",
    "fried",
    "sauteed",
    "unknown",
]


class FoodItem(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str = Field(min_length=1)
    est_grams: int = Field(ge=1, le=1_000)
    confidence: Literal["low", "medium", "high"]
    cooking_method: CookingMethod


class FoodResult(BaseModel):
    model_config = ConfigDict(extra="forbid")
    items: list[FoodItem]
    notes: str
