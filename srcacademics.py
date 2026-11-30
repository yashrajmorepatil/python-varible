def calculate_average(marks: list[float]) -> float:
    """Calculate average marks using sum() and len()."""
    if not marks:
        return 0.0
    return round(sum(marks) / len(marks), 2)


def calculate_grade(average: float) -> str:
    """Map average marks (0-100) to a letter grade."""
    if average >= 90:
        return "A+"
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    return "F"


def calculate_attendance(attended_classes: int, total_classes: int) -> float:
    """Calculate attendance percentage safely."""
    if total_classes <= 0:
        return 0.0
    if attended_classes < 0 or attended_classes > total_classes:
        raise ValueError("Attended classes must be between 0 and total classes.")
    return round((attended_classes / total_classes) * 100, 2)


def summarize_subjects(subjects: list[str], marks: list[float]) -> dict[str, object]:
    """Use zip(), enumerate(), max(), min(), and sorted() for subject insights."""
    if not subjects or not marks or len(subjects) != len(marks):
        return {"paired": [], "highest": None, "lowest": None, "ranked_marks": []}

    paired = list(zip(subjects, marks))
    highest = max(paired, key=lambda item: item[1])
    lowest = min(paired, key=lambda item: item[1])
    ranked_marks = [
        {"rank": idx, "subject": subj, "marks": score}
        for idx, (subj, score) in enumerate(
            sorted(paired, key=lambda item: item[1], reverse=True), start=1
        )
    ]
    return {
        "paired": paired,
        "highest": highest,
        "lowest": lowest,
        "ranked_marks": ranked_marks,
    }