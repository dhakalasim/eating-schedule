from datetime import time

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import MealEntry

DAYS = [
    "Sunday",
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
]
MEAL_TYPES = ["morning", "lunch", "snacks", "dinner"]

# (time, notes) per day/meal. Weekends start ~30-60min later than weekdays.
# Meals are varied across the week so nothing repeats day to day.
DEFAULT_MENU: dict[str, dict[str, tuple[time, str]]] = {
    "Sunday": {
        "morning": (time(7, 30), "Veggie masala omelette, whole wheat toast, orange juice"),
        "lunch": (time(12, 30), "Grilled lemon-herb chicken, quinoa pilaf, roasted vegetables"),
        "snacks": (time(16, 0), "Greek yogurt with honey and mixed berries"),
        "dinner": (time(19, 30), "Baked salmon, garlic mashed sweet potato, steamed broccoli"),
    },
    "Monday": {
        "morning": (time(7, 0), "Oatmeal with banana, chia seeds, and almond butter"),
        "lunch": (time(12, 0), "Turkey and avocado wrap with a side salad"),
        "snacks": (time(15, 30), "Hummus with carrot and cucumber sticks"),
        "dinner": (time(19, 0), "Tofu and vegetable stir-fry over brown rice"),
    },
    "Tuesday": {
        "morning": (time(7, 0), "Greek yogurt parfait with granola and mixed berries"),
        "lunch": (time(12, 0), "Lentil soup with whole grain bread"),
        "snacks": (time(15, 30), "Apple slices with peanut butter"),
        "dinner": (time(19, 0), "Grilled chicken fajitas with peppers and onions"),
    },
    "Wednesday": {
        "morning": (time(7, 0), "Scrambled eggs with spinach and whole wheat toast"),
        "lunch": (time(12, 0), "Quinoa Buddha bowl with chickpeas and tahini dressing"),
        "snacks": (time(15, 30), "Mixed nuts and a piece of fruit"),
        "dinner": (time(19, 0), "Baked cod, roasted asparagus, wild rice"),
    },
    "Thursday": {
        "morning": (time(7, 0), "Spinach-banana smoothie bowl with flaxseed"),
        "lunch": (time(12, 0), "Grilled veggie and hummus sandwich"),
        "snacks": (time(15, 30), "Cottage cheese with pineapple"),
        "dinner": (time(19, 0), "Turkey chili topped with Greek yogurt"),
    },
    "Friday": {
        "morning": (time(7, 0), "Whole grain pancakes with fresh berries"),
        "lunch": (time(12, 0), "Mediterranean chickpea salad with feta"),
        "snacks": (time(15, 30), "Trail mix (nuts, seeds, dried fruit)"),
        "dinner": (time(19, 0), "Homemade veggie pizza on whole wheat crust"),
    },
    "Saturday": {
        "morning": (time(8, 0), "Avocado toast with poached eggs"),
        "lunch": (time(13, 0), "Grilled shrimp tacos with cabbage slaw"),
        "snacks": (time(16, 0), "Fruit salad with a squeeze of lime"),
        "dinner": (time(19, 30), "Beef and vegetable stir-fry over noodles"),
    },
}


def seed_if_empty(db: Session) -> None:
    existing = db.execute(select(MealEntry.id).limit(1)).first()
    if existing is not None:
        return

    for day in DAYS:
        for meal_type in MEAL_TYPES:
            entry_time, notes = DEFAULT_MENU[day][meal_type]
            db.add(
                MealEntry(
                    day_of_week=day,
                    meal_type=meal_type,
                    time=entry_time,
                    notes=notes,
                )
            )
    db.commit()


def get_all_entries(db: Session) -> list[MealEntry]:
    return list(db.execute(select(MealEntry)).scalars().all())


def get_entry(db: Session, day: str, meal_type: str) -> MealEntry | None:
    return db.execute(
        select(MealEntry).where(
            MealEntry.day_of_week == day, MealEntry.meal_type == meal_type
        )
    ).scalar_one_or_none()


def update_entry(
    db: Session, entry: MealEntry, new_time: time, notes: str | None
) -> MealEntry:
    entry.time = new_time
    entry.notes = notes
    db.commit()
    db.refresh(entry)
    return entry
