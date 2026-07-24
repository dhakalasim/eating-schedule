from datetime import time

from pydantic import BaseModel, ConfigDict


class MealEntryOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    day_of_week: str
    meal_type: str
    time: time
    notes: str | None = None


class MealEntryUpdate(BaseModel):
    time: time
    notes: str | None = None
