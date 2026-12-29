from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return "Fortune's Capstone Project is ongoing, Thank you Protech. My Flask app is running successfully.", 200

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8000)