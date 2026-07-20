import requests


def fetch_product_from_api(barcode):
    url = f"https://world.openfoodfacts.net/api/v3.6/product/{barcode}.json"

    try:
        response = requests.get(url, auth=("off", "off"), timeout=10)

        if response.status_code != 200:
            return None

        data = response.json()

        if data.get("status") != 1:
            return None

        product_data = data.get("product", {})

        return {
            "product_name": product_data.get("product_name", "Unknown"),
            "brand": product_data.get("brands", "Unknown"),
            "ingredients": product_data.get("ingredients_text", "Not available"),
            "barcode": barcode,
        }

    except requests.exceptions.RequestException:
        return None