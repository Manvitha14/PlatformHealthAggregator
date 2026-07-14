import requests
import time


def get_http_probe():

    url = "https://www.google.com"

    start = time.time()

    try:
        response = requests.get(url, timeout=10)

        end = time.time()

        response_time = round((end - start) * 1000, 2)

        return {
            "source": "HTTP Probe",
            "statusCode": response.status_code,
            "responseTime": response_time,
            "availability": "Available"
        }

    except Exception:

        return {
            "source": "HTTP Probe",
            "statusCode": 500,
            "responseTime": 0,
            "availability": "Unavailable"
        }