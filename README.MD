# Grocery Inventory Management System
![screenshot of app](Dashboard.png)
## 1. Project Overview

The **Grocery Inventory Management System** is a Python application developed to help a small grocery shop manage its products and stock efficiently.

The application provides a graphical user interface (GUI) built using Python's Tkinter library. It allows users to add, view, update, delete and search for products. It also provides stock reports to help the shop monitor inventory levels and identify products that need restocking.

Product information is stored in a CSV file so that inventory data can be saved and loaded when the application is reopened.

## 2. Features

- **Dashboard:** Displays an overview of the inventory, including the total number of products, stock units and low-stock products.
- **Add Products:** Allows users to add new products with a unique product ID, name, category, price, quantity and reorder level.
- **View Products:** Displays all products and their details in a table.
- **Update Products:** Allows users to find an existing product and change its information.
- **Delete Products:** Allows users to remove products from the inventory.
- **Search Inventory:** Searches for products using their ID or name.
- **Sorting:** Uses a bubble sort algorithm to arrange search results alphabetically by product name.
- **Stock Reports:** Displays inventory summaries, total stock value and products that have reached their reorder level.
- **CSV Storage:** Saves inventory information to an external CSV file.

## 3. Technologies Used

- **Python:** Main programming language.
- **Tkinter:** Used to create the graphical user interface.
- **CSV module:** Used to read and write inventory data.
- **Pathlib:** Used to manage file paths.
- **Visual Studio Code:** Development environment.

## 4. Project Structure

```text
InventoryManagementSystem/
│
├── main.py
├── gui.py
├── storage.py
├── algorithms.py
├── activity_log.py
├── data/
│   └── inventory.csv
├── test_inventory.py
└── README.md
```

## 5. Requirements

- Python 3 installed on your computer.
- Visual Studio Code or another Python-compatible editor.
- Tkinter (usually included with standard Python installations).

The application uses Python's standard libraries and does not currently require additional third-party packages.

## 6. How to Run the Application

1. Download or extract the project folder.
2. Open the project folder in Visual Studio Code.
3. Check that the `data` folder and `inventory.csv` file are available.
4. Open the terminal in Visual Studio Code.
5. Run the following command:

```bash
python main.py
```

The Grocery Inventory Management System window should open.

## 7. Data Storage

Inventory records are stored in:

```text
data/inventory.csv
```

The CSV file contains the following fields:

- `product_id`
- `name`
- `category`
- `price`
- `quantity`
- `reorder_level`

The application loads the saved inventory when it starts and saves changes when products are added, updated or deleted.

## 8. Search and Sorting Algorithms

The application uses a **linear search algorithm** to find products by product ID or product name.

It also uses a **bubble sort algorithm** to arrange matching search results alphabetically by product name.

These algorithms are implemented in the separate `algorithms.py` module.

## 9. Input Validation

The application checks user input to help prevent invalid inventory records. For example:

- Required fields must not be empty.
- Product IDs must be unique.
- Product prices must be greater than zero.
- Product quantities must not be negative.
- Reorder levels must not be negative.

## 10. Activity Logging

The application uses Python's built-in `logging` module to record important activities and events.

The logging functionality is implemented in the `activity_log.py` module. It helps keep track of operations such as adding, updating and deleting products. It can also record errors that occur during application execution.

Activity logs are saved in the `logs` folder in a file called `inventory.log`.

This feature makes it easier to monitor application activity, identify problems and support troubleshooting.

## 11. Author Ahmed Olasumbo Woye

Developed as part of the **CETM001 Coding Fundamentals** assessment.