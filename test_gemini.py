import requests

API_KEY = "YOUR_REAL_API_KEY"
url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={API_KEY}"

payload = {
    "contents": [
        {"parts": [{"text": "Hello Gemini! Please respond with a short message."}]}
    ]
}

response = requests.post(url, json=payload)
print(response.status_code)
print(response.text)
