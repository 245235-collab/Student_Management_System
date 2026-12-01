"""Concurrent execution modes for four independent simulated backend jobs."""

import asyncio
from concurrent.futures import ThreadPoolExecutor
import time
from typing import Any

SIMULATED_IO_DELAY_SECONDS: float = 2.0
VALID_PROCESS_MODES: tuple[str, ...] = ("sequential", "threaded", "asyncio")
DEFAULT_PROCESS_SNAPSHOT: dict[str, Any] = {
    "student_id": 101,
    "name": "Ayesha Khan",
    "mark": 88.0,
}


def _grade_from_mark(mark: float) -> str:
    """Calculate grade locally from a validated 0-100 mark."""
    if mark >= 85.0:
        return "A"
    if mark >= 70.0:
        return "B"
    if mark >= 60.0:
        return "C"
    if mark >= 50.0:
        return "D"
    return "F"


def _sync_save_sample(snapshot: dict[str, Any]) -> dict[str, Any]:
    """Simulate saving a sample student record with blocking I/O delay."""
    time.sleep(SIMULATED_IO_DELAY_SECONDS)
    return {
        "job": "save_sample_record",
        "status": "saved",
        "student_id": snapshot["student_id"],
        "name": snapshot["name"],
    }


def _sync_calculate_grade(snapshot: dict[str, Any]) -> dict[str, Any]:
    """Simulate calculating grade with blocking I/O delay."""
    time.sleep(SIMULATED_IO_DELAY_SECONDS)
    mark = float(snapshot["mark"])
    return {
        "job": "calculate_grade",
        "mark": mark,
        "grade": _grade_from_mark(mark),
    }


def _sync_prepare_report(snapshot: dict[str, Any]) -> dict[str, Any]:
    """Simulate preparing a student summary report with blocking I/O delay."""
    time.sleep(SIMULATED_IO_DELAY_SECONDS)
    return {
        "job": "prepare_report",
        "summary": f"Summary report generated for {snapshot['name']} (ID {snapshot['student_id']}).",
    }


def _sync_send_notification(snapshot: dict[str, Any]) -> dict[str, Any]:
    """Simulate sending a notification with blocking I/O delay."""
    time.sleep(SIMULATED_IO_DELAY_SECONDS)
    return {
        "job": "send_notification",
        "delivered": True,
        "recipient_ref": f"student-{snapshot['student_id']}",
    }


async def _async_save_sample(snapshot: dict[str, Any]) -> dict[str, Any]:
    """Simulate saving a sample student record using non-blocking async sleep."""
    await asyncio.sleep(SIMULATED_IO_DELAY_SECONDS)
    return {
        "job": "save_sample_record",
        "status": "saved",
        "student_id": snapshot["student_id"],
        "name": snapshot["name"],
    }


async def _async_calculate_grade(snapshot: dict[str, Any]) -> dict[str, Any]:
    """Simulate calculating grade using non-blocking async sleep."""
    await asyncio.sleep(SIMULATED_IO_DELAY_SECONDS)
    mark = float(snapshot["mark"])
    return {
        "job": "calculate_grade",
        "mark": mark,
        "grade": _grade_from_mark(mark),
    }


async def _async_prepare_report(snapshot: dict[str, Any]) -> dict[str, Any]:
    """Simulate preparing a student summary report using non-blocking async sleep."""
    await asyncio.sleep(SIMULATED_IO_DELAY_SECONDS)
    return {
        "job": "prepare_report",
        "summary": f"Summary report generated for {snapshot['name']} (ID {snapshot['student_id']}).",
    }


async def _async_send_notification(snapshot: dict[str, Any]) -> dict[str, Any]:
    """Simulate sending a notification using non-blocking async sleep."""
    await asyncio.sleep(SIMULATED_IO_DELAY_SECONDS)
    return {
        "job": "send_notification",
        "delivered": True,
        "recipient_ref": f"student-{snapshot['student_id']}",
    }


async def _run_all_async(snapshot: dict[str, Any]) -> list[dict[str, Any]]:
    """Run all four async jobs concurrently and wait for completion."""
    results = await asyncio.gather(
        _async_save_sample(snapshot),
        _async_calculate_grade(snapshot),
        _async_prepare_report(snapshot),
        _async_send_notification(snapshot),
    )
    return list(results)


def run_process_mode(mode: str, snapshot: dict[str, Any] | None = None) -> dict[str, Any]:
    """Execute the four independent jobs in sequential, threaded, or asyncio mode."""
    if mode not in VALID_PROCESS_MODES:
        raise ValueError(f"Unsupported mode '{mode}'. Choose from {VALID_PROCESS_MODES}.")

    fixed_snapshot: dict[str, Any] = dict(snapshot or DEFAULT_PROCESS_SNAPSHOT)
    sync_jobs = (
        _sync_save_sample,
        _sync_calculate_grade,
        _sync_prepare_report,
        _sync_send_notification,
    )

    start_time = time.perf_counter()

    if mode == "sequential":
        job_results = [job(fixed_snapshot) for job in sync_jobs]
    elif mode == "threaded":
        with ThreadPoolExecutor(max_workers=4) as executor:
            futures = [executor.submit(job, fixed_snapshot) for job in sync_jobs]
            job_results = [future.result() for future in futures]
    else:
        job_results = asyncio.run(_run_all_async(fixed_snapshot))

    elapsed_seconds = round(time.perf_counter() - start_time, 4)

    return {
        "mode": mode,
        "elapsed_seconds": elapsed_seconds,
        "snapshot": fixed_snapshot,
        "results": job_results,
    }
