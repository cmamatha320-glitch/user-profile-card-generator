from flask import Flask, render_template, request, jsonify
from urllib.parse import urlparse

app = Flask(__name__)

MAX_BIO_LENGTH = 300

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/profile", methods=["POST"])
def create_profile():
    data = request.get_json(silent=True) or {}

    name = str(data.get("name", "")).strip()
    bio = str(data.get("bio", "")).strip()
    image_url = str(data.get("image_url", "")).strip()

    if not name or not bio or not image_url:
        return jsonify({"error": "Name, bio, and image URL are required."}), 400

    if len(bio) > MAX_BIO_LENGTH:
        return jsonify({"error": f"Bio must be {MAX_BIO_LENGTH} characters or fewer."}), 400

    parsed_url = urlparse(image_url)
    if parsed_url.scheme != "https" or not parsed_url.netloc:
        return jsonify({"error": "Image URL must be a valid URL starting with https://."}), 400

    profile = {
        "name": name,
        "bio": bio,
        "image_url": image_url
    }
    return jsonify({"message": "Profile created successfully.", "profile": profile}), 200

if __name__ == "__main__":
    app.run(debug=True)
