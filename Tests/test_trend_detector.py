from Trend.trend_detector import detect_trends


def test_detect_trends(monkeypatch):

    # Mock historical data returned from SQL Server
    mock_rows = [
        # CPU: Increasing + degradation + recovery
        ("Azure Monitor", "CPU", 60, "2026-09-01 10:00"),
        ("Azure Monitor", "CPU", 65, "2026-09-01 12:00"),
        ("Azure Monitor", "CPU", 72, "2026-09-01 14:00"),
        ("Azure Monitor", "CPU", 85, "2026-09-01 16:00"),
        ("Azure Monitor", "CPU", 68, "2026-09-01 18:00"),

        # Availability: Decreasing
        ("Azure Monitor", "Availability", 99.8, "2026-09-01 10:00"),
        ("Azure Monitor", "Availability", 94.5, "2026-09-01 16:00")
    ]

    # Replace database call with mock data
    monkeypatch.setattr(
        "Trend.trend_detector.get_historical_metrics",
        lambda: mock_rows
    )

    results = detect_trends()

    # Should detect two metrics
    assert len(results) == 2

    # Find CPU result
    cpu = next(
        result for result in results
        if result["metric"] == "CPU"
    )

    assert cpu["first_value"] == 60
    assert cpu["latest_value"] == 68
    assert cpu["peak_value"] == 85
    assert cpu["minimum_value"] == 60

    assert cpu["trend"] == "Increasing"

    assert cpu["gradual_degradation"] is True
    assert cpu["recovery_detected"] is True

    # Find Availability result
    availability = next(
        result for result in results
        if result["metric"] == "Availability"
    )

    assert availability["first_value"] == 99.8
    assert availability["latest_value"] == 94.5
    assert availability["minimum_value"] == 94.5

    assert availability["trend"] == "Decreasing"