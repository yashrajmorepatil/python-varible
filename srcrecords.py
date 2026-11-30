from pathlib import Path
from typing import Any
from academics import summarize_subjects
from storage import REPORTS_DIR


def generate_report_text(student: dict[str, Any]) -> str:
    summary = summarize_subjects(student["subjects"], student["marks"])
    lines = [
        "=" * 48,
        "           STUDENT ACADEMIC REPORT CARD",
        "=" * 48,
        f"Roll Number : {student['roll_no']}",
        f"Name        : {student['name']}",
        f"Attendance  : {student['attendance']['percentage']}% "
        f"({student['attendance']['attended']}/{student['attendance']['total']} classes)",
        "-" * 48,
        "Marks by Subject:",
    ]
    for subj, score in summary["paired"]:
        lines.append(f"  - {subj:<22}: {score:.2f}")

    lines.extend([
        "-" * 48,
        f"Average Marks : {student['average']:.2f}",
        f"Final Grade   : {student['grade']}",
    ])

    if summary["highest"] and summary["lowest"]:
        high_s, high_m = summary["highest"]
        low_s, low_m = summary["lowest"]
        lines.append(f"Highest Score : {high_s} ({high_m:.2f})")
        lines.append(f"Lowest Score  : {low_s} ({low_m:.2f})")

    lines.append("=" * 48)
    return "\n".join(lines)


def save_report_card(student: dict[str, Any], output_dir: Path = REPORTS_DIR) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    report_path = output_dir / f"{student['roll_no']}_report.txt"
    report_path.write_text(generate_report_text(student), encoding="utf-8")
    return report_path