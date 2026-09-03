from Database.database import connect_db


def get_historical_metrics():
    """
    Fetch historical health signals from SQL Server.
    """

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            Source,
            MetricName,
            MetricValue,
            TimeCollected
        FROM HealthSignals
        ORDER BY TimeCollected ASC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


def detect_trends():
    """
    Analyze historical metrics and identify:
    - Increasing / Decreasing / Stable trends
    - Peak and minimum values
    - Gradual degradation
    - Recovery
    """

    rows = get_historical_metrics()

    if not rows:
        return []

    grouped_metrics = {}

    # Group values by Source + Metric
    for row in rows:

        source = row[0]
        metric = row[1]
        value = float(row[2])
        timestamp = row[3]

        key = (source, metric)

        if key not in grouped_metrics:
            grouped_metrics[key] = []

        grouped_metrics[key].append(
            (timestamp, value)
        )

    trends = []

    for (source, metric), values in grouped_metrics.items():

        # Need at least two points
        if len(values) < 2:
            continue

        # Extract only metric values
        metric_values = [
            value for timestamp, value in values
        ]

        first_value = metric_values[0]
        latest_value = metric_values[-1]

        peak_value = max(metric_values)
        minimum_value = min(metric_values)

        # Calculate overall percentage change
        if first_value == 0:
            if latest_value > 0:
                change_percent = 100
            else:
                change_percent = 0
        else:
            change_percent = (
                (latest_value - first_value)
                / abs(first_value)
            ) * 100

        # Determine overall trend
        if change_percent > 5:
            trend = "Increasing"

        elif change_percent < -5:
            trend = "Decreasing"

        else:
            trend = "Stable"

        # Detect gradual degradation
        degradation = False

        degradation_metrics = [
            "CPU",
            "Memory",
            "Response Time",
            "Failed Requests",
            "Exceptions"
        ]

        if (
            metric in degradation_metrics
            and peak_value > first_value
            and peak_value >= first_value * 1.10
        ):
            degradation = True

        # Detect recovery
        recovery = False

        if peak_value > first_value:

            # Latest value is lower than the peak
            if latest_value < peak_value:

                recovery = True

        trends.append({
            "source": source,
            "metric": metric,
            "first_value": first_value,
            "latest_value": latest_value,
            "peak_value": peak_value,
            "minimum_value": minimum_value,
            "change_percent": round(change_percent, 2),
            "trend": trend,
            "gradual_degradation": degradation,
            "recovery_detected": recovery
        })

    return trends


if __name__ == "__main__":

    results = detect_trends()

    print("\n====== Historical Trend Analysis ======\n")

    if not results:

        print("Not enough historical data to detect trends.")

    else:

        for result in results:

            print(
                f"{result['source']} - "
                f"{result['metric']}"
            )

            print(
                f"  First Value      : "
                f"{result['first_value']}"
            )

            print(
                f"  Latest Value     : "
                f"{result['latest_value']}"
            )

            print(
                f"  Peak Value       : "
                f"{result['peak_value']}"
            )

            print(
                f"  Minimum Value    : "
                f"{result['minimum_value']}"
            )

            print(
                f"  Overall Change   : "
                f"{result['change_percent']}%"
            )

            print(
                f"  Trend            : "
                f"{result['trend']}"
            )

            if result["gradual_degradation"]:

                print(
                    "  ⚠ Gradual degradation detected"
                )

            if result["recovery_detected"]:

                print(
                    "  ✓ Recovery detected"
                )

            print()