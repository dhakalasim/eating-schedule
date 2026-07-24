from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.schemas import MealEntryOut, MealEntryUpdate

router = APIRouter(prefix="/api")


@router.get("/schedule", response_model=list[MealEntryOut])
def read_schedule(db: Session = Depends(get_db)):
    return crud.get_all_entries(db)


@router.put("/schedule/{day}/{meal_type}", response_model=MealEntryOut)
def update_schedule_entry(
    day: str, meal_type: str, payload: MealEntryUpdate, db: Session = Depends(get_db)
):
    entry = crud.get_entry(db, day, meal_type)
    if entry is None:
        raise HTTPException(status_code=404, detail="Schedule entry not found")
    return crud.update_entry(db, entry, payload.time, payload.notes)
