import pyodbc

server = "PSILENL262"
database = "PlatformHealthDB"


def connect_db():
    conn = pyodbc.connect(
        f"DRIVER={{ODBC Driver 17 for SQL Server}};"
        f"SERVER={server};"
        f"DATABASE={database};"
        f"Trusted_Connection=yes;"
    )
    return conn


# -----------------------------
# Insert Health Signals
# -----------------------------
def insert_health_signal(source, metric, value, status, timestamp):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO HealthSignals
        (Source, MetricName, MetricValue, Status, TimeCollected)
        VALUES (?, ?, ?, ?, ?)
    """, (
        source,
        metric,
        value,
        status,
        timestamp
    ))

    conn.commit()
    conn.close()


# -----------------------------
# Clear Health Signals
# -----------------------------
def clear_health_signals():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM HealthSignals")

    conn.commit()
    conn.close()


# -----------------------------
# Read Latest Health Signals
# -----------------------------
def get_latest_metrics():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT TOP 10 *
        FROM HealthSignals
        ORDER BY Id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


# -----------------------------
# Insert Alert
# -----------------------------
def insert_alert(severity, alert_type, message):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO Alerts
        (Severity, AlertType, Message)
        VALUES (?, ?, ?)
    """, (
        severity,
        alert_type,
        message
    ))

    conn.commit()
    conn.close()


# -----------------------------
# Clear Alerts
# -----------------------------
def clear_alerts():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM Alerts")

    conn.commit()
    conn.close()


# -----------------------------
# Clear AI Summary
# -----------------------------
def clear_ai_summary():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM AIHealthSummary")

    conn.commit()
    conn.close()


# -----------------------------
# Insert AI Summary
# -----------------------------
def insert_ai_summary(health, confidence, reason, recommendation):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO AIHealthSummary
        (
            HealthState,
            Confidence,
            Reason,
            Recommendation,
            GeneratedTime
        )
        VALUES (?, ?, ?, ?, GETDATE())
    """, (
        health,
        confidence,
        reason,
        recommendation
    ))

    conn.commit()
    conn.close()


# -----------------------------
# Read AI Summary
# -----------------------------
def get_ai_summary():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM AIHealthSummary
        ORDER BY GeneratedTime DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows