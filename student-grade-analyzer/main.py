import argparse
from analyzer import GradeAnalyzer


def main():
    parser = argparse.ArgumentParser(description="Student Grade Analyzer — analyze class performance from CSV")
    subparsers = parser.add_subparsers(dest="command")

    load = subparsers.add_parser("load", help="Load a CSV file of student grades")
    load.add_argument("--file", required=True, help="Path to CSV file")

    subparsers.add_parser("summary", help="Show class-wide statistics")

    top = subparsers.add_parser("top", help="Show top N students")
    top.add_argument("--n", type=int, default=5)

    subparsers.add_parser("failing", help="List students below passing threshold (50)")

    subject = subparsers.add_parser("subject", help="Stats for a specific subject")
    subject.add_argument("--name", required=True)

    subparsers.add_parser("report", help="Full per-student report with grade letters")

    export = subparsers.add_parser("export", help="Export report to CSV")
    export.add_argument("--output", default="grade_report.csv")

    args = parser.parse_args()
    analyzer = GradeAnalyzer()

    if args.command == "load":
        analyzer.load(args.file)
    elif args.command == "summary":
        analyzer.summary()
    elif args.command == "top":
        analyzer.top_students(args.n)
    elif args.command == "failing":
        analyzer.failing_students()
    elif args.command == "subject":
        analyzer.subject_stats(args.name)
    elif args.command == "report":
        analyzer.full_report()
    elif args.command == "export":
        analyzer.export(args.output)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
