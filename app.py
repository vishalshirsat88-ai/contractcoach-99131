
import os
from flask import Flask

app = Flask(__name__)

port = int(os.environ.get("PORT", 5000))

@app.route("/", methods=["GET"])
def index():
    return "ContractCoach - AI-driven contract negotiation and coaching tool"

@app.route("/negotiate", methods=["POST"])
def negotiate():
    return "Contract negotiation in progress..."

@app.route("/coach", methods=["GET"])
def coach():
    return "Contract coaching available..."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=port)

