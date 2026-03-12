import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def load_data():
    return pd.read_csv(BASE_DIR/"data"/"operations_tasks.csv")


if __name__ == "__main__":
    operations_tasks = load_data()
    print(operations_tasks.head())

