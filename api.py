from flask import Flask, request, jsonify
from utils import sha256_hash, bcrypt_hash

app = Flask(__name__)

@app.route("/sha256", methods=["POST"])
def sha256_route():
    data = request.get_json()

    if not data or "text" not in data:
        return {"error": "Missing 'text' field"}, 400

    return jsonify({
        "hash": sha256_hash(data["text"])
    })


@app.route("/bcrypt", methods=["POST"])
def bcrypt_route():
    data = request.get_json()

    if not data or "text" not in data:
        return {"error": "Missing 'text' field"}, 400

    return jsonify({
        "hash": str(bcrypt_hash(data["text"]))
    })


if __name__ == "__main__":
    print("API running on http://127.0.0.1:5000")
    app.run(debug=True)