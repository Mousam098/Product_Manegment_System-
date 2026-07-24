# Product Management System with Gradio and Groq AI

A Python-based inventory management application with complete CRUD functionality, a command-line interface, a Gradio web interface, inventory analytics, and AI-powered product description generation using the Groq API.

---

## Table of Contents

* [Project Overview](#project-overview)
* [Project Objectives](#project-objectives)
* [Key Features](#key-features)
* [Technologies Used](#technologies-used)
* [Project Structure](#project-structure)
* [System Architecture](#system-architecture)
* [Data Flow Diagram](#data-flow-diagram)

  * [DFD Level 0](#dfd-level-0)
  * [DFD Level 1](#dfd-level-1)
* [Application Workflow](#application-workflow)
* [Product Data Structure](#product-data-structure)
* [Installation](#installation)
* [Environment Configuration](#environment-configuration)
* [Running the Application](#running-the-application)
* [Security](#security)
* [Current Limitations](#current-limitations)
* [Future Improvements](#future-improvements)
* [Author](#author)

---

## Project Overview

The **Product Management System** is a Python application developed to manage electronic product inventory.

The system provides two interfaces:

1. A command-line interface using `app.py`
2. A browser-based graphical interface using `gui.py`

Users can perform complete CRUD operations, search product records, monitor stock information, calculate inventory statistics, and generate professional product descriptions using the Groq AI API.

Product records are currently stored in a Python list of dictionaries inside `product_data.py`.

---

## Project Objectives

The primary objectives of this project are:

* Implement complete Create, Read, Update, and Delete operations
* Build a browser-based user interface with Gradio
* Maintain a separate command-line interface
* Search products by ID, name, brand, or category
* Calculate product and inventory statistics
* Generate AI-based product descriptions
* Protect API keys using environment variables
* Apply modular Python programming practices
* Demonstrate Git and GitHub version-control workflows

---

## Key Features

### Product Management

* View all products
* View an individual product by ID
* Add a new product
* Update an existing product
* Delete a product
* Search by product name
* Search by category
* Search by brand

### Inventory Dashboard

* Display total number of products
* Display total available stock
* Calculate total inventory value
* Identify low-stock products
* Show product records in tabular format

### Groq AI Integration

* Select a product
* Prepare a prompt using product information
* Send the prompt to the Groq API
* Generate a professional product description
* Display the generated description in the interface

### User Interfaces

* Command-line interface
* Gradio browser interface
* Dashboard cards
* Product-management forms
* Search interface
* AI description generator

---

## Technologies Used

| Technology    | Purpose                               |
| ------------- | ------------------------------------- |
| Python        | Core application development          |
| Gradio        | Browser-based graphical interface     |
| Groq API      | AI product-description generation     |
| Pandas        | Product table and data representation |
| python-dotenv | Environment-variable loading          |
| Git           | Version control                       |
| GitHub        | Source-code hosting                   |

---

## Project Structure

```text
product-management/
│
├── docs/
│   ├── system-architecture.png
│   ├── dfd-level-0.png
│   └── dfd-level-1.png
│
├── app.py
├── gui.py
├── ai.py
├── product_data.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
└── README.md
```

### File Descriptions

| File               | Description                                                |
| ------------------ | ---------------------------------------------------------- |
| `app.py`           | Contains the command-line product management system        |
| `gui.py`           | Contains the Gradio web interface                          |
| `ai.py`            | Handles communication with the Groq API                    |
| `product_data.py`  | Contains the initial product records                       |
| `requirements.txt` | Lists required Python packages                             |
| `.env`             | Stores the private Groq API key locally                    |
| `.env.example`     | Shows the required environment variable format             |
| `.gitignore`       | Prevents private and unnecessary files from being uploaded |
| `docs/`            | Stores system architecture and DFD images                  |
| `README.md`        | Contains complete project documentation                    |

> The `.env` file is excluded from GitHub and must never be uploaded.

---

# System Architecture

The system architecture shows how the user interfaces, product-management functions, data module, AI module, and Groq API communicate.

<p align="center">
  <img src="docs/system-architecture.png" alt="Product Management System Architecture" width="900">
</p>

### Architecture Components

#### 1. User

The user interacts with the application through either:

* The command-line interface
* The Gradio web interface

#### 2. Command-Line Interface

The command-line interface is implemented in `app.py`.

It provides menu-based access to:

* View products
* Add products
* Update products
* Delete products
* Search products
* Generate AI descriptions

#### 3. Gradio Web Interface

The browser-based interface is implemented in `gui.py`.

It provides graphical components such as:

* Buttons
* Text fields
* Number fields
* Tables
* Dropdown menus
* Dashboard cards
* Result messages

#### 4. Product Management Logic

The product-management functions process user requests and perform CRUD operations.

#### 5. Product Data Store

The current data store is a Python list of dictionaries located in `product_data.py`.

#### 6. AI Module

The `ai.py` module:

* Loads the Groq API key
* Creates the Groq client
* Prepares the AI prompt
* Sends the prompt to Groq
* Returns the generated description

#### 7. Groq API

The Groq API processes the product prompt and returns an AI-generated product description.

---

# Data Flow Diagram

A Data Flow Diagram shows how information moves between the user, application processes, data storage, and external services.

---

## DFD Level 0

The Level 0 DFD represents the complete Product Management System as one central process.

<p align="center">
  <img src="docs/dfd-level-0.png" alt="Product Management System DFD Level 0" width="900">
</p>

### External Entities

#### User

The user sends:

* Product information
* Product ID
* Search criteria
* CRUD requests
* AI-description requests

#### Groq AI API

The Groq API receives product details and returns an AI-generated description.

### Main Process

The main process is:

```text
0.0 Product Management System
```

It accepts requests from the user, accesses product information, communicates with the Groq API, and returns results.

### Data Store

The data store contains:

```text
D1 Product Records
```

### Main Data Flows

| Source                    | Destination               | Data Flow                                                   |
| ------------------------- | ------------------------- | ----------------------------------------------------------- |
| User                      | Product Management System | Product details and operation request                       |
| Product Management System | User                      | Product data, status message, statistics, or AI description |
| Product Management System | Product Records           | Create, read, update, or delete request                     |
| Product Records           | Product Management System | Stored product information                                  |
| Product Management System | Groq API                  | Product prompt                                              |
| Groq API                  | Product Management System | Generated product description                               |

---

## DFD Level 1

The Level 1 DFD divides the Product Management System into its major internal processes.

<p align="center">
  <img src="docs/dfd-level-1.png" alt="Product Management System DFD Level 1" width="1000">
</p>

### Level 1 Processes

#### 1.0 View Products

This process retrieves all product records or an individual product by ID.

**Input:**

* View request
* Product ID

**Output:**

* Product list
* Individual product details
* Product-not-found message

---

#### 2.0 Add Product

This process validates the entered product information and adds a new product record.

**Input:**

* Product name
* Category
* Brand
* Price
* Stock quantity

**Output:**

* New product record
* Product-added confirmation
* Validation error

---

#### 3.0 Update Product

This process retrieves an existing product and modifies its details.

**Input:**

* Product ID
* Updated product information

**Output:**

* Updated product record
* Update confirmation
* Product-not-found message

---

#### 4.0 Delete Product

This process removes an existing product from the product list.

**Input:**

* Product ID

**Output:**

* Deletion confirmation
* Product-not-found message

---

#### 5.0 Search Products

This process searches product records using entered search criteria.

**Input:**

* Product name
* Category
* Brand
* Search text

**Output:**

* Matching product records
* No-results message

---

#### 6.0 Calculate Inventory Statistics

This process calculates inventory-related information.

**Input:**

* Product records

**Output:**

* Total products
* Total stock
* Total inventory value
* Low-stock product count

The inventory value is calculated using:

```text
Inventory Value = Product Price × Product Stock
```

The total inventory value is:

```text
Total Inventory Value = Sum of all product inventory values
```

---

#### 7.0 Generate AI Description

This process sends product details to the Groq API.

**Input:**

* Product ID
* Product name
* Category
* Brand
* Price
* Stock quantity

**Output:**

* AI-generated product description
* API error message

---

## DFD Level 1 Data Flows

| Process              | Input                         | Data Store or Service | Output                |
| -------------------- | ----------------------------- | --------------------- | --------------------- |
| View Products        | Product ID or view request    | Product Records       | Product details       |
| Add Product          | New product information       | Product Records       | Add confirmation      |
| Update Product       | Product ID and updated values | Product Records       | Updated product       |
| Delete Product       | Product ID                    | Product Records       | Delete confirmation   |
| Search Products      | Search criteria               | Product Records       | Matching products     |
| Inventory Statistics | Product records               | Product Records       | Calculated statistics |
| AI Description       | Product information           | Groq API              | Generated description |

---

# Application Workflow

```text
Start Application
       |
       v
Choose Interface
       |
       +----------------------+
       |                      |
       v                      v
Command-Line Interface    Gradio Interface
       |                      |
       +----------+-----------+
                  |
                  v
          Select Operation
                  |
       +----------+-----------+-----------+-----------+
       |          |           |           |           |
       v          v           v           v           v
      View       Add        Update      Delete      Search
       |          |           |           |           |
       +----------+-----------+-----------+-----------+
                  |
                  v
           Access Product Data
                  |
                  v
          Display Operation Result
                  |
                  v
       Generate AI Description?
             /           \
           Yes            No
            |              |
            v              v
       Call Groq API    Return to Menu
            |
            v
    Display AI Description
            |
            v
       Return to Menu
```

---

# Product Data Structure

Each product is represented as a Python dictionary.

```python
{
    "id": 1,
    "name": "Nova X1 Smartphone",
    "category": "Mobile",
    "brand": "NovaTech",
    "price": 24999,
    "stock": 20
}
```

All product dictionaries are stored inside a Python list.

```python
products = [
    {
        "id": 1,
        "name": "Nova X1 Smartphone",
        "category": "Mobile",
        "brand": "NovaTech",
        "price": 24999,
        "stock": 20
    }
]
```

---

# CRUD Operations

CRUD represents the four primary data-management operations.

| Operation | Meaning                   | Application Function     |
| --------- | ------------------------- | ------------------------ |
| Create    | Add a new record          | Add Product              |
| Read      | Retrieve existing records | View and Search Products |
| Update    | Modify an existing record | Update Product           |
| Delete    | Remove an existing record | Delete Product           |

---

# Installation

## 1. Clone the Repository

```bash
git clone https://github.com/Mousam098/Product_Manegment_System-.git
```

Move into the project directory:

```bash
cd Product_Manegment_System-
```

---

## 2. Create a Virtual Environment

```bash
python -m venv venv
```

---

## 3. Activate the Virtual Environment

### Windows Command Prompt

```cmd
venv\Scripts\activate
```

### Windows PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

### Linux or macOS

```bash
source venv/bin/activate
```

---

## 4. Install Required Packages

```bash
python -m pip install -r requirements.txt
```

---

# Environment Configuration

The application requires a Groq API key for AI-description generation.

## 1. Create a `.env` File

Create a file named:

```text
.env
```

Add:

```env
GROQ_API_KEY=your_actual_groq_api_key
```

Replace `your_actual_groq_api_key` with your real Groq API key.

## 2. Environment Example

The repository includes `.env.example`:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Never place the real API key in `.env.example`.

---

# Running the Application

## Run the Command-Line Interface

```bash
python app.py
```

The command-line menu provides options to:

```text
1. View all products
2. View product by ID
3. Add product
4. Update product
5. Delete product
6. Search products
7. Generate AI description
0. Exit
```

---

## Run the Gradio Interface

```bash
python gui.py
```

The local application will normally open at:

```text
http://127.0.0.1:7860
```

Open this URL in a browser when the application does not open automatically.

---

# Security

The project follows these API-key protection practices:

* The Groq API key is stored inside `.env`
* `.env` is excluded through `.gitignore`
* `.env.example` contains only a placeholder
* The API key is loaded using `python-dotenv`
* The API key is not hardcoded in the Python source code
* The virtual environment is excluded from GitHub

Example `.gitignore` entries:

```gitignore
.env
.env.*
!.env.example

venv/
.venv/

__pycache__/
*.pyc
```

If a real API key is accidentally uploaded to GitHub, it must be revoked immediately and replaced with a new key.

---

# Current Limitations

The current application stores products in a Python list.

This means:

* Added products exist only while the application is running
* Updated records are reset after restarting the program
* Deleted records return after restarting the program
* Multiple users cannot share permanent product data
* The application does not currently include authentication

---

# Future Improvements

Future versions may include:

* SQLite database integration
* MySQL or PostgreSQL support
* User authentication
* Role-based authorization
* Permanent inventory storage
* Product image uploads
* CSV and Excel report exports
* Stock alerts
* Sales management
* Order management
* Product analytics charts
* REST API development
* Docker support
* Cloud deployment
* Automated testing

---

# Author

**Mousom Koley**

GitHub: [Mousam098](https://github.com/Mousam098)

---

# Disclaimer

This project was developed for educational, learning, and portfolio purposes.
