from product_data import products
from ai import ask_ai


def show_menu():
    print("\n" + "=" * 50)
    print("PRODUCT MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1. View all products")
    print("2. View product by ID")
    print("3. Add product")
    print("4. Update product")
    print("5. Delete product")
    print("6. Search product by category")
    print("7. Generate AI product description")
    print("0. Exit")


def view_all_products():
    print("\nALL PRODUCTS")
    print("-" * 80)

    if not products:
        print("No products found.")
        return

    for product in products:
        print(
            f'ID: {product["id"]} | '
            f'Name: {product["name"]} | '
            f'Category: {product["category"]} | '
            f'Brand: {product["brand"]} | '
            f'Price: ₹{product["price"]} | '
            f'Stock: {product["stock"]}'
        )


def find_product(product_id):
    for product in products:
        if product["id"] == product_id:
            return product

    return None


def view_product_by_id():
    try:
        product_id = int(input("Enter product ID: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    product = find_product(product_id)

    if product:
        print("\nProduct found:")
        print(product)
    else:
        print("Product not found.")


def add_product():
    print("\nADD NEW PRODUCT")

    name = input("Enter product name: ")
    category = input("Enter category: ")
    brand = input("Enter brand: ")

    try:
        price = float(input("Enter price: "))
        stock = int(input("Enter stock quantity: "))
    except ValueError:
        print("Price and stock must be numbers.")
        return

    if products:
        new_id = max(product["id"] for product in products) + 1
    else:
        new_id = 1

    new_product = {
        "id": new_id,
        "name": name,
        "category": category,
        "brand": brand,
        "price": price,
        "stock": stock
    }

    products.append(new_product)

    print("Product added successfully.")
    print(new_product)


def update_product():
    try:
        product_id = int(input("Enter product ID to update: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    product = find_product(product_id)

    if not product:
        print("Product not found.")
        return

    print("Press Enter to keep the old value.")

    name = input(f'Product name [{product["name"]}]: ')
    category = input(f'Category [{product["category"]}]: ')
    brand = input(f'Brand [{product["brand"]}]: ')
    price = input(f'Price [{product["price"]}]: ')
    stock = input(f'Stock [{product["stock"]}]: ')

    if name:
        product["name"] = name

    if category:
        product["category"] = category

    if brand:
        product["brand"] = brand

    if price:
        try:
            product["price"] = float(price)
        except ValueError:
            print("Invalid price. Old price kept.")

    if stock:
        try:
            product["stock"] = int(stock)
        except ValueError:
            print("Invalid stock. Old stock kept.")

    print("Product updated successfully.")
    print(product)


def delete_product():
    try:
        product_id = int(input("Enter product ID to delete: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    product = find_product(product_id)

    if not product:
        print("Product not found.")
        return

    products.remove(product)

    print("Product deleted successfully.")


def search_by_category():
    category = input("Enter category name: ").strip().lower()

    matching_products = []

    for product in products:
        if product["category"].lower() == category:
            matching_products.append(product)

    if not matching_products:
        print("No products found in this category.")
        return

    print("\nMatching products:")

    for product in matching_products:
        print(
            f'ID: {product["id"]} | '
            f'Name: {product["name"]} | '
            f'Price: ₹{product["price"]}'
        )


def generate_ai_description():
    try:
        product_id = int(input("Enter product ID: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    product = find_product(product_id)

    if not product:
        print("Product not found.")
        return

    print("\nGenerating AI description...\n")

    description = ask_ai(product)

    print(description)


def main():
    while True:
        show_menu()

        choice = input("\nEnter your choice: ")

        if choice == "1":
            view_all_products()

        elif choice == "2":
            view_product_by_id()

        elif choice == "3":
            add_product()

        elif choice == "4":
            update_product()

        elif choice == "5":
            delete_product()

        elif choice == "6":
            search_by_category()

        elif choice == "7":
            generate_ai_description()

        elif choice == "0":
            print("Application closed.")
            break

        else:
            print("Invalid choice. Please select from 0 to 7.")


if __name__ == "__main__":
    main()