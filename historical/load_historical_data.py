import json
import os
import sys

# Add project root to Python path
sys.path.append(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

from Database.database import connect_db


BASE_DIR = os.path.dirname(os.path.abspath(__file__))


RUN_FILES = [
    "run1_healthy.json",
    "run2_warning.json",
    "run3_degradation.json",
    "run4_critical.json",
    "run5_recovery.json"
]


def load_json_file(filename):
    """
    Load one historical run JSON file.
    """

    file_path = os.path.join(BASE_DIR, filename)

    with open(file_path, "r") as file:
        return json.load(file)


def insert_run_data(run_data):
    """
    Insert metrics from one historical run
    into the HealthSignals table.
    """

    conn = connect_db()
    cursor = conn.cursor()

    timestamp = run_data["timestamp"]
    metrics = run_data["metrics"]

    metric_mapping = {
        "cpu": ("Azure Monitor", "CPU"),
        "memory": ("Azure Monitor", "Memory"),
        "availability": ("Azure Monitor", "Availability"),
        "disk": ("Azure Monitor", "Disk"),
        "failedRequests": ("Application Insights", "Failed Requests"),
        "exceptions": ("Application Insights", "Exceptions"),
        "responseTime": ("Application Insights", "Response Time")
    }

    for metric_key, value in metrics.items():

        source, metric_name = metric_mapping[metric_key]

        cursor.execute(
            """
            INSERT INTO HealthSignals
            (
                Source,
                MetricName,
                MetricValue,
                Status,
                TimeCollected
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                source,
                metric_name,
                value,
                run_data["health_state"],
                timestamp
            )
        )

    conn.commit()
    conn.close()


def main():

    print("\n====== Loading Historical Data ======\n")

    for filename in RUN_FILES:

        print(f"Loading {filename}...")

        run_data = load_json_file(filename)

        insert_run_data(run_data)

        print(
            f"✓ {run_data['run']} inserted "
            f"({run_data['health_state']})"
        )

    print("\n✓ All historical runs inserted successfully.\n")


if __name__ == "__main__":
    main()