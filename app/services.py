"""Business logic for validation, grade calculation, and student operations."""

from app.config import GRADE_THRESHOLDS, MAX_MARK, MIN_MARK
from app.models import StudentStore


class ValidationError(ValueError):
    """Raised when input data fails validation."""


class NotFoundError(LookupError):
    """Raised when a requested student record does not exist."""


def calculate_grade(mark: float) -> str:
    """Calculate a letter grade from a numeric mark between 0 and 100 inclusive.

    Args:
        mark: Numeric student score in [0, 100].

    Returns:
        Letter grade string ('A', 'B', 'C', 'D', or 'F').

    Raises:
        ValueError: If mark is a boolean, NaN, or outside [0, 100].
    """
    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise ValueError("Mark must be a number.")

    numeric_mark = float(mark)
    if numeric_mark != numeric_mark or numeric_mark < MIN_MARK or numeric_mark > MAX_MARK:
        raise ValueError(f"Mark must be between {MIN_MARK} and {MAX_MARK}.")

    for threshold, grade in GRADE_THRESHOLDS:
        if numeric_mark >= threshold:
            return grade

    return "F"


def validate_student_payload(
    payload: object,
    partial: bool = False,
    current_name: str | None = None,
    current_mark: float | None = None,
) -> tuple[str, float]:
    """Validate incoming create/update payload and return normalized (name, mark).

    Args:
        payload: Raw JSON body from the request.
        partial: If True, allows omitting name or mark when updating an existing record.
        current_name: Existing student name when partial=True.
        current_mark: Existing student mark when partial=True.

    Returns:
        Tuple of (clean_name, clean_mark).

    Raises:
        ValidationError: If payload or field values are invalid.
    """
    if not isinstance(payload, dict):
        raise ValidationError("Request body must be a JSON object.")

    if "name" in payload:
        raw_name = payload["name"]
        if not isinstance(raw_name, str) or not raw_name.strip():
            raise ValidationError("Field 'name' must be a non-empty string.")
        clean_name = raw_name.strip()
    elif partial and current_name is not None:
        clean_name = current_name
    else:
        raise ValidationError("Field 'name' is required.")

    if "mark" in payload:
        raw_mark = payload["mark"]
        if isinstance(raw_mark, bool) or not isinstance(raw_mark, (int, float)):
            raise ValidationError("Field 'mark' must be a number.")
        clean_mark = float(raw_mark)
        if clean_mark != clean_mark or clean_mark < MIN_MARK or clean_mark > MAX_MARK:
            raise ValidationError(f"Field 'mark' must be between {MIN_MARK} and {MAX_MARK}.")
    elif partial and current_mark is not None:
        clean_mark = current_mark
    else:
        raise ValidationError("Field 'mark' is required.")

    return clean_name, clean_mark


def create_student_record(store: StudentStore, payload: object) -> dict[str, object]:
    """Validate input and create a new student record."""
    name, mark = validate_student_payload(payload, partial=False)
    student = store.create(name=name, mark=mark)
    return student.to_dict()


def update_student_record(store: StudentStore, student_id: int, payload: object) -> dict[str, object]:
    """Validate input and update an existing student record."""
    existing = store.get(student_id)
    if existing is None:
        raise NotFoundError(f"Student with id {student_id} not found.")

    name, mark = validate_student_payload(
        payload,
        partial=True,
        current_name=existing.name,
        current_mark=existing.mark,
    )
    updated = store.update(student_id=student_id, name=name, mark=mark)
    assert updated is not None
    return updated.to_dict()


def delete_student_record(store: StudentStore, student_id: int) -> None:
    """Delete a student record by ID or raise NotFoundError."""
    if not store.delete(student_id):
        raise NotFoundError(f"Student with id {student_id} not found.")
