import csv
import os
import statistics
from models import Student
from grade_utils import letter_grade, performance_label


class GradeAnalyzer:
    """Core class for loading and analyzing student grade data."""

    def __init__(self):
        self.students: list[Student] = []
        self.subjects: list[str] = []

    def load(self, filepath: str):
        if not os.path.exists(filepath):
            print(f"[!] File not found: {filepath}")
            return

        with open(filepath, newline="") as f:
            reader = csv.DictReader(f)
            rows = list(reader)
            if not rows:
                print("[!] CSV is empty.")
                return

            # All columns except 'name' are subjects
            self.subjects = [col for col in rows[0].keys() if col.lower() != "name"]
            self.students = []

            for row in rows:
                name = row["name"].strip()
                scores = {}
                for subj in self.subjects:
                    try:
                        scores[subj] = float(row[subj])
                    except (ValueError, KeyError):
                        scores[subj] = 0.0
                self.students.append(Student(name=name, scores=scores))

        print(f"[✓] Loaded {len(self.students)} students across {len(self.subjects)} subjects.")

    def _require_data(self) -> bool:
        if not self.students:
            print("[!] No data loaded. Run: python main.py load --file grades.csv")
            return False
        return True

    def summary(self):
        if not self._require_data():
            return
        all_avgs = [s.average() for s in self.students]
        print(f"\n{'='*45}")
        print(f"  Class Summary")
        print(f"{'='*45}")
        print(f"  Students        : {len(self.students)}")
        print(f"  Subjects        : {', '.join(self.subjects)}")
        print(f"  Class Average   : {statistics.mean(all_avgs):.2f}")
        print(f"  Highest Average : {max(all_avgs):.2f}")
        print(f"  Lowest Average  : {min(all_avgs):.2f}")
        print(f"  Std Deviation   : {statistics.stdev(all_avgs):.2f}")
        passing = sum(1 for s in self.students if s.average() >= 50)
        print(f"  Passing (>=50)  : {passing} / {len(self.students)}")
        print(f"{'='*45}\n")

    def top_students(self, n: int = 5):
        if not self._require_data():
            return
        ranked = sorted(self.students, key=lambda s: s.average(), reverse=True)[:n]
        print(f"\n  Top {n} Students")
        print(f"  {'Rank':<6}{'Name':<20}{'Average':>8}{'Grade':>8}")
        print(f"  {'-'*42}")
        for i, s in enumerate(ranked, 1):
            avg = s.average()
            print(f"  {i:<6}{s.name:<20}{avg:>8.2f}{letter_grade(avg):>8}")
        print()

    def failing_students(self):
        if not self._require_data():
            return
        failing = [s for s in self.students if s.average() < 50]
        if not failing:
            print("  No failing students.")
            return
        print(f"\n  Failing Students (avg < 50)")
        print(f"  {'Name':<20}{'Average':>10}{'Weakest Subject'}")
        print(f"  {'-'*50}")
        for s in failing:
            weakest = min(s.scores, key=s.scores.get)
            print(f"  {s.name:<20}{s.average():>10.2f}  {weakest} ({s.scores[weakest]:.0f})")
        print()

    def subject_stats(self, subject: str):
        if not self._require_data():
            return
        if subject not in self.subjects:
            print(f"[!] Subject '{subject}' not found. Available: {', '.join(self.subjects)}")
            return
        scores = [s.scores[subject] for s in self.students]
        print(f"\n  Subject: {subject}")
        print(f"  {'Average':<18}: {statistics.mean(scores):.2f}")
        print(f"  {'Highest':<18}: {max(scores):.2f}")
        print(f"  {'Lowest':<18}: {min(scores):.2f}")
        print(f"  {'Std Deviation':<18}: {statistics.stdev(scores):.2f}")
        print(f"  {'Pass Rate':<18}: {sum(1 for sc in scores if sc >= 50)}/{len(scores)}\n")

    def full_report(self):
        if not self._require_data():
            return
        print(f"\n  {'Name':<20}{'Average':>8}{'Grade':>7}  Performance")
        print(f"  {'-'*55}")
        for s in sorted(self.students, key=lambda x: x.average(), reverse=True):
            avg = s.average()
            print(f"  {s.name:<20}{avg:>8.2f}{letter_grade(avg):>7}  {performance_label(avg)}")
        print()

    def export(self, output_path: str = "grade_report.csv"):
        if not self._require_data():
            return
        with open(output_path, "w", newline="") as f:
            fieldnames = ["name"] + self.subjects + ["average", "grade", "performance"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for s in self.students:
                row = {"name": s.name}
                row.update(s.scores)
                avg = s.average()
                row["average"] = round(avg, 2)
                row["grade"] = letter_grade(avg)
                row["performance"] = performance_label(avg)
                writer.writerow(row)
        print(f"[✓] Report exported to '{output_path}'")
