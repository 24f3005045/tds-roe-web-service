from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "message": "TDS ROE service is running"
    })


@app.route("/verify", methods=["GET"])
def verify():
    return jsonify({
        "code": "svc-3831c1be64"
    })


if __name__ == "__main__":
    import os
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )
