def generate_alerts(trends, health_state):

    alerts = []

    # 1. Platform health alert
    if health_state == "Critical":
        alerts.append({
            "severity": "Critical",
            "type": "Platform Health",
            "message": "Platform health is critical. Immediate investigation required."
        })

    elif health_state == "Down":
        alerts.append({
            "severity": "Critical",
            "type": "Platform Health",
            "message": "Platform is down. Immediate recovery action required."
        })

    elif health_state == "Warning":
        alerts.append({
            "severity": "Warning",
            "type": "Platform Health",
            "message": "Platform health is degraded. Investigation is recommended."
        })

    # 2. Historical degradation alerts
    for trend in trends:

        if (
            trend["gradual_degradation"]
            and not trend["recovery_detected"]
        ):
            alerts.append({
                "severity": "Warning",
                "type": "Historical Degradation",
                "message": (
                    f"{trend['metric']} shows a gradual degradation pattern. "
                    f"Peak value: {trend['peak_value']}, "
                    f"Latest value: {trend['latest_value']}."
                )
            })

    # 3. Recovery notifications
    for trend in trends:

        if trend["recovery_detected"]:
            alerts.append({
                "severity": "Info",
                "type": "Recovery",
                "message": (
                    f"{trend['metric']} shows recovery after a previous spike. "
                    f"Peak value: {trend['peak_value']}, "
                    f"Latest value: {trend['latest_value']}."
                )
            })

    return alerts