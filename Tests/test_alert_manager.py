from Alerts.alert_manager import generate_alerts


def test_generate_alerts():

    trends = [
        {
            "metric": "CPU",
            "peak_value": 85,
            "latest_value": 68,
            "gradual_degradation": True,
            "recovery_detected": True
        }
    ]

    alerts = generate_alerts(
        trends,
        "Warning"
    )

    assert len(alerts) == 3

    assert alerts[0]["severity"] == "Warning"
    assert alerts[0]["type"] == "Platform Health"

    assert alerts[1]["severity"] == "Warning"
    assert alerts[1]["type"] == "Historical Degradation"

    assert alerts[2]["severity"] == "Info"
    assert alerts[2]["type"] == "Recovery"