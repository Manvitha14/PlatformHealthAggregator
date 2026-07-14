import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def analyze_health(rows):

    metrics = ""

    for row in rows:
        metrics += f"{row[1]} - {row[2]} : {row[3]}\n"

    prompt = f"""
You are an expert Cloud Operations Engineer.

Below are the current platform health metrics.

{metrics}

Analyze these metrics.

Classify the platform into exactly one of these states:
- Healthy
- Warning
- Critical
- Down

Provide the response in this format:

Health State:
Confidence:
Reason:
Recommendation:
"""

    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    return completion.choices[0].message.content