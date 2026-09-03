from Normalizer.normalize import normalize
from Database.database import (
    clear_health_signals,
    insert_health_signal,
    get_latest_metrics
)
from AI.groq_service import analyze_health


def test_health_pipeline_integration(monkeypatch):

    # --------------------------------------------------
    # 1. Mock Azure Monitor data
    # --------------------------------------------------
    monitor = {
        "cpu": 72.0,
        "memory": 58.0,
        "availability": 99.8,
        "disk": 45.0,
        "timestamp": "2026-09-03 10:00:00"
    }

    # --------------------------------------------------
    # 2. Mock Application Insights data
    # --------------------------------------------------
    app = {
        "failedRequests": 2.0,
        "exceptions": 1.0,
        "responseTime": 210.0,
        "timestamp": "2026-09-03 10:00:00"
    }

    # --------------------------------------------------
    # 3. Mock HTTP Probe data
    # --------------------------------------------------
    probe = {
        "statusCode": 200,
        "responseTime": 150.0,
        "availability": "Available"
    }

    # --------------------------------------------------
    # 4. Clear existing database records
    # --------------------------------------------------
    clear_health_signals()

    # --------------------------------------------------
    # 5. Normalize all health data
    # --------------------------------------------------
    normalized_data = normalize(
        monitor,
        app,
        probe
    )

    # Your normalize() function creates 10 records
    assert len(normalized_data) == 10

    # --------------------------------------------------
    # 6. Insert normalized records into database
    # --------------------------------------------------
    for record in normalized_data:

        insert_health_signal(
            source=record[0],
            metric=record[1],
            value=record[2],
            status=record[3],
            timestamp=record[4]
        )

    # --------------------------------------------------
    # 7. Read records back from database
    # --------------------------------------------------
    rows = get_latest_metrics()

    assert len(rows) == 10

    # --------------------------------------------------
    # 8. Mock Groq API response
    # --------------------------------------------------
    class MockMessage:
        content = """Health State: Warning
Confidence: 0.90
Reason: CPU and response time require monitoring.
Recommendation: Continue monitoring the platform metrics."""

    class MockChoice:
        message = MockMessage()

    class MockCompletion:
        choices = [MockChoice()]

    def mock_create(*args, **kwargs):
        return MockCompletion()

    monkeypatch.setattr(
        "AI.groq_service.client.chat.completions.create",
        mock_create
    )

    # --------------------------------------------------
    # 9. Send database metrics to AI
    # --------------------------------------------------
    result = analyze_health(rows)

    # --------------------------------------------------
    # 10. Validate AI response
    # --------------------------------------------------
    assert result is not None
    assert "Health State: Warning" in result
    assert "Confidence: 0.90" in result
    assert "Reason:" in result
    assert "Recommendation:" in result