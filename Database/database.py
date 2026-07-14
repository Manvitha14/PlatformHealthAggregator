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


def insert_health_signal(source, metric, value, timestamp):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO HealthSignals
        (Source, MetricName, MetricValue, TimeCollected)
        VALUES (?, ?, ?, ?)
    """, source, metric, value, timestamp)

    conn.commit()
    conn.close()

def clear_health_signals():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM HealthSignals")

    conn.commit()
    conn.close()


def get_latest_metrics():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM HealthSignals")

    rows = cursor.fetchall()

    conn.close()

    return rows