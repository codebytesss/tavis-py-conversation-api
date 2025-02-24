import requests

url = "https://tavusapi.com/v2/videos"

payload = {
    "replica_id": "r084238898",
    "script": "create a video on topic of AI explaining the concepts of machine learning and deep learning in detail with examples",
    "video_name": "AI video",
    "callback_url": "https://14aa-182-184-133-151.ngrok-free.app/webhook"  
}


headers = {
    "x-api-key": "ac84a67627354c2e849730f97181fd03",
    "Content-Type": "application/json",
    
}


response = requests.request("POST", url, json=payload, headers=headers)

print(response.json())  


# import requests

# video_id = "d9ac4a2db3"  # Replace with your actual video ID
# url = f"https://tavusapi.com/v2/videos/{video_id}"

# headers = {
#     "x-api-key": "86fce37e0cf8485c90b8ec08f2a4c97c",
#     "Content-Type": "application/json"
# }

# response = requests.get(url, headers=headers)

# print(response.json())  # This will show the current video status
