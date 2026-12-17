from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient
import os

app = Flask(__name__)

mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
client = MongoClient(mongo_uri, serverSelectionTimeoutMS=3000)

db = client["chaistall"]
orders = db["orders"]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/order", methods=["POST"])
def place_order():
    data = request.json

    order = {
        "customer": data["customer"],
        "chai": data["chai"],
        "quantity": int(data["quantity"])
    }

    orders.insert_one(order)

    return jsonify({
        "message": "Order placed successfully!"
    }), 201

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)