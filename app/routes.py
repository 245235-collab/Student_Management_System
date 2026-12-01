"""Flask routes for the Student Management System UI, CRUD API, and processing endpoint."""

from flask import Blueprint, jsonify, render_template, request

from app.concurrency import run_process_mode
from app.models import StudentStore
from app.services import (
    NotFoundError,
    ValidationError,
    create_student_record,
    delete_student_record,
    update_student_record,
)

bp = Blueprint("main", __name__)
store = StudentStore()


@bp.get("/")
def index():
    """Render the browser UI for managing students and running process modes."""
    return render_template("index.html")


@bp.get("/students")
def list_students():
    """Return all student records."""
    return jsonify({"students": store.list_all()}), 200


@bp.post("/students")
def create_student():
    """Create a new student record."""
    payload = request.get_json(silent=True)
    try:
        created = create_student_record(store, payload)
        return jsonify({"student": created}), 201
    except ValidationError as exc:
        return jsonify({"error": str(exc)}), 400


@bp.put("/students/<int:student_id>")
def update_student(student_id: int):
    """Update an existing student record by ID."""
    payload = request.get_json(silent=True)
    try:
        updated = update_student_record(store, student_id, payload)
        return jsonify({"student": updated}), 200
    except NotFoundError as exc:
        return jsonify({"error": str(exc)}), 404
    except ValidationError as exc:
        return jsonify({"error": str(exc)}), 400


@bp.delete("/students/<int:student_id>")
def delete_student(student_id: int):
    """Delete an existing student record by ID."""
    try:
        delete_student_record(store, student_id)
        return jsonify({"deleted": True, "id": student_id}), 200
    except NotFoundError as exc:
        return jsonify({"error": str(exc)}), 404


@bp.get("/process")
def process_jobs():
    """Run four simulated backend jobs using sequential, threaded, or asyncio mode."""
    mode = request.args.get("mode", "")
    try:
        result = run_process_mode(mode)
        return jsonify(result), 200
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
