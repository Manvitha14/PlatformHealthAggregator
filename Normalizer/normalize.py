from datetime import datetime


def get_status(metric, value):

    if metric == "CPU":
        if value < 60:
            return "Healthy"
        elif value < 80:
            return "Warning"
        else:
            return "Critical"

    elif metric == "Memory":
        if value < 70:
            return "Healthy"
        elif value < 90:
            return "Warning"
        else:
            return "Critical"

    elif metric == "Disk":
        if value < 70:
            return "Healthy"
        elif value < 90:
            return "Warning"
        else:
            return "Critical"

    elif metric == "Availability":
        if value >= 99:
            return "Healthy"
        elif value >= 95:
            return "Warning"
        else:
            return "Critical"

    elif metric == "Failed Requests":
        if value <= 2:
            return "Healthy"
        elif value <= 5:
            return "Warning"
        else:
            return "Critical"

    elif metric == "Exceptions":
        if value <= 1:
            return "Healthy"
        elif value <= 3:
            return "Warning"
        else:
            return "Critical"

    elif metric == "Response Time":
        if value < 200:
            return "Healthy"
        elif value < 500:
            return "Warning"
        else:
            return "Critical"

    elif metric == "Status Code":
        if value == 200:
            return "Healthy"
        elif value == 404:
            return "Warning"
        else:
            return "Critical"

    return "Unknown"


def normalize(monitor, app, probe):

    normalized = []

    # Azure Monitor
    metrics = [
        ("Azure Monitor", "CPU", monitor["cpu"], monitor["timestamp"]),
        ("Azure Monitor", "Memory", monitor["memory"], monitor["timestamp"]),
        ("Azure Monitor", "Availability", monitor["availability"], monitor["timestamp"]),
        ("Azure Monitor", "Disk", monitor["disk"], monitor["timestamp"]),
        ("Application Insights", "Failed Requests", app["failedRequests"], app["timestamp"]),
        ("Application Insights", "Exceptions", app["exceptions"], app["timestamp"]),
        ("Application Insights", "Response Time", app["responseTime"], app["timestamp"]),
        ("HTTP Probe", "Status Code", probe["statusCode"], datetime.now()),
        ("HTTP Probe", "Response Time", probe["responseTime"], datetime.now()),
        ("HTTP Probe", "Availability",
         100 if probe["availability"] == "Available" else 0,
         datetime.now())
    ]

    for source, metric, value, timestamp in metrics:

        status = get_status(metric, value)

        normalized.append((
            source,
            metric,
            value,
            status,
            timestamp
        ))

    return normalized