\# Product Management System with Groq AI



A Python-based product inventory management application that supports complete CRUD operations through both a command-line interface and a browser-based Gradio interface.



The application manages electronics products using Python dictionaries and integrates the Groq API to generate professional product descriptions with generative AI.



\## Features



\* View all available products

\* View a product by its unique ID

\* Add new products

\* Update existing product details

\* Delete products

\* Search products by name, brand, or category

\* Display inventory statistics

\* Identify low-stock products

\* Calculate total inventory value

\* Generate AI-powered product descriptions using Groq

\* Use either a terminal interface or a Gradio web interface

\* Protect API credentials using environment variables



\## Technologies Used



\* Python

\* Gradio

\* Groq API

\* Pandas

\* python-dotenv

\* Python dictionaries and lists

\* Git and GitHub



\## Project Structure



```text

product-management/

├── app.py

├── gui.py

├── ai.py

├── product\_data.py

├── requirements.txt

├── .env.example

├── .gitignore

└── README.md

```



\### File Descriptions



| File               | Purpose                                                   |

| ------------------ | --------------------------------------------------------- |

| `app.py`           | Runs the command-line product management application      |

| `gui.py`           | Runs the browser-based Gradio interface                   |

| `ai.py`            | Connects the application to the Groq API                  |

| `product\_data.py`  | Stores the initial electronics product dictionaries       |

| `requirements.txt` | Contains the required Python packages                     |

| `.env.example`     | Shows the required environment-variable format            |

| `.gitignore`       | Prevents secret and unnecessary files from being uploaded |

| `README.md`        | Provides project documentation and setup instructions     |



\## CRUD Operations



CRUD represents the four primary data-management operations:



| Operation | Meaning              | Application Feature        |

| --------- | -------------------- | -------------------------- |

| Create    | Add new data         | Add a new product          |

| Read      | Retrieve data        | View or search products    |

| Update    | Modify existing data | Update product information |

| Delete    | Remove data          | Delete a product           |



\## Product Data Structure



Each product is represented as a Python dictionary:



```python

{

&#x20;   "id": 1,

&#x20;   "name": "Nova X1 Smartphone",

&#x20;   "category": "Mobile",

&#x20;   "brand": "NovaTech",

&#x20;   "price": 24999,

&#x20;   "stock": 20

}

```



All product dictionaries are stored inside a Python list.



\## Installation



\### 1. Clone the repository



```bash

git clone https://github.com/Mousam098/Product\_Manegment\_System-.git

cd Product\_Manegment\_System-

```



\### 2. Create a virtual environment



On Windows:



```bash

python -m venv venv

```



\### 3. Activate the virtual environment



Using Command Prompt:



```bash

venv\\Scripts\\activate

```



Using PowerShell:



```powershell

.\\venv\\Scripts\\Activate.ps1

```



\### 4. Install the required packages



```bash

python -m pip install -r requirements.txt

```



\## Groq API Configuration



The application requires a Groq API key for AI-generated product descriptions.



Create a file named `.env` in the project root:



```env

GROQ\_API\_KEY=your\_actual\_groq\_api\_key

```



Do not upload the `.env` file or expose the API key publicly.



The repository contains `.env.example` only to demonstrate the required variable name.



\## Running the Command-Line Application



Run:



```bash

python app.py

```



The terminal menu provides options to:



```text

1\. View all products

2\. View product by ID

3\. Add product

4\. Update product

5\. Delete product

6\. Search product by category

7\. Generate AI product description

0\. Exit

```



\## Running the Gradio Application



Run:



```bash

python gui.py

```



The application will start locally at:



```text

http://127.0.0.1:7860

```



The browser interface includes:



\* Inventory summary cards

\* Product table

\* Product search

\* Add-product form

\* Update-product form

\* Delete-product operation

\* Groq AI description generator



\## AI Description Generation



The application sends product information to a Groq-hosted language model.



Example input:



```text

Product: Nova X1 Smartphone

Category: Mobile

Brand: NovaTech

Price: ₹24,999

Stock: 20

```



The model generates a concise professional description suitable for product listings or inventory presentations.



\## Security



The project uses the following security practices:



\* Groq credentials are stored in `.env`

\* `.env` is excluded through `.gitignore`

\* `.env.example` contains only a placeholder

\* The API key is loaded using `python-dotenv`

\* Secret credentials are not hardcoded in Python files



If an API key is accidentally uploaded publicly, it should be revoked immediately and replaced with a new key.



\## Current Data Limitation



The current project stores products in a Python list.



Products added, updated, or deleted during execution remain available only while the application is running. Restarting the application restores the original product list from `product\_data.py`.



Future versions can use:



\* JSON files

\* SQLite

\* MySQL

\* PostgreSQL

\* Supabase



\## Future Improvements



\* Persistent database integration

\* User authentication

\* Product-image uploads

\* Sales and stock analytics

\* Downloadable CSV reports

\* Low-stock notifications

\* Product-category charts

\* Cloud deployment

\* REST API integration

\* Improved role-based access control



\## Author



\*\*Mousom Koley\*\*



\* GitHub: \[Mousam098](https://github.com/Mousam098)



\## License



This project is intended for educational and portfolio purposes.



