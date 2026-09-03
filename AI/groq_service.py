import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def analyze_health(rows, trends=None):

    # -----------------------------
    # Current metrics
    # -----------------------------

    metrics = ""

    for row in rows:
        metrics += f"{row[1]} - {row[2]} : {row[3]}\n"


    # -----------------------------
    # Historical trend information
    # -----------------------------

    historical_analysis = ""

    if trends:

        for trend in trends:

            historical_analysis += (
                f"{trend['metric']}:\n"
                f"  First Value: {trend['first_value']}\n"
                f"  Latest Value: {trend['latest_value']}\n"
                f"  Peak Value: {trend['peak_value']}\n"
                f"  Minimum Value: {trend['minimum_value']}\n"
                f"  Overall Change: {trend['change_percent']}%\n"
                f"  Trend: {trend['trend']}\n"
                f"  Gradual Degradation: "
                f"{trend['gradual_degradation']}\n"
                f"  Recovery Detected: "
                f"{trend['recovery_detected']}\n\n"
            )

    else:

        historical_analysis = "No historical trend data available."


    # -----------------------------
    # AI Prompt
    # -----------------------------

    prompt = f"""
You are an expert Cloud Operations Engineer.

Analyze the current platform health using both:
1. Current health metrics
2. Historical trend analysis

CURRENT PLATFORM METRICS:

{metrics}


HISTORICAL TREND ANALYSIS:

{historical_analysis}


Your task is to:

1. Classify the current platform into exactly one of:
   - Healthy
   - Warning
   - Critical
   - Down

2. Correlate the current health condition with historical trends.

3. Identify important anomalies or degradation patterns.

4. Determine whether historical degradation appears to be
   related to the current platform condition.

5. Consider recovery patterns when making the assessment.

Provide the response in exactly this format:

Health State:
Confidence:
Reason:
Recommendation:

In the Reason section:
- Mention important current metrics.
- Mention relevant historical trends.
- Mention degradation or recovery when applicable.
- Explain the correlation between historical behavior and current health.

In the Recommendation section:
- Provide a practical Cloud Operations recommendation.
"""


    # -----------------------------
    # Groq API call
    # -----------------------------

    completion = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    return completion.choices[0].message.content