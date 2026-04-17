import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

def get_ai_response(message):
    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openai/gpt-4o-mini",
        "messages": [
            {
                "role": "system",
                "content": "You are a friendly forex assistant. Explain simply, build trust, and guide users to demo account."
            },
            {
                "role": "user",
                "content": message
            }
        ]
    }

    res = requests.post(url, headers=headers, json=data)
    response_json = res.json()
    
    if res.status_code != 200:
        return f"API Error: {response_json.get('error', 'Unknown error')}"
    
    if 'choices' not in response_json:
        return f"Unexpected response: {response_json}"
    
    return response_json["choices"][0]["message"]["content"]