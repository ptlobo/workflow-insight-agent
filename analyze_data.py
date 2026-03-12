import pandas as pd
from load_data import load_data

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def count_by(df, group_cols, count_col_name="Number of tasks"):
    return df.groupby(group_cols).size().reset_index(name=count_col_name)

def analyze_tasks(operations_tasks):
    # Find total number of tasks
    total_tasks = operations_tasks.shape[0]
    # or total_tasks2 = pd.DataFrame(len(operations_tasks))

    # total_tasks is an integer. In order to write this into an Excel file, we need to convert it into a dataframe because
    # the pandas to_excel function works only on dataframes and series.
    df_total_tasks = pd.DataFrame({"Metric": ["Total tasks"],
                                   "Value": [total_tasks]
                                   })

    # Find the number of tasks by Status - Completed, Delayed, Pending
    df_tasks_by_status = count_by(operations_tasks, "Status")

    # Find the number of records by Team - IT, Operations, Sales, Support
    df_tasks_by_team = count_by(operations_tasks, "Team")

    open_high_priority_tasks = operations_tasks[
        (operations_tasks["Status"].isin(["Delayed", "Pending"])) &
        (operations_tasks["Priority"] == "High")
        ]

    df_total_open_high_priority_tasks = count_by(open_high_priority_tasks, ["Status", "Priority"])
    #print(f"Total number of open high priority tasks is:\n {df_total_open_high_priority_tasks}")

    results = (df_total_tasks,
            df_tasks_by_status,
            df_tasks_by_team,
            df_total_open_high_priority_tasks)

    return results

# results is a tuple containing df_total_tasks, df_tasks_by_status, df_tasks_by_team, df_total_open_high_priority_tasks


if __name__ == "__main__":
    filepath = BASE_DIR/"data"/"operations_tasks.csv"
    results = analyze_tasks(filepath)
# unpack the results tuple into its component variables by using *results in the call to write_to_excel
