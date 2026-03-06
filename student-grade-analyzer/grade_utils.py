def letter_grade(avg: float) -> str:
    if avg >= 90: return "A+"
    if avg >= 80: return "A"
    if avg >= 70: return "B"
    if avg >= 60: return "C"
    if avg >= 50: return "D"
    return "F"


def performance_label(avg: float) -> str:
    if avg >= 85: return "Excellent"
    if avg >= 70: return "Good"
    if avg >= 50: return "Average"
    return "Needs Improvement"
