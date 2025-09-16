import logging
from flask import Flask, request, jsonify

app = Flask(__name__)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

@app.route("/test_webhook", methods=["POST"])
def test_webhook():
    data = request.get_json(force=True, silent=True)
    logger.info(f"Payload ricevuto: {data}")
    return jsonify({"status": "ok", "received": data}), 200

@app.route("/health", methods=["GET"])
def health():
    return "ok", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
