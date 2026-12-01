# Student Management System

## Local Setup & Run
1. Create and activate a virtual environment: `python -m venv .venv` and `.\.venv\Scripts\Activate.ps1`
2. Install dependencies: `pip install -r requirements.txt`
3. Run unit tests: `python -m unittest discover -s tests -v`
4. Start server: `flask --app app run --debug`

## Endpoints
- `GET /` — Browser UI
- `GET /students` — List all students
- `POST /students` — Create a student
- `PUT /students/<id>` — Update a student
- `DELETE /students/<id>` — Delete a student
- `GET /process?mode=sequential|threaded|asyncio` — Run four simulated backend jobs

## Status Line
Verified department release baseline with CRUD API and concurrency modes.
