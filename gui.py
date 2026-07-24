import pandas as pd
import gradio as gr

from product_data import products
from ai import ask_ai


# These are the column names shown in the product table.
TABLE_HEADERS = [
    "ID",
    "Name",
    "Category",
    "Brand",
    "Price",
    "Stock"
]


def products_to_table():
    """
    Convert the products list into table rows.

    Gradio Dataframe displays data more cleanly when it receives
    a list of rows such as:
    [
        [1, "Phone", "Mobile", "Brand", 20000, 10],
        [2, "Laptop", "Laptop", "Brand", 60000, 5]
    ]
    """

    rows = []

    for product in products:
        row = [
            product["id"],
            product["name"],
            product["category"],
            product["brand"],
            product["price"],
            product["stock"]
        ]

        rows.append(row)

    return rows


def get_statistics():
    """
    Calculate summary information for the dashboard.
    """

    total_products = len(products)

    total_stock = sum(
        product["stock"] for product in products
    )

    inventory_value = sum(
        product["price"] * product["stock"]
        for product in products
    )

    low_stock_count = sum(
        1 for product in products
        if product["stock"] < 10
    )

    return (
        str(total_products),
        str(total_stock),
        f"₹{inventory_value:,.2f}",
        str(low_stock_count)
    )


def refresh_dashboard():
    """
    Refresh the product table and dashboard statistics.
    """

    table = products_to_table()

    total_products, total_stock, inventory_value, low_stock = (
        get_statistics()
    )

    return (
        table,
        total_products,
        total_stock,
        inventory_value,
        low_stock
    )


def find_product(product_id):
    """
    Search for one product by its ID.
    """

    for product in products:
        if product["id"] == product_id:
            return product

    return None


def view_product(product_id):
    """
    Display one product in a readable format.
    """

    if product_id is None:
        return "Please enter a product ID."

    try:
        product_id = int(product_id)
    except ValueError:
        return "Product ID must be a valid number."

    product = find_product(product_id)

    if product is None:
        return "Product not found."

    return f"""
### Product Found

**ID:** {product["id"]}

**Name:** {product["name"]}

**Category:** {product["category"]}

**Brand:** {product["brand"]}

**Price:** ₹{product["price"]:,.2f}

**Stock:** {product["stock"]}
"""


def add_product(name, category, brand, price, stock):
    """
    Create and add a new product.
    """

    name = name.strip()
    category = category.strip()
    brand = brand.strip()

    if not name:
        return "Product name is required.", products_to_table()

    if not category:
        return "Category is required.", products_to_table()

    if not brand:
        return "Brand is required.", products_to_table()

    try:
        price = float(price)
        stock = int(stock)
    except (ValueError, TypeError):
        return (
            "Price and stock must be valid numbers.",
            products_to_table()
        )

    if price < 0:
        return "Price cannot be negative.", products_to_table()

    if stock < 0:
        return "Stock cannot be negative.", products_to_table()

    if products:
        new_id = max(
            product["id"] for product in products
        ) + 1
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

    message = (
        f'Product "{name}" added successfully with ID {new_id}.'
    )

    return message, products_to_table()


def update_product(
    product_id,
    name,
    category,
    brand,
    price,
    stock
):
    """
    Update an existing product.

    Empty input fields keep their existing values.
    """

    try:
        product_id = int(product_id)
    except (ValueError, TypeError):
        return (
            "Enter a valid product ID.",
            products_to_table()
        )

    product = find_product(product_id)

    if product is None:
        return "Product not found.", products_to_table()

    if name and name.strip():
        product["name"] = name.strip()

    if category and category.strip():
        product["category"] = category.strip()

    if brand and brand.strip():
        product["brand"] = brand.strip()

    if price not in (None, ""):
        try:
            price = float(price)

            if price < 0:
                return (
                    "Price cannot be negative.",
                    products_to_table()
                )

            product["price"] = price
        except ValueError:
            return (
                "Price must be a valid number.",
                products_to_table()
            )

    if stock not in (None, ""):
        try:
            stock = int(stock)

            if stock < 0:
                return (
                    "Stock cannot be negative.",
                    products_to_table()
                )

            product["stock"] = stock
        except ValueError:
            return (
                "Stock must be a whole number.",
                products_to_table()
            )

    return (
        f'Product ID {product_id} updated successfully.',
        products_to_table()
    )


