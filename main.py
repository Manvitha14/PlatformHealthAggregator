from Connectors.azure_monitor_connector import get_monitor_data
from Connectors.app_insights_connector import get_app_data
from AI.groq_service import analyze_health
from Connectors.http_probe import get_http_probe
from Trend.trend_detector import detect_trends
from Normalizer.normalize import normalize
from Alerts.alert_manager import generate_alerts
import re

from Database.database import insert_health_signal
from Database.database import get_latest_metrics
from Database.database import clear_ai_summary
from Database.database import insert_ai_summary
from Database.database import insert_alert
from Database.database import clear_alerts


# Step 1 - Read mock data
monitor = get_monitor_data()
app = get_app_data()
probe = get_http_probe()


# Step 2 - Normalize data
normalized_data = normalize(monitor, app, probe)


# Step 3 - Insert current records
for record in normalized_data:
    insert_health_signal(*record)

print("Data inserted successfully!\n")


# Step 4 - Read current data from SQL
rows = get_latest_metrics()

print("------ Records Stored in SQL ------\n")

for row in rows:
    print(row)


# Step 5 - Historical trend analysis
trends = detect_trends()

print("\n====== Historical Trends ======\n")

for trend in trends:
    print(trend)


# Step 6 - Send current metrics + historical trends to AI
print("\nSending metrics and historical trends to AI...\n")

result = analyze_health(
    rows,
    trends
)


# Step 7 - Display AI report
print("====== AI Health Report ======\n")
print(result)


# Step 8 - Parse and store AI result
lines = result.splitlines()

health = ""
confidence = ""
reason_lines = []
recommendation_lines = []

current_section = None

for line in lines:

    # Remove Markdown formatting
    clean_line = line.strip().replace("*", "")

    # Detect sections
    if clean_line.startswith("Health State:"):
        health = clean_line.replace(
            "Health State:", ""
        ).strip()
        current_section = None

    elif clean_line.startswith("Confidence:"):
        confidence = clean_line.replace(
            "Confidence:", ""
        ).strip()
        current_section = None

    elif clean_line.startswith("Reason:"):
        current_section = "reason"

        # Capture text if Reason is on the same line
        text = clean_line.replace(
            "Reason:", ""
        ).strip()

        if text:
            reason_lines.append(text)

    elif clean_line.startswith("Recommendation:"):
        current_section = "recommendation"

        # Capture text if Recommendation is on the same line
        text = clean_line.replace(
            "Recommendation:", ""
        ).strip()

        if text:
            recommendation_lines.append(text)

    else:

        # Collect all lines belonging to Reason
        if current_section == "reason":

            if clean_line:
                reason_lines.append(clean_line)

        # Collect all lines belonging to Recommendation
        elif current_section == "recommendation":

            if clean_line:
                recommendation_lines.append(clean_line)


# Convert collected lines into complete text
reason = "\n".join(reason_lines)
recommendation = "\n".join(recommendation_lines)


# Convert confidence to numeric value

match = re.search(r"(\d+(?:\.\d+)?)\s*%", confidence)

if match:
    confidence = float(match.group(1)) / 100
else:
    confidence = float(confidence)


# Clear previous AI summary
clear_ai_summary()


# Insert latest AI result
insert_ai_summary(
    health,
    confidence,
    reason,
    recommendation
)

print("\n✓ AI health summary stored successfully in SQL.")
# Step 9 - Generate alerts
alerts = generate_alerts(
    trends,
    health
)

# Clear previous alerts
clear_alerts()

# Store alerts in SQL
for alert in alerts:
    insert_alert(
        alert["severity"],
        alert["type"],
        alert["message"]
    )

print("\n====== Alerts ======\n")

if alerts:
    for alert in alerts:
        print(
            f"[{alert['severity']}] "
            f"{alert['type']}: "
            f"{alert['message']}"
        )
else:
    print("No alerts generated.")