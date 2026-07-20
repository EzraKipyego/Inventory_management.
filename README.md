# Inventory Management System

## Project Overview
The Inventory Management System is a Flask-based REST API that allows users to manage inventory items. The project uses a simulated inventory array as temporary storage and integrates with the OpenFoodFacts API to retrieve product information by barcode.

The application also includes a Command Line Interface (CLI) that enables users to interact with the API from the terminal.

---

## Features

- View all inventory items
- View a single inventory item by ID
- Add new inventory items
- Update existing inventory items
- Delete inventory items
- Search products by barcode using the OpenFoodFacts API
- Command Line Interface (CLI)
- Unit testing using pytest

---

## Project Structure

```
inventory_management_system/

├── app.py
├── main.py
├── cli.py
├── inventory.py
├── OpenFoodFacts.py
├── Pipfile
├── Pipfile.lock
├── README.md
├── requirements.txt
└── tests/
    └── test_app.py
```

---

## Technologies Used

- Python 3
- Flask
- Requests
- Pytest
- Pipenv
- Git

---

## Installation
Clone the repository:

```
git clone <your-github-repository-url>
```
Move into the project directory:

```
cd inventory_management_system
```
Install the project dependencies:

```
pipenv install
```
Activate the virtual environment:

```
pipenv shell
```
Install the dependencies with:

```
pip install -r requirements.txt
```

---

## Running the Application
Start the Flask application:

```
python main.py
```
The application runs at:

```
http://127.0.0.1:5000
```

---



## Running the CLI
Open a new terminal

```
python cli.py
```
The CLI allows you to:

- View inventory
- Add products
- Update products
- Delete products
- Search products using the OpenFoodFacts API

---

## Running Tests
Run the test suite with:

```
pytest
```

---

## Author
Ezra Kipyego
