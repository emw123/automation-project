import requests
from config import OPENAI_API_KEY

def generate_ai_insights(summary):
    if not OPENAI_API_KEY:
        return "No API key provided. Skipping AI insights."

    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "user", "content": f"Give 3 actionable business insights from this data:\n{summary}"}
        ]
    }

    response = requests.post(url, headers=headers, json=data)

    # Check for errors before accessing 'choices'
    resp_json = response.json()
    if "choices" not in resp_json:
        print("OpenAI API returned an error:")
        print(resp_json)
        return "AI insights could not be generated due to API error."

    result = resp_json["choices"][0]["message"]["content"]

    # Save AI insights
    with open("ai_insights.txt", "w") as f:
        f.write(result)

    return result