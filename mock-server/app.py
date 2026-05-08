import json
import os
from flask import Flask, jsonify, request, abort

app = Flask(__name__)

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "customers.json")

with open(DATA_FILE, "r") as f:
    CUSTOMERS = json.load(f)


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


@app.route("/api/customers", methods=["GET"])
def get_customers():
    page = int(request.args.get("page", 1))
    limit = int(request.args.get("limit", 10))

    start = (page - 1) * limit
    end = start + limit
    paginated = CUSTOMERS[start:end]

    return jsonify({
        "data": paginated,
        "total": len(CUSTOMERS),
        "page": page,
        "limit": limit
    })


@app.route("/api/customers/<customer_id>", methods=["GET"])
def get_customer(customer_id):
    customer = next((c for c in CUSTOMERS if c["customer_id"] == customer_id), None)
    if customer is None:
        abort(404, description=f"Customer {customer_id} not found")
    return jsonify(customer)


@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": str(e)}), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
