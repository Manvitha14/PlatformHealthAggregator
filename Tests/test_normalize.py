from Normalizer.normalize import normalize


def test_normalize_creates_all_records():

    # Sample synthetic Azure Monitor data
    monitor = {
        "cpu": 72,
        "memory": 58,
        "availability": 99.8,
        "disk": 45,
        "timestamp": "2026-07-13T10:00:00"
    }

    # Sample synthetic Application Insights data
    app = {
        "failedRequests": 2,
        "exceptions": 1,
        "responseTime": 210,
        "timestamp": "2026-07-13T10:00:00"
    }

    # Sample synthetic HTTP Probe data
    probe = {
        "statusCode": 200,
        "responseTime": 150,
        "availability": "Available"
    }

    # Run normalization
    result = normalize(monitor, app, probe)

    # Expected:
    # 4 Azure Monitor + 3 Application Insights + 3 HTTP Probe
    assert len(result) == 10


def test_http_probe_availability_available():

    monitor = {
        "cpu": 50,
        "memory": 40,
        "availability": 99,
        "disk": 30,
        "timestamp": "2026-07-13T10:00:00"
    }

    app = {
        "failedRequests": 0,
        "exceptions": 0,
        "responseTime": 100,
        "timestamp": "2026-07-13T10:00:00"
    }

    probe = {
        "statusCode": 200,
        "responseTime": 100,
        "availability": "Available"
    }

    result = normalize(monitor, app, probe)

    # Last record should be HTTP Probe Availability = 100
    assert result[-1][0] == "HTTP Probe"
    assert result[-1][1] == "Availability"
    assert result[-1][2] == 100


def test_http_probe_availability_unavailable():

    monitor = {
        "cpu": 50,
        "memory": 40,
        "availability": 99,
        "disk": 30,
        "timestamp": "2026-07-13T10:00:00"
    }

    app = {
        "failedRequests": 0,
        "exceptions": 0,
        "responseTime": 100,
        "timestamp": "2026-07-13T10:00:00"
    }

    probe = {
        "statusCode": 500,
        "responseTime": 0,
        "availability": "Unavailable"
    }

    result = normalize(monitor, app, probe)

    # HTTP Probe Availability should become 0
    assert result[-1][0] == "HTTP Probe"
    assert result[-1][1] == "Availability"
    assert result[-1][2] == 0