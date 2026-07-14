from datetime import datetime

def normalize(monitor, app, probe):

    normalized = []

    # Azure Monitor
    normalized.append(("Azure Monitor", "CPU", monitor["cpu"], monitor["timestamp"]))
    normalized.append(("Azure Monitor", "Memory", monitor["memory"], monitor["timestamp"]))
    normalized.append(("Azure Monitor", "Availability", monitor["availability"], monitor["timestamp"]))
    normalized.append(("Azure Monitor", "Disk", monitor["disk"], monitor["timestamp"]))

    # Application Insights
    normalized.append(("Application Insights", "Failed Requests", app["failedRequests"], app["timestamp"]))
    normalized.append(("Application Insights", "Exceptions", app["exceptions"], app["timestamp"]))
    normalized.append(("Application Insights", "Response Time", app["responseTime"], app["timestamp"]))

    # HTTP Probe
    normalized.append(("HTTP Probe", "Status Code", probe["statusCode"], datetime.now()))
    normalized.append(("HTTP Probe", "Response Time", probe["responseTime"], datetime.now()))

    availability = 100 if probe["availability"] == "Available" else 0

    normalized.append(("HTTP Probe", "Availability", availability, datetime.now()))

    return normalized