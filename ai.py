import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()


def ask_ai(product):
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return "Groq API key is missing from the .env file."

    client = Groq(api_key=api_key)

    prompt = f"""
Create a short professional product description for this electronics product.

Product name: {product["name"]}
Category: {product["category"]}
Brand: {product["brand"]}
Price: ₹{product["price"]}
Stock: {product["stock"]}

Write only 3 to 4 lines.
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content

    except Exception as error:
        return f"AI error: {error}"