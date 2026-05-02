from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

# Load JSON data
with open("data.json", "r") as f:
    data = json.load(f)

# ✅ ROOT ROUTE (IMPORTANT FIX)
@app.route("/")
def home():
    return jsonify({
        "status": "API Running",
        "usage": "/lookup?number=9876543210"
    })

# Lookup API
@app.route("/lookup")
def lookup():
    number = request.args.get("number")

    if not number:
        return jsonify({"status": "error", "message": "number required"})

    if number in data:
        return jsonify({
            "status": "success",
            "number": number,
            "data": data[number]
        })

    return jsonify({"status": "not_found"})

# Render fix
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)