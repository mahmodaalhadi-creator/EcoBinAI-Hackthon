from flask import Flask, request, jsonify
import random

app = Flask(__name__)


users = {
    "user1": {"points": 0}
}


bins = [
    {"id": 1, "location": "Main Street 12"},
    {"id": 2, "location": "City Park"},
    {"id": 3, "location": "Mall Entrance"}
]

# -----------------------------
# 1. QR SCAN (User Identification)
# -----------------------------
@app.route("/scan_qr", methods=["POST"])
def scan_qr():
    data = request.json
    user_id = data.get("user_id")
    
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    return jsonify({"message": "QR valid", "user_id": user_id})


# -----------------------------
# 2. CLASSIFY PLASTIC (Mock AI)
# -----------------------------
@app.route("/check_plastic", methods=["POST"])
def check_plastic():
    # Mock AI model (random result)
    result = random.choice(["Recyclable", "Not Recyclable"])
    return jsonify({"plastic_status": result})


# -----------------------------
# 3. NEAREST BIN
# -----------------------------
@app.route("/nearest_bin", methods=["GET"])
def nearest_bin():
    nearest = random.choice(bins)
    return jsonify({"nearest_bin": nearest})


# -----------------------------
# 4. REWARD USER
# -----------------------------
@app.route("/reward", methods=["POST"])
def reward():
    data = request.json
    user_id = data.get("user_id")
    status = data.get("plastic_status")

    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    if status == "Recyclable":
        users[user_id]["points"] += 10
        return jsonify({"message": "Reward added", "points": users[user_id]["points"]})
    else:
        return jsonify({"message": "No reward given", "points": users[user_id]["points"]})


# -----------------------------
# 5. GET USER INFO
# -----------------------------
@app.route("/user/<user_id>", methods=["GET"])
def get_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    return jsonify({"user_id": user_id, "points": users[user_id]["points"]})


if __name__ == "__main__":
    app.run(debug=True)
