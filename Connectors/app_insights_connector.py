import json

def get_app_data():
    with open("MockData/app_insights.json") as f:
        return json.load(f)