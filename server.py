from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route("/gamepasses/<int:user_id>")
def get_gamepasses(user_id):
    url = f"https://apis.roblox.com/game-passes/v1/users/{user_id}/game-passes?count=100"
    response = requests.get(url)
    if response.status_code == 200:
        return jsonify(response.json())
    return jsonify({"error": "Failed to fetch"}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
