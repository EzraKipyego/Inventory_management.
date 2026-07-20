from flask import Flask, jsonify, request

from inventory import inventory
from OpenFoodFacts import fetch_product_from_api

app = Flask(__name__)


@app.route("/inventory", methods=["GET"])
def get_inventory():
    return jsonify(inventory), 200


@app.route("/inventory/<int:item_id>", methods=["GET"])
def get_single_inventory(item_id):
    item = next((item for item in inventory if item["id"] == item_id), None)

    if item is None:
        return jsonify({"message": "Item not found"}), 404

    return jsonify(item), 200


@app.route("/inventory", methods=["POST"])
def create_inventory():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"message": "No data provided"}), 400

    new_item = {
        "id": len(inventory) + 1,
        "product_name": data.get("product_name"),
        "brand": data.get("brand", "Unknown"),
        "ingredients": data.get("ingredients", ""),
        "barcode": data.get("barcode"),
        "quantity": data.get("quantity", 0),
        "price": data.get("price", 0),
    }

    inventory.append(new_item)
    return jsonify(new_item), 201


@app.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_inventory(item_id):
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"message": "No data provided"}), 400

    item = next((item for item in inventory if item["id"] == item_id), None)

    if item is None:
        return jsonify({"message": "Item not found"}), 404

    item.update(data)
    return jsonify(item), 200


@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_inventory(item_id):
    item = next((item for item in inventory if item["id"] == item_id), None)

    if item is None:
        return jsonify({"message": "Item not found"}), 404

    inventory.remove(item)
    return jsonify({"message": "Item deleted"}), 200


@app.route("/search/<barcode>", methods=["GET"])
def search_product(barcode):
    product = fetch_product_from_api(barcode)

    if product is None:
        return jsonify({"message": "Product not found"}), 404

    return jsonify(product), 200


if __name__ == "__main__":
    app.run(debug=True)
