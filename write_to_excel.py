import pandas as pd

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

#pd.ExcelWriter expects a string path. Therefore ideally, we should not pass a Path object, even though it will work.
# So a cleaner way to do this is:

output_report = BASE_DIR/"output"/"operations_report.xlsx"

def write_to_excel(df_total_tasks, df_tasks_by_status, df_tasks_by_team, df_total_open_high_priority_tasks):
    with pd.ExcelWriter(str(output_report)) as writer:
        df_total_tasks.to_excel(writer, sheet_name="Total number of tasks", index=False)
        df_tasks_by_status.to_excel(writer, sheet_name="Number of tasks by status", index=False)
        df_tasks_by_team.to_excel(writer, sheet_name="Number of tasks by team", index=False)
        df_total_open_high_priority_tasks.to_excel(writer, sheet_name="Total high-priority, open tasks", index=False)
    return

if __name__ == "__main__":
    print(print("This module is intended to be imported by main.py"))