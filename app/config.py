"""Centralized configuration constants for the Student Management System."""

MIN_MARK: float = 0.0
MAX_MARK: float = 100.0
SIMULATED_IO_DELAY_SECONDS: float = 2.0

GRADE_THRESHOLDS: tuple[tuple[float, str], ...] = (
    (85.0, "A"),
    (70.0, "B"),
    (60.0, "C"),
    (50.0, "D"),
    (0.0, "F"),
)

VALID_PROCESS_MODES: tuple[str, ...] = ("sequential", "threaded", "asyncio")

DEFAULT_PROCESS_SNAPSHOT: dict[str, object] = {
    "student_id": 101,
    "name": "Ayesha Khan",
    "mark": 88.0,
}