def delete_product(product_id):
    """
    Delete a product using its ID.
    """

    try:
        product_id = int(product_id)
    except (ValueError, TypeError):
        return (
            "Enter a valid product ID.",
            products_to_table()
        )

    product = find_product(product_id)

    if product is None:
        return "Product not found.", products_to_table()

    products.remove(product)

    return (
        f'Product "{product["name"]}" deleted successfully.',
        products_to_table()
    )


def search_products(search_text, category):
    """
    Search by product name, brand or category.
    """

    search_text = (search_text or "").strip().lower()
    category = category or "All"

    matching_products = []

    for product in products:
        matches_text = (
            search_text in product["name"].lower()
            or search_text in product["brand"].lower()
            or search_text in product["category"].lower()
        )

        matches_category = (
            category == "All"
            or product["category"].lower() == category.lower()
        )

        if matches_text and matches_category:
            matching_products.append([
                product["id"],
                product["name"],
                product["category"],
                product["brand"],
                product["price"],
                product["stock"]
            ])

    return matching_products


def generate_ai_description(product_id):
    """
    Generate a product description using the Groq API.
    """

    try:
        product_id = int(product_id)
    except (ValueError, TypeError):
        return "Enter a valid product ID."

    product = find_product(product_id)

    if product is None:
        return "Product not found."

    return ask_ai(product)


def load_product_for_update(product_id):
    """
    Load existing product information into the update form.
    """

    try:
        product_id = int(product_id)
    except (ValueError, TypeError):
        return "", "", "", None, None, "Enter a valid product ID."

    product = find_product(product_id)

    if product is None:
        return "", "", "", None, None, "Product not found."

    return (
        product["name"],
        product["category"],
        product["brand"],
        product["price"],
        product["stock"],
        f'Loaded product: {product["name"]}'
    )


custom_css = """
.gradio-container {
    max-width: 1400px !important;
    margin: auto !important;
}

.main-title {
    text-align: center;
    margin-bottom: 8px;
}

.subtitle {
    text-align: center;
    color: #6b7280;
    margin-bottom: 25px;
}

.stat-card {
    border-radius: 16px;
    padding: 10px;
}
"""


