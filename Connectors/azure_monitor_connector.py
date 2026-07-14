import json

def get_monitor_data():
    with open("MockData/azure_monitor.json") as f:
        return json.load(f)