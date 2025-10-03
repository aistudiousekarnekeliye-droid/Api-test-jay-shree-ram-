import os
from flask import Flask, jsonify
import requests
import json

app = Flask(__name__)

GAME_RESULT_URL = os.environ.get("GAME_RESULT_URL", "https://www.jalwagames8.com/#/saasLottery/WinGo?gameCode=WinGo_30S&lottery=WinGo")
JSON_FILE = "game_results.json"

@app.route("/update", methods=["GET"])
def update_results():
    try:
        r = requests.get(GAME_RESULT_URL, timeout=10)
        r.raise_for_status()
        data = r.json()
    except Exception as e:
        return jsonify({"status": "error", "message": f"fetch failed: {e}"}), 500

    try:
        if os.path.exists(JSON_FILE):
            with open(JSON_FILE, "r") as f:
                results = json.load(f)
        else:
            results = []
    except Exception:
        results = []

    results.append(data)
    with open(JSON_FILE, "w") as f:
        json.dump(results, f, indent=2)

    return jsonify({"status": "success", "new_result": data})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))