with gr.Blocks(
    title="Product Management System"
) as demo:

    gr.Markdown(
        """
        # 🛍️ Product Management System
        """,
        elem_classes=["main-title"]
    )

    gr.Markdown(
        """
        Manage electronics inventory using Python, Gradio and Groq AI.
        """,
        elem_classes=["subtitle"]
    )

    with gr.Row():
        total_products_output = gr.Textbox(
            label="Total Products",
            value=str(len(products)),
            interactive=False,
            elem_classes=["stat-card"]
        )

        total_stock_output = gr.Textbox(
            label="Total Stock",
            value=str(
                sum(product["stock"] for product in products)
            ),
            interactive=False,
            elem_classes=["stat-card"]
        )

        inventory_value_output = gr.Textbox(
            label="Inventory Value",
            value=f'₹{sum(product["price"] * product["stock"] for product in products):,.2f}',
            interactive=False,
            elem_classes=["stat-card"]
        )

        low_stock_output = gr.Textbox(
            label="Low Stock Products",
            value=str(
                sum(
                    1 for product in products
                    if product["stock"] < 10
                )
            ),
            interactive=False,
            elem_classes=["stat-card"]
        )

    refresh_button = gr.Button(
        "🔄 Refresh Dashboard",
        variant="secondary"
    )

    with gr.Tabs():

        with gr.Tab("📦 All Products"):

            product_table = gr.Dataframe(
                headers=TABLE_HEADERS,
                value=products_to_table(),
                datatype=[
                    "number",
                    "str",
                    "str",
                    "str",
                    "number",
                    "number"
                ],
                interactive=False,
                label="Electronics Product Collection"
            )

        with gr.Tab("🔍 Search"):

            with gr.Row():

                search_text = gr.Textbox(
                    label="Search",
                    placeholder="Enter product name, brand or category"
                )

                category_filter = gr.Dropdown(
                    choices=[
                        "All",
                        "Mobile",
                        "Laptop",
                        "Headphone",
                        "Earbuds",
                        "Television",
                        "Camera",
                        "Smartwatch",
                        "Mouse",
                        "Keyboard"
                    ],
                    value="All",
                    label="Category"
                )

            search_button = gr.Button(
                "Search Products",
                variant="primary"
            )

            search_results = gr.Dataframe(
                headers=TABLE_HEADERS,
                value=products_to_table(),
                datatype=[
                    "number",
                    "str",
                    "str",
                    "str",
                    "number",
                    "number"
                ],
                interactive=False,
                label="Search Results"
            )

        with gr.Tab("👁️ View Product"):

            view_id = gr.Number(
                label="Product ID",
                precision=0
            )

            view_button = gr.Button(
                "View Product",
                variant="primary"
            )

            view_output = gr.Markdown()

        with gr.Tab("➕ Add Product"):

            add_name = gr.Textbox(
                label="Product Name",
                placeholder="Example: NovaBook Pro"
            )

            with gr.Row():
                add_category = gr.Textbox(
                    label="Category",
                    placeholder="Example: Laptop"
                )

                add_brand = gr.Textbox(
                    label="Brand",
                    placeholder="Example: NovaTech"
                )

            with gr.Row():
                add_price = gr.Number(
                    label="Price",
                    minimum=0
                )

                add_stock = gr.Number(
                    label="Stock",
                    minimum=0,
                    precision=0
                )

            add_button = gr.Button(
                "Add Product",
                variant="primary"
            )

            add_message = gr.Textbox(
                label="Result",
                interactive=False
            )

        with gr.Tab("✏️ Update Product"):

            update_id = gr.Number(
                label="Product ID",
                precision=0
            )

            load_button = gr.Button(
                "Load Product"
            )

            update_name = gr.Textbox(
                label="Product Name"
            )

            with gr.Row():
                update_category = gr.Textbox(
                    label="Category"
                )

                update_brand = gr.Textbox(
                    label="Brand"
                )

            with gr.Row():
                update_price = gr.Number(
                    label="Price",
                    minimum=0
                )

                update_stock = gr.Number(
                    label="Stock",
                    minimum=0,
                    precision=0
                )

            update_button = gr.Button(
                "Update Product",
                variant="primary"
            )

            update_message = gr.Textbox(
                label="Result",
                interactive=False
            )

        with gr.Tab("🗑️ Delete Product"):

            delete_id = gr.Number(
                label="Product ID",
                precision=0
            )

            delete_button = gr.Button(
                "Delete Product",
                variant="stop"
            )

            delete_message = gr.Textbox(
                label="Result",
                interactive=False
            )

        with gr.Tab("🤖 Groq AI"):

            gr.Markdown(
                """
                Enter a product ID to generate a professional AI product
                description.
                """
            )

            ai_product_id = gr.Number(
                label="Product ID",
                precision=0
            )

            ai_button = gr.Button(
                "Generate AI Description",
                variant="primary"
            )

            ai_output = gr.Markdown()

    refresh_button.click(
        fn=refresh_dashboard,
        inputs=[],
        outputs=[
            product_table,
            total_products_output,
            total_stock_output,
            inventory_value_output,
            low_stock_output
        ]
    )

    search_button.click(
        fn=search_products,
        inputs=[
            search_text,
            category_filter
        ],
        outputs=search_results
    )

    view_button.click(
        fn=view_product,
        inputs=view_id,
        outputs=view_output
    )

    add_button.click(
        fn=add_product,
        inputs=[
            add_name,
            add_category,
            add_brand,
            add_price,
            add_stock
        ],
        outputs=[
            add_message,
            product_table
        ]
    )

    load_button.click(
        fn=load_product_for_update,
        inputs=update_id,
        outputs=[
            update_name,
            update_category,
            update_brand,
            update_price,
            update_stock,
            update_message
        ]
    )

    update_button.click(
        fn=update_product,
        inputs=[
            update_id,
            update_name,
            update_category,
            update_brand,
            update_price,
            update_stock
        ],
        outputs=[
            update_message,
            product_table
        ]
    )

    delete_button.click(
        fn=delete_product,
        inputs=delete_id,
        outputs=[
            delete_message,
            product_table
        ]
    )

    ai_button.click(
        fn=generate_ai_description,
        inputs=ai_product_id,
        outputs=ai_output
    )


if __name__ == "__main__":
    demo.launch(
        inbrowser=True,
        css=custom_css
    )