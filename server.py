from flask import Flask, request, jsonify

app = Flask(__name__)

# Store video statuses
video_status = {}

@app.route('/webhook', methods=['POST', 'GET'])  # Allow both POST & GET
def tavus_webhook():
    if request.method == 'GET':
        return jsonify({"message": "Webhook is working! Send a POST request to receive updates."}), 200

    if request.method == 'POST':
        data = request.json
        print("Received webhook:", data)  # Log for debugging

        # Extract video information
        video_id = data.get("video_id")
        status = data.get("status")

        # Update status in the dictionary
        video_status[video_id] = status

        # Handle different statuses
        if status == "ready":
            print(f"✅ Video {video_id} is created and in the queue.")
        elif status == "queued":
            print(f"⚙️ Video {video_id} is processing.")
        elif status == "failed":
            print(f"❌ Video {video_id} failed. Reason: {data.get('error_message')}")

        return jsonify({"message": "Webhook received"}), 200

if __name__ == '__main__':
    app.run(port=5000, debug=True)
