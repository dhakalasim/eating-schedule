# eating-schedule
A weekly eating schedule (morning, lunch, snacks, dinner — Sunday to Saturday), with meal suggestions you can view and edit.

## Stack
- **Frontend**: React (Vite)
- **Backend**: Python (FastAPI)
- **Database**: PostgreSQL
- **Deployment**: local via Docker Compose for now — AWS deployment is a planned follow-up, not yet implemented.

## Running locally
```
docker compose up --build
```
- App: http://localhost:5173
- API: http://localhost:8000/api/schedule

The database is seeded automatically on first startup with a full week of meal times and suggestions. Click any cell in the table to edit its time or notes.

`schedule.md` is the original static reference version of the schedule.

