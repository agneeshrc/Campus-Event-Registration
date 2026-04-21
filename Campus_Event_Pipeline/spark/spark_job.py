# NOTE:
# This module simulates Spark processing using Pandas.
# It can be replaced with PySpark by modifying the run_spark_job() function.

import pandas as pd

def run_spark_job(input_path):
    print("⚡ Running Spark-like Processing Layer\n")

    df = pd.read_csv(input_path)

    print("Schema:")
    print(df.dtypes)

    print("\nEvent-wise registrations:")
    event_counts = df.groupby("event_name").size().reset_index(name="count")
    print(event_counts)

    print("\nDepartment-wise registrations:")
    dept_counts = df.groupby("department").size().reset_index(name="count")
    print(dept_counts)

    # Save outputs (IMPORTANT for pipeline completeness)
    event_counts.to_csv("../outputs/reports/event_counts.csv", index=False)
    dept_counts.to_csv("../outputs/reports/department_counts.csv", index=False)

    print("\n✅ Processing Completed & Reports Saved")


if __name__ == "__main__":
    run_spark_job("../data/processed/cleaned.csv")