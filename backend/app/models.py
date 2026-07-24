from sqlalchemy import String, Time, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class MealEntry(Base):
    __tablename__ = "meal_entries"
    __table_args__ = (UniqueConstraint("day_of_week", "meal_type", name="uq_day_meal"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    day_of_week: Mapped[str] = mapped_column(String(9))
    meal_type: Mapped[str] = mapped_column(String(10))
    time: Mapped[str] = mapped_column(Time)
    notes: Mapped[str | None] = mapped_column(String(255), nullable=True)
