"""Domain model and storage for student records."""

from dataclasses import asdict, dataclass


@dataclass
class Student:
    """Represents a single student record."""

    id: int
    name: str
    mark: float

    def to_dict(self) -> dict[str, object]:
        """Serialize the student record to a dictionary."""
        return asdict(self)


class StudentStore:
    """In-memory store managing unique student IDs and records."""

    def __init__(self) -> None:
        self._students: dict[int, Student] = {}
        self._next_id: int = 1

    def list_all(self) -> list[dict[str, object]]:
        """Return all stored students as dictionaries."""
        return [student.to_dict() for student in self._students.values()]

    def get(self, student_id: int) -> Student | None:
        """Retrieve a student by ID, or None if not found."""
        return self._students.get(student_id)

    def create(self, name: str, mark: float) -> Student:
        """Create and store a new student with a unique ID."""
        student = Student(id=self._next_id, name=name, mark=mark)
        self._students[self._next_id] = student
        self._next_id += 1
        return student

    def update(self, student_id: int, name: str, mark: float) -> Student | None:
        """Update an existing student's name and mark."""
        existing = self._students.get(student_id)
        if existing is None:
            return None
        existing.name = name
        existing.mark = mark
        return existing

    def delete(self, student_id: int) -> bool:
        """Delete a student by ID. Returns True if deleted, False if missing."""
        if student_id not in self._students:
            return False
        del self._students[student_id]
        return True
