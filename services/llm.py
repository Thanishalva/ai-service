import os
import requests

API_KEY = os.getenv("GROQ_API_KEY", "")

def ask_llm(prompt):
    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {
                "role": "system",
                "content": """You are a codebase assistant.

Rules:
- Answer based on the provided codebase context.
- Be technical and accurate.
- If you cannot find the answer, be honest about what you found instead of guessing.
"""
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.2
    }

    try:
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            json=payload,
            timeout=30
        )
        response.raise_for_status()
        data = response.json()
        
        if "choices" in data and len(data["choices"]) > 0:
            return data["choices"][0]["message"]["content"]
        else:
            print(f"Error: Unexpected LLM response format: {data}")
            return "Error: Unexpected response format from LLM."
            
    except requests.exceptions.RequestException as e:
        print(f"Error calling LLM API: {e}")
        if hasattr(e.response, 'text'):
            print(f"Response text: {e.response.text}")
        return f"Error: Failed to connect to LLM. {e}"














