from load_data import load_data
from analyze_data import analyze_tasks
from write_to_excel import write_to_excel
from generate_report import generate_report

from pathlib import Path



BASE_DIR = Path(__file__).resolve().parent

def main():
    operations_tasks = load_data()
    results = analyze_tasks(operations_tasks)
    write_to_excel(*results)
    report = generate_report(results)
    print("\nAI GENERATED REPORT:\n")
    print(report)

    with open(BASE_DIR/"output"/"operations_report.md", "w", encoding="utf-8") as f:
        f.write(report)

    print("\nWorkflow analysis complete")

if __name__ == "__main__":
    main()
