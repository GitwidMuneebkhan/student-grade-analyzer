# Student Grade Analyzer

A Python CLI tool to load, analyze, and report on student grades from CSV files.

## Features
- Load any CSV with student names and subject scores
- Class-wide statistics (mean, std deviation, pass rate)
- Top N students ranking with letter grades
- Identify failing students and their weakest subjects
- Per-subject breakdowns
- Full performance report with grade letters (A+, A, B, C, D, F)
- Export enriched report to CSV

## Tech Stack
- Python 3.11+ — standard library only (`csv`, `statistics`, `argparse`, `dataclasses`)

## Project Structure
```
student-grade-analyzer/
├── main.py            # CLI entry point
├── analyzer.py        # GradeAnalyzer core class
├── models.py          # Student dataclass
├── grade_utils.py     # Letter grade & label helpers
├── sample_grades.csv  # Sample data to test with
└── requirements.txt
```

## Usage
```bash
python main.py load --file sample_grades.csv
python main.py summary
python main.py top --n 3
python main.py failing
python main.py subject --name Math
python main.py report
python main.py export --output results.csv
```
