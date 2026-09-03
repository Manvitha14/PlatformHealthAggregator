from AI.groq_service import analyze_health


# --------------------------------------------------
# Mock Groq API Response
# --------------------------------------------------
class MockMessage:
    content = """Health State: Healthy
Confidence: 0.95
Reason: All monitored services are operating normally.
Recommendation: Continue monitoring."""


class MockChoice:
    message = MockMessage()


class MockCompletion:
    choices = [MockChoice()]


# --------------------------------------------------
# Test Healthy Health Analysis
# --------------------------------------------------
def test_analyze_health_returns_healthy(monkeypatch):

    def mock_create(*args, **kwargs):
        return MockCompletion()

    monkeypatch.setattr(
        "AI.groq_service.client.chat.completions.create",
        mock_create
    )

    rows = [
        (1, "CPU", 30.0, "Healthy"),
        (2, "Memory", 40.0, "Healthy"),
        (3, "Availability", 99.9, "Healthy")
    ]

    result = analyze_health(rows)

    assert "Health State: Healthy" in result
    assert "Confidence: 0.95" in result
    assert "Reason:" in result
    assert "Recommendation:" in result


# --------------------------------------------------
# Test Warning Health Analysis
# --------------------------------------------------
def test_analyze_health_returns_warning(monkeypatch):

    class WarningMessage:
        content = """Health State: Warning
Confidence: 0.85
Reason: CPU utilization is higher than normal.
Recommendation: Monitor CPU usage closely."""

    class WarningChoice:
        message = WarningMessage()

    class WarningCompletion:
        choices = [WarningChoice()]

    def mock_create(*args, **kwargs):
        return WarningCompletion()

    monkeypatch.setattr(
        "AI.groq_service.client.chat.completions.create",
        mock_create
    )

    rows = [
        (1, "CPU", 82.0, "Warning"),
        (2, "Memory", 65.0, "Healthy")
    ]

    result = analyze_health(rows)

    assert "Health State: Warning" in result
    assert "Confidence: 0.85" in result


# --------------------------------------------------
# Test Critical Health Analysis
# --------------------------------------------------
def test_analyze_health_returns_critical(monkeypatch):

    class CriticalMessage:
        content = """Health State: Critical
Confidence: 0.92
Reason: Multiple platform metrics indicate severe degradation.
Recommendation: Investigate the affected services immediately."""

    class CriticalChoice:
        message = CriticalMessage()

    class CriticalCompletion:
        choices = [CriticalChoice()]

    def mock_create(*args, **kwargs):
        return CriticalCompletion()

    monkeypatch.setattr(
        "AI.groq_service.client.chat.completions.create",
        mock_create
    )

    rows = [
        (1, "CPU", 95.0, "Critical"),
        (2, "Availability", 80.0, "Critical")
    ]

    result = analyze_health(rows)

    assert "Health State: Critical" in result
    assert "Confidence: 0.92" in result


# --------------------------------------------------
# Test Down Health Analysis
# --------------------------------------------------
def test_analyze_health_returns_down(monkeypatch):

    class DownMessage:
        content = """Health State: Down
Confidence: 0.99
Reason: The monitored service is unavailable.
Recommendation: Investigate service availability immediately."""

    class DownChoice:
        message = DownMessage()

    class DownCompletion:
        choices = [DownChoice()]

    def mock_create(*args, **kwargs):
        return DownCompletion()

    monkeypatch.setattr(
        "AI.groq_service.client.chat.completions.create",
        mock_create
    )

    rows = [
        (1, "Availability", 0.0, "Down")
    ]

    result = analyze_health(rows)

    assert "Health State: Down" in result
    assert "Confidence: 0.99" in result