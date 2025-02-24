import requests

url = "https://tavusapi.com/v2/conversations"

payload = {
    "replica_id": "r4c41453d2",
    "persona_id": "p2fbd605",
    "callback_url": "https://yourwebsite.com/webhook",
    "conversation_name": "Abdul Ma conversation",
    "conversational_context": "You have asked for a demo, I am here to help you with that.",
    "custom_greeting": "Hello, I am Abdul Rehman, how can I help you today?",
    "properties": {
        "max_call_duration": 3600,
        "participant_left_timeout": 60,
        "participant_absent_timeout": 300,
        "enable_recording": True,
        "enable_transcription": True,
        "apply_greenscreen": False,
        "language": "english",
        
    }
}
headers = {
    "x-api-key": "86fce37e0cf8485c90b8ec08f2a4c97c",
    "Content-Type": "application/json"
}

response = requests.request("POST", url, json=payload, headers=headers)

print(response.text)