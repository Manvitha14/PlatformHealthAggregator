from decimal import Decimal
import pytest

from Database.database import (
    connect_db,
    insert_health_signal,
    clear_health_signals,
    get_latest_metrics,
    insert_ai_summary,
    clear_ai_summary,
    get_ai_summary
)


# --------------------------------------------------
# Test Database Connection
# --------------------------------------------------
def test_database_connection():

    conn = connect_db()

    assert conn is not None

    conn.close()


# --------------------------------------------------
# Test Insert Health Signal
# --------------------------------------------------
def test_insert_health_signal():

    clear_health_signals()

    insert_health_signal(
        source="Azure Monitor",
        metric="CPU",
        value=72.0,
        status="Warning",
        timestamp="2026-09-03 10:00:00"
    )

    rows = get_latest_metrics()

    assert len(rows) == 1
    assert rows[0].MetricName == "CPU"
    assert rows[0].MetricValue == 72.0
    assert rows[0].Status == "Warning"


# --------------------------------------------------
# Test Clear Health Signals
# --------------------------------------------------
def test_clear_health_signals():

    clear_health_signals()

    rows = get_latest_metrics()

    assert len(rows) == 0


# --------------------------------------------------
# Test Insert AI Summary
# --------------------------------------------------
def test_insert_ai_summary():

    clear_ai_summary()

    insert_ai_summary(
        health="Healthy",
        confidence=0.95,
        reason="All monitored services are operating normally.",
        recommendation="Continue monitoring."
    )

    rows = get_ai_summary()

    assert len(rows) == 1
    assert rows[0].HealthState == "Healthy"
    assert rows[0].Confidence == Decimal("0.9500")


# --------------------------------------------------
# Test Clear AI Summary
# --------------------------------------------------
def test_clear_ai_summary():

    clear_ai_summary()

    rows = get_ai_summary()

    assert len(rows) == 0