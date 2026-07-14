from Connectors.azure_monitor_connector import get_monitor_data
from Connectors.app_insights_connector import get_app_data
from AI.groq_service import analyze_health
from Database.database import clear_health_signals
from Connectors.http_probe import get_http_probe

from Normalizer.normalize import normalize

from Database.database import insert_health_signal
from Database.database import get_latest_metrics

# Step 1 - Read mock data
monitor = get_monitor_data()
app = get_app_data()
probe = get_http_probe()

# Step 2 - Normalize data
normalized_data = normalize(monitor, app, probe)

# Step 3 - Clear old records
clear_health_signals()


# Step 4 - Store data in SQL
for record in normalized_data:
    insert_health_signal(*record)

print("Data inserted successfully!\n")

# Step 5 - Read data back from SQL
rows = get_latest_metrics()

print("------ Records Stored in SQL ------\n")

for row in rows:
    print(row)

print("\nSending metrics to AI...\n")

result = analyze_health(rows)

print("====== AI Health Report ======\n")
print(result)
from Database.database import clear_ai_summary
from Database.database import insert_ai_summary

lines = result.split("\n")

health = lines[0].replace("Health State:", "").strip()

confidence = lines[1].replace("Confidence:", "").strip()

reason = lines[2].replace("Reason:", "").strip()

recommendation = lines[3].replace("Recommendation:", "").strip()

clear_ai_summary()

insert_ai_summary(
    health,
    confidence,
    reason,
    recommendation
)