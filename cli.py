import requests

BASE_URL = "http://127.0.0.1:5000"


def view_inventory():
    try:
        response = requests.get(f"{BASE_URL}/inventory", timeout=5)
    except requests.RequestException:
        print("Unable to connect to the server")
        return

    if response.status_code == 200:
        items = response.json()
        print("\nInventory:")

        for item in items:
            print("----------------------")
            print("ID:", item["id"])
            print("Name:", item["product_name"])
            print("Brand:", item["brand"])
            print("Quantity:", item["quantity"])
            print("Price:", item["price"])
    else:
        print("Unable to fetch inventory")


def add_product():
    print("\nAdd New Product")

    try:
        quantity = int(input("Quantity: "))
        price = float(input("Price: "))
    except ValueError:
        print("Please enter valid numeric values")
        return

    product = {
        "product_name": input("Product name: "),
        "brand": input("Brand: "),
        "barcode": input("Barcode: "),
        "quantity": quantity,
        "price": price,
    }

    try:
        response = requests.post(f"{BASE_URL}/inventory", json=product, timeout=5)
    except requests.RequestException:
        print("Unable to connect to the server")
        return

    if response.status_code == 201:
        print("Product saved")
    else:
        print("Can't save product")


def update_product():
    item_id = input("Enter product ID to update: ")

    try:
        price = float(input("New price: "))
        quantity = int(input("New quantity: "))
    except ValueError:
        print("Enter valid numeric values")
        return

    data = {"price": price, "quantity": quantity}

    try:
        response = requests.patch(f"{BASE_URL}/inventory/{item_id}", json=data, timeout=5)
    except requests.RequestException:
        print("Unable to connect to the server")
        return

    if response.status_code == 200:
        print("Item updated")
    else:
        print("Product not found")


def delete_product():
    item_id = input("Enter product ID to delete: ")

    try:
        response = requests.delete(f"{BASE_URL}/inventory/{item_id}", timeout=5)
    except requests.RequestException:
        print("Unable to connect to the server")
        return

    if response.status_code == 200:
        print("Product deleted")
    else:
        print("Product not found")


def search_product():
    barcode = input("Enter barcode: ")

    try:
        response = requests.get(f"{BASE_URL}/search/{barcode}", timeout=5)
    except requests.RequestException:
        print("Unable to connect to the server")
        return

    if response.status_code == 200:
        product = response.json()
        print("\nProduct Found")
        print("----------------")
        print("Name:", product["product_name"])
        print("Brand:", product["brand"])
        print("Ingredients:", product["ingredients"])
    else:
        print("Product not found")


def menu():
    while True:
        print("\n Naivas Inventory  System ")
        print("1. View Inventory")
        print("2. Add Product")
        print("3. Update Product")
        print("4. Delete Product")
        print("5. Search OpenFoodFacts")
        print("6. Exit")

        choice = input("Choose option by use of 1-6: ")

        if choice == "1":
            view_inventory()
        elif choice == "2":
            add_product()
        elif choice == "3":
            update_product()
        elif choice == "4":
            delete_product()
        elif choice == "5":
            search_product()
        elif choice == "6":
            print("Thankyou for shopping with Naivas")
            break
        else:
            print("Invalid option")


if __name__ == "__main__":
    menu()