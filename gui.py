import csv #import the csv
import math #import math
import tkinter as tk  #Import Tkinter Library
from tkinter import ttk, messagebox #Import specific components
#import specific clases from the built-in datetime module
from datetime import datetime, date, timedelta
#import the below functions in the storage file
from storage import (
    save_inventory,
    save_batches,
    update_inventory_quantities,
)

#import the functions in the algorithm
from algorithm import linear_search, bubble_sort

#import the functions in activity_log 
from activity_log import (
    log_activity,
    log_product_added,
    log_product_updated,
    log_product_deleted,
    log_inventory_search,
    log_inventory_viewed,
    log_report_viewed,
    log_file_error,
    log_validation_error,
)

# Main application class for managing grocery inventory
class InventoryApplication:
    """Main application for managing grocery inventory."""

# defining the constructor for the InventoryApplication class
    def __init__(self, root, inventory, batches=None):
        """Initialise the application and calculate quantities from batches."""
        self.root = root
        self.inventory = inventory
        self.batches = batches if batches is not None else {}
#. It calls the function update_inventory_quantities() and passes two pieces of information to it: self.inventory and self.batches.
        update_inventory_quantities(self.inventory, self.batches)
#project title
        self.root.title("Grocery Inventory Management System")
        #size of the application when opened
        self.root.geometry("1100x700")
        #change the background colour of your application's main window
        self.root.configure(bg="#F3F6F4")
#It executes a method named create_layout
        self.create_layout()
 #It executes a method named show_dashboard       
        self.show_dashboard()
#It a method definition. It defines a method named stocj_in_page
    def stock_in_page(self):
        """Receive stock and record it as a dated batch."""
        #this method remove the existing page content from the application window before displaying a new page
        self.clear_content()
        #used to highlight or identify the currently selected page in the application's navigation menu.
        self.set_active("Stock In")

        #Create a heading called "stock in" .It also sets the font, background colour, text colour and position of the heading 

        tk.Label(
            self.content, text="Stock In", font=("Arial", 20, "bold"),
            bg="#F3F6F4", fg="#183D32"
        ).pack(anchor="w", padx=30, pady=20)

        #creates a Product ID label and a text input box

        tk.Label(self.content, text="Product ID", bg="#F3F6F4").pack(anchor="w", padx=30)
        product_entry = ttk.Entry(self.content, width=35)
        product_entry.pack(anchor="w", padx=30, pady=5)

        #creates a Quantity Received label and an input box

        tk.Label(self.content, text="Quantity received", bg="#F3F6F4").pack(anchor="w", padx=30)
        quantity_entry = ttk.Entry(self.content, width=35)
        quantity_entry.pack(anchor="w", padx=30, pady=5)

        # creates an Expiry Date label and an input box on your Inventory Management System's Stock
    

        tk.Label(self.content, text="Expiry date (YYYY-MM-DD)", bg="#F3F6F4").pack(anchor="w", padx=30)
        expiry_entry = ttk.Entry(self.content, width=35)
        expiry_entry.pack(anchor="w", padx=30, pady=5)

        #it handles the process of receiving new stock and saving it.

        def save_stock():
            product_id = product_entry.get().strip().upper()
            if product_id not in self.inventory:
                messagebox.showerror("Invalid Product", "Product ID does not exist.")
                return

            try:
                quantity = int(quantity_entry.get().strip())
                expiry = datetime.strptime(expiry_entry.get().strip(), "%Y-%m-%d").date()
            except ValueError:
                messagebox.showerror(
                    "Invalid Input",
                    "Enter a positive whole quantity and a valid date in YYYY-MM-DD format."
                )
                return

            if quantity <= 0:
                messagebox.showerror("Invalid Quantity", "Quantity must be greater than zero.")
                return
            if expiry < date.today():
                messagebox.showerror("Invalid Expiry", "Expiry date cannot be in the past.")
                return

            batch_number = 1
            while f"B{batch_number:03d}" in self.batches:
                batch_number += 1
            batch_id = f"B{batch_number:03d}"

            old_batches = {key: value.copy() for key, value in self.batches.items()}
            old_quantities = {key: value.get("quantity", 0) for key, value in self.inventory.items()}
            self.batches[batch_id] = {
                "product_id": product_id,
                "quantity": quantity,
                "expiry_date": expiry.isoformat(),
            }

            try:
                update_inventory_quantities(self.inventory, self.batches)
                save_batches(self.batches)
                save_inventory(self.inventory)
            except (OSError, ValueError, KeyError, csv.Error) as error:
                self.batches = old_batches
                for key, old_quantity in old_quantities.items():
                    if key in self.inventory:
                        self.inventory[key]["quantity"] = old_quantity
                messagebox.showerror("Save Error", f"Unable to save received stock:\n{error}")
                return

            messagebox.showinfo(
                "Stock Received",
                f"Stock received successfully.\nBatch: {batch_id}\nQuantity: {quantity}"
            )
            self.stock_in_page()
#creates a Receive Stock button on your Inventory Management System's Stock In page.
        tk.Button(
            self.content, text="Receive Stock", command=save_stock,
            bg="#28634E", fg="white", relief="flat", padx=15, pady=8
        ).pack(anchor="w", padx=30, pady=15)
#Stock Out page in your Inventory Management System using Python and Tkinter.
    def stock_out_page(self):
        """Sell stock using First Expired, First Out (FEFO)."""
        self.clear_content()
        self.set_active("Stock Out")

        #Stock out heading at the top of the inventory management system

        tk.Label(
            self.content, text="Stock Out", font=("Arial", 20, "bold"),
            bg="#F3F6F4", fg="#183D32"
        ).pack(anchor="w", padx=30, pady=20)

        # creates a Product ID label and an input box on your Inventory Management System's Stock

        tk.Label(self.content, text="Product ID", bg="#F3F6F4").pack(anchor="w", padx=30)
        product_entry = ttk.Entry(self.content, width=35)
        product_entry.pack(anchor="w", padx=30, pady=5)

        #creates a Quantity Sold label and an input box on your Inventory Management System's Stock Out page.

        tk.Label(self.content, text="Quantity sold", bg="#F3F6F4").pack(anchor="w", padx=30)
        quantity_entry = ttk.Entry(self.content, width=35)
        quantity_entry.pack(anchor="w", padx=30, pady=5)

        # This  sell_stock() function implements FEFO (First Expired, First Out) stock management.

        def sell_stock():
            product_id = product_entry.get().strip().upper()
            if product_id not in self.inventory:
                messagebox.showerror("Invalid Product", "Product ID does not exist.")
                return
            try:
                quantity = int(quantity_entry.get().strip())
            except ValueError:
                messagebox.showerror("Invalid Quantity", "Enter a whole number for quantity sold.")
                return
            if quantity <= 0:
                messagebox.showerror("Invalid Quantity", "Quantity sold must be greater than zero.")
                return

            today = date.today()
            eligible = []
            try:
                for batch_id, batch in self.batches.items():
                    if batch.get("product_id") != product_id:
                        continue
                    expiry = datetime.strptime(batch["expiry_date"], "%Y-%m-%d").date()
                    batch_quantity = int(batch["quantity"])
                    if expiry >= today and batch_quantity > 0:
                        eligible.append((expiry, batch_id, batch))
            except (ValueError, KeyError, TypeError) as error:
                messagebox.showerror("Batch Data Error", f"A batch record is invalid:\n{error}")
                return

            eligible.sort(key=lambda item: item[0])
            available = sum(int(item[2]["quantity"]) for item in eligible)
            if quantity > available:
                messagebox.showerror(
                    "Insufficient Stock",
                    f"Only {available} unexpired units are available."
                )
                return

            original = {batch_id: int(batch["quantity"]) for _, batch_id, batch in eligible}
            remaining = quantity
            for _, batch_id, batch in eligible:
                if remaining == 0:
                    break
                deduction = min(int(batch["quantity"]), remaining)
                batch["quantity"] = int(batch["quantity"]) - deduction
                remaining -= deduction

            try:
                update_inventory_quantities(self.inventory, self.batches)
                save_batches(self.batches)
                save_inventory(self.inventory)
            except (OSError, ValueError, KeyError, csv.Error) as error:
                for batch_id, old_quantity in original.items():
                    self.batches[batch_id]["quantity"] = old_quantity
                update_inventory_quantities(self.inventory, self.batches)
                messagebox.showerror("Save Error", f"Unable to save stock sale:\n{error}")
                return

            messagebox.showinfo("Sale Recorded", "Stock sold successfully using FEFO.")
            self.stock_out_page()

        tk.Button(
            self.content, text="Sell Stock", command=sell_stock,
            bg="#28634E", fg="white", relief="flat", padx=15, pady=8
        ).pack(anchor="w", padx=30, pady=15)
#The expiry_alerts_page(self) function is the starting point for a Stock Expiry Alerts page
    def expiry_alerts_page(self):
        """Display expired, soon-to-expire and safe batches."""
        self.clear_content()
        self.set_active("Stock Alerts")

        #  creates the Expiry Alerts page heading using self.content as the parent frame.

        tk.Label(
            self.content, text="Expiry Alerts", font=("Arial", 20, "bold"),
            bg="#F3F6F4", fg="#183D32"
        ).pack(anchor="w", padx=30, pady=20)

        columns = ("batch_id", "product_id", "product_name", "quantity", "expiry", "status")
        tree = ttk.Treeview(self.content, columns=columns, show="headings", height=15)
        headings = {
            "batch_id": "Batch ID", "product_id": "Product ID",
            "product_name": "Product", "quantity": "Quantity",
            "expiry": "Expiry Date", "status": "Status",
        }
        for column, heading in headings.items():
            tree.heading(column, text=heading)
            tree.column(column, width=120)

        today = date.today()
        soon = today + timedelta(days=7)
        for batch_id, batch in self.batches.items():
            try:
                expiry = datetime.strptime(batch["expiry_date"], "%Y-%m-%d").date()
                quantity = int(batch["quantity"])
                product_id = batch["product_id"]
            except (ValueError, KeyError, TypeError):
                continue
            if quantity <= 0:
                continue
            if expiry < today:
                status = "EXPIRED"
            elif expiry <= soon:
                status = "EXPIRING SOON"
            else:
                status = "SAFE"
            product_name = self.inventory.get(product_id, {}).get("name", "Unknown product")
            tree.insert("", "end", values=(batch_id, product_id, product_name, quantity, expiry.isoformat(), status))

        tree.pack(fill="both", expand=True, padx=30, pady=10)



    # --------------------------------------------------
    # MAIN APPLICATION LAYOUT
    # --------------------------------------------------
# defining the create_layout method to set up the sidebar and main content area
    def create_layout(self):
        """Create the sidebar and main content area."""
# creating the sidebar frame with a specific background color and width
        self.sidebar = tk.Frame(
            self.root, # Set the parent of the sidebar to the root window
            bg="#183D32", # Set the background color of the sidebar
            width=230 # Width of the sidebar in pixels
        )
        self.sidebar.pack(side="left", fill="y") # Pack the sidebar to the left side of the window and fill vertically
        self.sidebar.pack_propagate(False) # Prevent the sidebar from resizing based on its content

        tk.Label( # Create a label for the application title in the sidebar
            self.sidebar, # Set the parent of the label to the sidebar
            text="🛒 Grocery", # Set the text of the label to include a shopping cart emoji and the word "Grocery"
            font=("Arial", 20, "bold"), # Set the font of the label to Arial, size 20, bold
            bg="#183D32", # Set the background color of the label to match the sidebar
            fg="white" # Set the text color of the label to white
        ).pack(pady=(25, 5)) # Pack the label with vertical padding of 25 pixels on top and 5 pixels on the bottom

        tk.Label( # Create a label for the application subtitle in the sidebar
            self.sidebar, # Set the parent of the label to the sidebar
            text="INVENTORY SYSTEM", # Set the text of the label to "INVENTORY SYSTEM"
            font=("Arial", 9), # Set the font of the label to Arial, size 9
            bg="#183D32", # Set the background color of the label to match the sidebar
            fg="#D8E9DF" # Set the text color of the label to a light green color
        ).pack(pady=(0, 25)) # Pack the label with vertical padding of 0 pixels on top and 25 pixels on the bottom

        menu_items = [ #    Define the menu items for the sidebar with their corresponding commands
            ("Dashboard", self.show_dashboard), # Menu item for the dashboard with the command to show the dashboard
            ("View Products", self.view_inventory), # Menu item for viewing products with the command to view the inventory
            ("Add Product", self.add_product_page), # Menu item for adding a product with the command to show the add product page
            ("Update Product", self.update_product_page), # Menu item for updating a product with the command to show the update product page
            ("Delete Product", self.delete_product_page), # Menu item for deleting a product with the command to show the delete product page
            ("Search Inventory", self.search_inventory_page), # Menu item for searching the inventory with the command to show the search inventory page
            ("Stock Reports", self.stock_reports_page), # Menu item for viewing stock reports with the command to show the stock reports page
            ("Stock In", self.stock_in_page),
            ("Stock Out", self.stock_out_page),
            ("Stock Alerts", self.expiry_alerts_page),
        ]
# creating a dictionary to store the sidebar buttons for easy access and management
        self.menu_buttons = {}

# Loop through the menu items and create buttons for each item in the sidebar
        for name, command in menu_items:
            button = tk.Button( # Create a button for the sidebar menu item
                self.sidebar, # Set the parent of the button to the sidebar
                text="   " + name, # Set the text of the button with some padding on the left
                command=command, # Set the command to be executed when the button is clicked
                font=("Arial", 11), # Set the font of the button to Arial, size 11
                bg="#183D32", # Set the background color of the button to match the sidebar
                fg="white", # Set the text color of the button to white
                activebackground="#28634E", # Set the background color of the button when it is active (clicked or hovered)
                activeforeground="white", # Set the text color of the button when it is active (clicked or hovered)
                relief="flat", # Set the relief style of the button to flat (no border)
                anchor="w", # Anchor the text to the west (left) side of the button
                padx=15, # Set the horizontal padding inside the button to 15 pixels
                pady=12, # Set the vertical padding inside the button to 12 pixels
                cursor="hand2" # Set the cursor to a hand icon when hovering over the button
            )

            button.pack(fill="x", padx=10, pady=3) # Pack the button to fill the horizontal space of the sidebar with padding on the left and right (10 pixels) and vertical padding (3 pixels) between buttons
            self.menu_buttons[name] = button # Store the button in the menu_buttons dictionary with the menu item name as the key for easy access later

        tk.Label( # Create a label for the footer in the sidebar
            self.sidebar, # Set the parent of the label to the sidebar
            text="Grocery Management", # Set the text of the label to "Grocery Management"
            bg="#183D32", # Set the background color of the label to match the sidebar
            fg="#D8E9DF", # Set the text color of the label to a light green color
            font=("Arial", 9) # Set the font of the label to Arial, size 9
        ).pack(side="bottom", pady=20) # Pack the label at the bottom of the sidebar with vertical padding of 20 pixels

        self.content = tk.Frame( # Create the main content area frame where different pages will be displayed
            self.root, # Set the parent of the content area to the root window
            bg="#F3F6F4" # Set the background color of the content area to a light gray color
        )
        self.content.pack( # Pack the content area to the right side of the window, filling both horizontally and vertically, and allowing it to expand as needed
            side="right", # Set the side of the content area to the right of the window
            fill="both", # Fill the content area both horizontally and vertically
            expand=True # Allow the content area to expand and take up available space in the window
        )

    def clear_content(self): # defining the clear_content method to remove existing widgets from the content area
        """Remove existing widgets from the content area."""

        for widget in self.content.winfo_children(): # Loop through all child widgets of the content area
            widget.destroy() # Destroy each widget to clear the content area for new content

    def set_active(self, active_name): # defining the set_active method to highlight the selected sidebar button
        """Highlight the selected sidebar button."""

        for name, button in self.menu_buttons.items(): # Loop through all sidebar buttons stored in the menu_buttons dictionary
            if name == active_name: # Check if the current button's name matches the active_name parameter
                button.configure(bg="#28634E") # If it matches, change the button's background color to a darker green to indicate it is active
            else:
                button.configure(bg="#183D32") # If it does not match, reset the button's background color to the default sidebar color

    def create_card(self, parent, title, value, column): # defining the create_card method to create a summary card in the dashboard
        """Create a dashboard summary card."""

        card = tk.Frame( # Create a frame for the summary card with specific styling
            parent, # Set the parent of the card to the provided parent frame
            bg="white", # Set the background color of the card to white
            width=200, # Set the width of the card to 200 pixels
            height=115, # Set the height of the card to 115 pixels
            highlightbackground="#D5E1DA", # Set the border color of the card to a light gray color
            highlightthickness=1 # Set the thickness of the border to 1 pixel
        )

        card.grid(row=0, column=column, padx=10) # Place the card in the specified column of the parent frame using grid layout with horizontal padding of 10 pixels
        card.pack_propagate(False) # Prevent the card from resizing based on its content, maintaining the specified width and height

        tk.Label( # Create a label for the card title with specific styling
            card, # Set the parent of the label to the card frame
            text=title, # Set the text of the label to the provided title parameter
            font=("Arial", 10), # Set the font of the label to Arial, size 10
            bg="white", # Set the background color of the label to white to match the card
            fg="#555555" # Set the text color of the label to a medium gray color
        ).pack(pady=(20, 5)) # Pack the label with vertical padding of 20 pixels on top and 5 pixels on the bottom

        tk.Label( # Create a label for the card value with specific styling
            card, # Set the parent of the label to the card frame
            text=str(value), # Set the text of the label to the string representation of the provided value parameter
            font=("Arial", 22, "bold"), # Set the font of the label to Arial, size 22, bold
            bg="white", # Set the background color of the label to white to match the card
            fg="#28634E" # Set the text color of the label to a darker green color to highlight the value
        ).pack() # Pack the label without additional padding, allowing it to be centered within the card frame

    # --------------------------------------------------#
    # DASHBOARD OF THE INVENTORY MANAGEMENT SYSTEM      #
    # --------------------------------------------------#

    def show_dashboard(self): # defining the show_dashboard method to display the main dashboard of the application
        """Display the inventory dashboard."""

        self.clear_content() # Clear any existing widgets from the content area to prepare for the dashboard display
        self.set_active("Dashboard") # Highlight the "Dashboard" button in the sidebar to indicate that the dashboard is currently active

        log_activity("Dashboard opened") # Log the activity of opening the dashboard for tracking user actions

        tk.Label( # Create a label for the dashboard welcome message with specific styling
            self.content, # Set the parent of the label to the content area frame
            text="Welcome to Your Dashboard", # Set the text of the label to a welcome message for the dashboard
            font=("Arial", 23, "bold"), # Set the font of the label to Arial, size 23, bold for emphasis
            bg="#F3F6F4", # Set the background color of the label to a light gray color to match the content area
            fg="#183D32" # Set the text color of the label to a dark green color for contrast and readability
        ).pack(anchor="w", padx=30, pady=(35, 5)) # Pack the label to the left side of the content area with horizontal padding of 30 pixels and vertical padding of 35 pixels on top and 5 pixels on the bottom

        tk.Label( # Create a label for the dashboard description with specific styling
            self.content, # Set the parent of the label to the content area frame
            text="Manage your grocery products and stock levels easily.", # Set the text of the label to a brief description of the dashboard's purpose
            font=("Arial", 11), # Set the font of the label to Arial, size 11 for readability
            bg="#F3F6F4", # Set the background color of the label to a light gray color to match the content area
            fg="#555555" # Set the text color of the label to a dark gray color for readability
        ).pack(anchor="w", padx=30) # Pack the label to the left side of the content area with horizontal padding of 30 pixels

        total_products = len(self.inventory) # Calculate the total number of products in the inventory by getting the length of the inventory dictionary

        total_stock = sum( #    Calculate the total stock units by summing the quantities of all products in the inventory
            product["quantity"] # Access the "quantity" value of each product in the inventory
            for product in self.inventory.values() # Iterate through all product dictionaries in the inventory values
        )

        low_stock = sum( # Count the number of products that are at or below their reorder level
            1 for product in self.inventory.values() # Iterate through all product dictionaries in the inventory values
            if product["quantity"] <= product["reorder_level"] # Check if the product's quantity is less than or equal to its reorder level, indicating low stock
        )

        cards = tk.Frame( # Create a frame to hold the summary cards for total products, total stock units, and low stock items
            self.content, # Set the parent of the cards frame to the content area frame
            bg="#F3F6F4" # Set the background color of the cards frame to a light gray color to match the content area
        )
        cards.pack(anchor="w", padx=20, pady=35) # Pack the cards frame to the left side of the content area with horizontal padding of 20 pixels and vertical padding of 35 pixels

        self.create_card( # Create a summary card for total products
            cards, "Total Products", total_products, 0 # Pass the cards frame, label, value, and index
        )

        self.create_card(
            cards, "Total Stock Units", total_stock, 1 # Pass the cards frame, label, value, and index Total cost
        )

        self.create_card(
            cards, "Low Stock Items", low_stock, 2 # Pass the cards frame, label, value, and index
        )

        tk.Label( # Create a label for the quick overview section with specific styling
            self.content, # Set the parent of the label to the content area frame
            text="Quick Overview", # Set the text of the label to "Quick Overview" to introduce the section
            font=("Arial", 17, "bold"), # Set the font of the label to Arial, size 17, bold for emphasis
            bg="#F3F6F4", # Set the background color of the label to a light gray color to match the content area
            fg="#183D32" # Set the text color of the label to a dark green color for contrast and readability
        ).pack(anchor="w", padx=30, pady=10) # Pack the label to the left side of the content area with horizontal padding of 30 pixels and vertical padding of 10 pixels

        tk.Label( # Create a label for the quick overview description with specific styling
            self.content, # Set the parent of the label to the content area frame
            text="Use the navigation menu on the left to manage your inventory.",
            font=("Arial", 11), # Set the font of the label to Arial, size 11 for readability
            bg="#F3F6F4", # Set the background color of the label to a light gray color to match the content area
            fg="#555555" # Set the text color of the label to a dark gray color for readability
        ).pack(anchor="w", padx=30) # Pack the label to the left side of the content area with horizontal padding of 30 pixels

    # --------------------------------------------------
    # ADD PRODUCT FOR THE INVENTORY MANAGEMENT SYSTEM
    # --------------------------------------------------

    def add_product_page(self): # defining the add_product_page method to display the form for adding a new product to the inventory
        """Display the form for adding a new product."""

        self.clear_content() # Clear any existing widgets from the content area to prepare for the add product form display
        self.set_active("Add Product") # Highlight the "Add Product" button in the sidebar to indicate that the add product page is currently active

        tk.Label( # Create a label for the add product page title with specific styling
            self.content, # Set the parent of the label to the content area frame
            text="Add New Product", # Set the text of the label to "Add New Product" to indicate the purpose of the page
            font=("Arial", 23, "bold"), # Set the font of the label to Arial, size 23, bold for emphasis
            bg="#F3F6F4", # Set the background color of the label to a light gray color to match the content area
            fg="#183D32" # Set the text color of the label to a dark green color for contrast and readability
        ).pack(anchor="w", padx=30, pady=(30, 5)) # Pack the label to the left side of the content area with horizontal padding of 30 pixels and vertical padding of 30 pixels on top and 5 pixels on the bottom

        tk.Label( # Create a label for the add product page description with specific styling
            self.content, # Set the parent of the label to the content area frame
            text="Enter the details of the new grocery product.", # Set the text of the label to provide instructions for adding a new product
            font=("Arial", 11), # Set the font of the label to Arial, size 11 for readability
            bg="#F3F6F4", # Set the background color of the label to a light gray color to match the content area
            fg="#555555" # Set the text color of the label to a dark gray color for readability
        ).pack(anchor="w", padx=30, pady=(0, 20)) # Pack the label to the left side of the content area with horizontal padding of 30 pixels and vertical padding of 0 pixels on top and 20 pixels on the bottom

        form = tk.Frame( # Create a frame for the add product form with specific styling
            self.content, # Set the parent of the form frame to the content area frame
            bg="white", # Set the background color of the form frame to white for contrast against the content area
            padx=30, # Set the horizontal padding inside the form frame to 30 pixels for spacing around the form elements
            pady=25, # Set the vertical padding inside the form frame to 25 pixels for spacing around the form elements
            highlightbackground="#D5E1DA", # Set the border color of the form frame to a light gray color for visual separation
            highlightthickness=1 # Set the thickness of the border to 1 pixel for a subtle outline around the form frame
        )
        form.pack(anchor="nw", padx=30, pady=5) # Pack the form frame to the top-left corner of the content area with horizontal padding of 30 pixels and vertical padding of 5 pixels

        self.product_entries = {} # Initialize a dictionary to store references to the entry widgets for each product field, allowing easy access to their values later

        fields = [ # Define the fields for the add product form with their corresponding labels and keys for the product_entries dictionary
            ("Product ID", "product_id"),
            ("Product Name", "name"),
            ("Category", "category"),
            ("Price (£)", "price"),
            ("Reorder Level", "reorder_level")
        ]

        for row, (label_text, field_name) in enumerate(fields): # Loop through the fields list, enumerating each field to get its row index, label text, and field name for creating the form elements

            tk.Label( # Create a label for each field in the add product form with specific styling
                form, # Set the parent of the label to the form frame
                text=label_text, # Set the text of the label to the provided label_text for the current field
                font=("Arial", 11, "bold"), # Set the font of the label to Arial, size 11, bold for emphasis
                bg="white", # Set the background color of the label to white to match the form frame
                fg="#183D32" # Set the text color of the label to a dark green color for contrast and readability
            ).grid( # Use the grid geometry manager to place the label in the form frame at the specified row and column with padding for spacing
                row=row, # Set the row index of the label to the current row value from the loop
                column=0, # Set the column index of the label to 0, placing it in the first column of the form
                sticky="w", # Align the label to the west (left) side of its grid cell for consistent alignment with the entry fields
                padx=(0, 25), # Set the horizontal padding of the label to 0 pixels on the left and 25 pixels on the right for spacing between the label and the entry field
                pady=10 # Set the vertical padding of the label to 10 pixels for spacing between rows in the form
            )

            entry = ttk.Entry(form, width=35) # Create an entry widget for each field in the add product form using the themed ttk.Entry widget with a specified width of 35 characters

            entry.grid( # Use the grid geometry manager to place the entry widget in the form frame at the specified row and column with padding for spacing
                row=row, # Set the row index of the entry widget to the current row value from the loop
                column=1, # Set the column index of the entry widget to 1, placing it in the second column of the form next to its corresponding label
                pady=10, # Set the vertical padding of the entry widget to 10 pixels for spacing between rows in the form
                ipady=4 # Set the internal vertical padding of the entry widget to 4 pixels for increased height and better usability
            )

            self.product_entries[field_name] = entry # Store a reference to the entry widget in the product_entries dictionary using the field_name as the key, allowing easy access to the entry values later when saving the new product

        button_frame = tk.Frame( # Create a frame to hold the action buttons for saving the product and clearing the form with specific styling
            form, # Set the parent of the button frame to the form frame
            bg="white" # Set the background color of the button frame to white to match the form frame
        )
        button_frame.grid( # Use the grid geometry manager to place the button frame in the form frame at the specified row and column with padding for spacing
            row=6, # Set the row index of the button frame to 6, placing it below the last entry field in the form
            column=0, # Set the column index of the button frame to 0, spanning across both columns of the form
            columnspan=2, # Set the button frame to span across both columns of the form for proper alignment of the buttons
            pady=20 # Set the vertical padding of the button frame to 20 pixels for spacing between the entry fields and the buttons
        )

        tk.Button( # Create a button for saving the new product with specific styling and functionality
            button_frame, # Set the parent of the button to the button frame
            text="Save Product", # Set the text of the button to "Save Product" to indicate its purpose
            command=self.save_new_product, # Set the command to be executed when the button is clicked, calling the save_new_product method to validate and save the new product
            font=("Arial", 11, "bold"), # Set the font of the button to Arial, size 11, bold for emphasis and readability
            bg="#28634E", # Set the background color of the button to a dark green color for visual appeal and to match the application's theme
            fg="white", # Set the text color of the button to white for contrast and readability against the dark green background
            activebackground="#183D32", # Set the background color of the button when it is active (clicked or hovered) to a darker green color for visual feedback
            activeforeground="white", # Set the text color of the button when it is active (clicked or hovered) to white for contrast and readability
            width=16, # Set the width of the button to 16 characters for consistent sizing with other buttons in the form
            pady=8, # Set the vertical padding inside the button to 8 pixels for better usability and appearance
            relief="flat", # Set the relief style of the button to flat (no border) for a modern look
            cursor="hand2" # Set the cursor to a hand icon when hovering over the button for visual feedback that it is clickable
        ).pack(side="left", padx=8) # Pack the button to the left side of the button frame with horizontal padding of 8 pixels for spacing between the buttons

        tk.Button( # Create a button for clearing the form with specific styling and functionality
            button_frame, # Set the parent of the button to the button frame
            text="Clear Form", # Set the text of the button to "Clear Form" to indicate its purpose
            command=self.clear_form, # Set the command to be executed when the button is clicked, calling the clear_form method to reset all entry fields in the form
            font=("Arial", 11), # Set the font of the button to Arial, size 11 for readability
            bg="#DDDDDD", # Set the background color of the button to a light gray color for visual appeal and to differentiate it from the primary action button
            fg="#333333", # Set the text color of the button to a dark gray color for contrast and readability against the light gray background
            width=12, # width of the button
            pady=8, # padding of the button
            relief="flat", # controls the button makes the widget appear flat
            cursor="hand2" #controls the mouse pointers appearance when it moves over a widget, display a hand shape cursor
        ).pack(side="left", padx=8) # position widget to the left add 8 pixel

# define a function to save new product
    def save_new_product(self):
        """Validate and save a new product."""


#stores the resut in a variable name product_id with a collection containing input values finally convers eters to upper case
        product_id = (
            self.product_entries["product_id"]
            .get().strip().upper()
        )
#The fields in the csv file
        name = self.product_entries["name"].get().strip()
        category = self.product_entries["category"].get().strip()

        price_text = self.product_entries["price"].get().strip()
        reorder_text = self.product_entries["reorder_level"].get().strip()

        # Validate required fields
        if not all([
            product_id, name, category,
            price_text, reorder_text
        ]):

            # Log for the validation error for the product form
            log_validation_error(
                "Product form",
                "One or more required fields are empty"
            )
#message error during the validation
            messagebox.showerror(
                "Validation Error",
                "Please complete all fields."
            )
            return

        # Check duplicate product ID
        if product_id in self.inventory:
            log_validation_error(
                "Product ID",
                f"Duplicate product ID: {product_id}"
            )
#message error for the duplicate 
            messagebox.showerror(
                "Duplicate Product",
                "This product ID already exists. Please use another ID."
            )
            return

        # Convert numeric values
        try:
            price = float(price_text)
            reorder_level = int(reorder_text)

        except ValueError:
            log_validation_error(
                "Numeric fields",
                "Invalid price, quantity or reorder level"
            )

            messagebox.showerror(
                "Invalid Input",
                "Price must be a number and quantities must be whole numbers."
            )
            return

        # Validate business rules
        if not math.isfinite(price) or price <= 0:
            log_validation_error(
                "Price",
                "Price must be a finite number greater than zero"
            )

            messagebox.showerror(
                "Invalid Price",
                "Price must be greater than zero."
            )
            return

        if reorder_level < 0:
            log_validation_error(
                "Reorder level",
                "Reorder level cannot be negative"
            )
            messagebox.showerror(
                "Invalid Reorder Level",
                "Reorder level cannot be negative."
            )
            return

        new_product = {
            "name": name,
            "category": category,
            "price": price,
            "quantity": 0,
            "reorder_level": reorder_level
        }

        updated_inventory = self.inventory.copy()
        updated_inventory[product_id] = new_product

        # Save before changing application data
        try:
            save_inventory(updated_inventory)

        except (OSError, ValueError, csv.Error) as error:
            log_file_error("adding product", error)

            messagebox.showerror(
                "Save Error",
                f"Unable to save the product:\n{error}"
            )
            return

        self.inventory = updated_inventory

        log_product_added(product_id, name)

        messagebox.showinfo(
            "Success",
            f"{name} has been added successfully!"
        )

        self.clear_form()
        self.show_dashboard()

    def clear_form(self):
        """Clear all product entry fields."""

        for entry in self.product_entries.values():
            entry.delete(0, tk.END)

    # --------------------------------------------------
    # VIEW PRODUCTS
    # --------------------------------------------------

    def view_inventory(self):
        """Display all products in the inventory."""

        self.clear_content()
        self.set_active("View Products")

        log_inventory_viewed(len(self.inventory))

        tk.Label(
            self.content,
            text="Product Inventory",
            font=("Arial", 22, "bold"),
            bg="#F3F6F4",
            fg="#183D32"
        ).pack(anchor="w", padx=25, pady=25)

        columns = (
            "product_id",
            "name",
            "category",
            "price",
            "quantity",
            "reorder_level"
        )

        tree = ttk.Treeview(
            self.content,
            columns=columns,
            show="headings"
        )

        headings = {
            "product_id": "Product ID",
            "name": "Product Name",
            "category": "Category",
            "price": "Price (£)",
            "quantity": "Quantity",
            "reorder_level": "Reorder Level"
        }

        for column, heading in headings.items():
            tree.heading(column, text=heading)
            tree.column(column, width=120)

        for product_id, product in self.inventory.items():
            tree.insert(
                "",
                "end",
                values=(
                    product_id,
                    product["name"],
                    product["category"],
                    f"{product['price']:.2f}",
                    product["quantity"],
                    product["reorder_level"]
                )
            )

        tree.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )

    # --------------------------------------------------
    # UPDATE PRODUCT
    # --------------------------------------------------

    def update_product_page(self):
        """Display the product update page."""

        self.clear_content()
        self.set_active("Update Product")

        tk.Label(
            self.content,
            text="Update Product",
            font=("Arial", 23, "bold"),
            bg="#F3F6F4",
            fg="#183D32"
        ).pack(anchor="w", padx=30, pady=(30, 15))

        tk.Label(
            self.content,
            text="Enter the product ID to find the product.",
            font=("Arial", 11),
            bg="#F3F6F4",
            fg="#555555"
        ).pack(anchor="w", padx=30)

        self.update_id_entry = ttk.Entry(
            self.content,
            width=35
        )
        self.update_id_entry.pack(
            anchor="w",
            padx=30,
            pady=10
        )

        tk.Button(
            self.content,
            text="Find Product",
            command=self.load_product_for_update,
            bg="#28634E",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            padx=15,
            pady=8
        ).pack(anchor="w", padx=30)

        self.update_form = tk.Frame(
            self.content,
            bg="white",
            padx=30,
            pady=20,
            highlightbackground="#D5E1DA",
            highlightthickness=1
        )
        self.update_form.pack(
            anchor="nw",
            padx=30,
            pady=20
        )

    def load_product_for_update(self):
        """Find a product and display its current details."""

        product_id = (
            self.update_id_entry.get().strip().upper()
        )

        if not product_id:
            log_validation_error(
                "Update Product ID",
                "Product ID was not entered"
            )

            messagebox.showwarning(
                "Missing ID",
                "Please enter a product ID."
            )
            return

        if product_id not in self.inventory:
            log_warning_message = (
                f"Update requested for unknown product: {product_id}"
            )
            from activity_log import log_warning
            log_warning(log_warning_message)

            messagebox.showerror(
                "Not Found",
                "Product ID was not found."
            )
            return

        product = self.inventory[product_id]

        for widget in self.update_form.winfo_children():
            widget.destroy()

        self.update_entries = {}

        fields = [
            ("name", "Product Name"),
            ("category", "Category"),
            ("price", "Price (£)"),
            ("reorder_level", "Reorder Level")
        ]

        for row, (key, label_text) in enumerate(fields):

            tk.Label(
                self.update_form,
                text=label_text,
                bg="white",
                fg="#183D32",
                font=("Arial", 10, "bold")
            ).grid(
                row=row,
                column=0,
                sticky="w",
                padx=(0, 25),
                pady=8
            )

            entry = ttk.Entry(
                self.update_form,
                width=35
            )
            entry.grid(row=row, column=1, pady=8)
            entry.insert(0, str(product[key]))

            self.update_entries[key] = entry

        tk.Button(
            self.update_form,
            text="Save Changes",
            command=lambda: self.save_product_update(product_id),
            bg="#28634E",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            padx=15,
            pady=8
        ).grid(
            row=len(fields),
            column=0,
            columnspan=2,
            pady=15
        )

        #save_product_update(self, product_id) function handles updating an existing product in your inventory management system.

    def save_product_update(self, product_id):
        """Validate and save changes to an existing product."""

        name = self.update_entries["name"].get().strip()
        category = self.update_entries["category"].get().strip()

        try:
            price = float(
                self.update_entries["price"].get().strip()
            )
            reorder_level = int(
                self.update_entries["reorder_level"].get().strip()
            )

        except ValueError:
            log_validation_error(
                "Update fields",
                "Invalid price or reorder level entered"
            )

            messagebox.showerror(
                "Invalid Input",
                "Enter a valid price and whole number for the reorder level."
            )
            return

        if not name or not category:
            log_validation_error(
                "Product details",
                "Product name or category is empty"
            )

            messagebox.showerror(
                "Missing Information",
                "Product name and category cannot be empty."
            )
            return

        if not math.isfinite(price) or price <= 0:
            log_validation_error(
                "Price",
                "Updated price must be greater than zero"
            )

            messagebox.showerror(
                "Invalid Price",
                "Price must be greater than zero."
            )
            return

        if reorder_level < 0:
            log_validation_error(
                "Reorder level",
                "Updated reorder level is negative"
            )
            messagebox.showerror(
                "Invalid Reorder Level",
                "Reorder level cannot be negative."
            )
            return

        updated_inventory = self.inventory.copy()

        updated_inventory[product_id] = {
            "name": name,
            "category": category,
            "price": price,
            "quantity": self.inventory[product_id]["quantity"],
            "reorder_level": reorder_level
        }

        try:
            save_inventory(updated_inventory)

        except (OSError, ValueError, csv.Error) as error:
            log_file_error("updating product", error)

            messagebox.showerror(
                "Save Error",
                f"Unable to save changes:\n{error}"
            )
            return

        self.inventory = updated_inventory

        log_product_updated(product_id, name)

        messagebox.showinfo(
            "Success",
            f"{name} has been updated successfully!"
        )

        self.show_dashboard()

    # --------------------------------------------------
    # DELETE PRODUCT
    # --------------------------------------------------

    def delete_product_page(self):
        """Display the page for deleting a product."""

        self.clear_content()
        self.set_active("Delete Product")

        tk.Label(
            self.content,
            text="Delete Product",
            font=("Arial", 23, "bold"),
            bg="#F3F6F4",
            fg="#183D32"
        ).pack(anchor="w", padx=30, pady=(30, 10))

        tk.Label(
            self.content,
            text="Enter the product ID of the item you want to delete.",
            font=("Arial", 11),
            bg="#F3F6F4",
            fg="#555555"
        ).pack(anchor="w", padx=30)

        self.delete_id_entry = ttk.Entry(
            self.content,
            width=35
        )
        self.delete_id_entry.pack(
            anchor="w",
            padx=30,
            pady=12
        )

        tk.Button(
            self.content,
            text="Find Product",
            command=self.find_product_to_delete,
            bg="#28634E",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            padx=15,
            pady=8,
            cursor="hand2"
        ).pack(anchor="w", padx=30)

        self.delete_details = tk.Frame(
            self.content,
            bg="white",
            padx=25,
            pady=20,
            highlightbackground="#D5E1DA",
            highlightthickness=1
        )
        self.delete_details.pack(
            anchor="nw",
            padx=30,
            pady=20
        )

    def find_product_to_delete(self):
        """Find a product and allow the user to confirm deletion."""

        product_id = (
            self.delete_id_entry.get().strip().upper()
        )

        if not product_id:
            log_validation_error(
                "Delete Product ID",
                "Product ID was not entered"
            )

            messagebox.showwarning(
                "Missing ID",
                "Please enter a product ID."
            )
            return

        if product_id not in self.inventory:
            messagebox.showerror(
                "Product Not Found",
                "No product exists with this ID."
            )
            return

        for widget in self.delete_details.winfo_children():
            widget.destroy()

        product = self.inventory[product_id]

        tk.Label(
            self.delete_details,
            text="Product Details",
            font=("Arial", 15, "bold"),
            bg="white",
            fg="#183D32"
        ).pack(anchor="w", pady=(0, 10))

        details = (
            f"Product ID: {product_id}\n"
            f"Name: {product['name']}\n"
            f"Category: {product['category']}\n"
            f"Price: £{product['price']:.2f}\n"
            f"Quantity: {product['quantity']}\n"
            f"Reorder Level: {product['reorder_level']}"
        )

        tk.Label(
            self.delete_details,
            text=details,
            font=("Arial", 11),
            bg="white",
            fg="#333333",
            justify="left"
        ).pack(anchor="w", pady=10)

        tk.Button(
            self.delete_details,
            text="Delete Product",
            command=lambda: self.confirm_product_deletion(product_id),
            bg="#B83232",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            padx=15,
            pady=8,
            cursor="hand2"
        ).pack(anchor="w", pady=10)

    def confirm_product_deletion(self, product_id):
        """Confirm and permanently delete a product."""

        confirmed = messagebox.askyesno(
            "Confirm Deletion",
            f"Are you sure you want to delete "
            f"{self.inventory[product_id]['name']}?"
        )

        if not confirmed:
            log_activity(
                f"Product deletion cancelled: {product_id}"
            )
            return

        updated_inventory = self.inventory.copy()
        del updated_inventory[product_id]
        updated_batches = {
            batch_id: batch.copy()
            for batch_id, batch in self.batches.items()
            if batch.get("product_id") != product_id
        }

        try:
            save_batches(updated_batches)
            save_inventory(updated_inventory)

        except (OSError, ValueError, csv.Error) as error:
            log_file_error("deleting product", error)

            messagebox.showerror(
                "Delete Error",
                f"Unable to delete the product:\n{error}"
            )
            return

        self.inventory = updated_inventory
        self.batches = updated_batches

        log_product_deleted(product_id)

        messagebox.showinfo(
            "Success",
            "Product deleted successfully."
        )

        self.show_dashboard()

    # --------------------------------------------------
    # SEARCH INVENTORY FOR GROCERY INVENTORY MANAGEMENT SYSTEM
    # --------------------------------------------------

    def search_inventory_page(self):
        """Display the inventory search page."""

        self.clear_content()
        self.set_active("Search Inventory")

        tk.Label(
            self.content,
            text="Search Inventory",
            font=("Arial", 23, "bold"),
            bg="#F3F6F4",
            fg="#183D32"
        ).pack(anchor="w", padx=30, pady=(30, 10))

        tk.Label(
            self.content,
            text="Search by Product ID or Product Name.",
            font=("Arial", 11),
            bg="#F3F6F4",
            fg="#555555"
        ).pack(anchor="w", padx=30)

        search_frame = tk.Frame(
            self.content,
            bg="#F3F6F4"
        )
        search_frame.pack(
            anchor="w",
            padx=30,
            pady=15
        )

        self.search_entry = ttk.Entry(
            search_frame,
            width=35
        )
        self.search_entry.pack(
            side="left",
            padx=(0, 10),
            ipady=5
        )

        tk.Button(
            search_frame,
            text="Search",
            command=self.search_products,
            bg="#28634E",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            padx=15,
            pady=8,
            cursor="hand2"
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Show All",
            command=self.view_inventory,
            bg="#DDDDDD",
            fg="#333333",
            font=("Arial", 10),
            relief="flat",
            padx=15,
            pady=8
        ).pack(side="left", padx=5)

        columns = (
            "product_id",
            "name",
            "category",
            "price",
            "quantity",
            "reorder_level"
        )

        self.search_tree = ttk.Treeview(
            self.content,
            columns=columns,
            show="headings"
        )

        headings = {
            "product_id": "Product ID",
            "name": "Product Name",
            "category": "Category",
            "price": "Price (£)",
            "quantity": "Quantity",
            "reorder_level": "Reorder Level"
        }

        for column, heading in headings.items():
            self.search_tree.heading(column, text=heading)
            self.search_tree.column(column, width=120)

        self.search_tree.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=15
        )

        self.search_result_label = tk.Label(
            self.content,
            text="Enter a product ID or name to begin searching.",
            font=("Arial", 10),
            bg="#F3F6F4",
            fg="#555555"
        )
        self.search_result_label.pack(
            anchor="w",
            padx=30,
            pady=5
        )

        self.search_entry.bind(
            "<Return>",
            lambda event: self.search_products()
        )

    def search_products(self):
        """Search and sort matching inventory products."""

        search_term = self.search_entry.get().strip()

        if not search_term:
            log_validation_error(
                "Search",
                "Search term was empty"
            )

            messagebox.showwarning(
                "Empty Search",
                "Please enter a product ID or product name."
            )
            return

        for item in self.search_tree.get_children():
            self.search_tree.delete(item)

        # Linear search finds matching products
        results = linear_search(
            self.inventory,
            search_term
        )

        # Bubble sort arranges matching products alphabetically
        sorted_results = bubble_sort(results)

        log_inventory_search(
            search_term,
            len(sorted_results)
        )

        for product_id, product in sorted_results:

            self.search_tree.insert(
                "",
                "end",
                values=(
                    product_id,
                    product["name"],
                    product["category"],
                    f"{product['price']:.2f}",
                    product["quantity"],
                    product["reorder_level"]
                )
            )

        if sorted_results:
            self.search_result_label.config(
                text=f"{len(sorted_results)} matching product(s) found."
            )
        else:
            self.search_result_label.config(
                text="No matching products found."
            )

    # --------------------------------------------------
    # STOCK REPORTS FOR GROCERY MANAGEMENT SYSTEM
    # --------------------------------------------------

    def stock_reports_page(self):
        """Display inventory statistics and low-stock reports."""

        self.clear_content()
        self.set_active("Stock Reports")

        tk.Label(
            self.content,
            text="Stock Reports",
            font=("Arial", 23, "bold"),
            bg="#F3F6F4",
            fg="#183D32"
        ).pack(anchor="w", padx=30, pady=(30, 5))

        tk.Label(
            self.content,
            text="Review inventory value, stock levels and products needing restocking.",
            font=("Arial", 11),
            bg="#F3F6F4",
            fg="#555555"
        ).pack(anchor="w", padx=30)

        # Calculate inventory statistics
        total_products = len(self.inventory)

        total_stock = sum(
            product["quantity"]
            for product in self.inventory.values()
        )

        total_value = sum(
            product["price"] * product["quantity"]
            for product in self.inventory.values()
        )

        low_stock_products = [
            (product_id, product)
            for product_id, product in self.inventory.items()
            if product["quantity"] <= product["reorder_level"]
        ]

        log_report_viewed(
            total_products,
            total_stock,
            total_value
        )

        # Create summary cards
        cards = tk.Frame(
            self.content,
            bg="#F3F6F4"
        )
        cards.pack(anchor="w", padx=20, pady=30)

        self.create_card(
            cards,
            "Total Products",
            total_products,
            0
        )

        self.create_card(
            cards,
            "Total Stock Units",
            total_stock,
            1
        )

        self.create_card(
            cards,
            "Low Stock Items",
            len(low_stock_products),
            2
        )

        # Display inventory value
        tk.Label(
            self.content,
            text=f"Total Inventory Value: £{total_value:,.2f}",
            font=("Arial", 17, "bold"),
            bg="#F3F6F4",
            fg="#28634E"
        ).pack(anchor="w", padx=30, pady=10)

        tk.Label(
            self.content,
            text="Products Requiring Restock",
            font=("Arial", 16, "bold"),
            bg="#F3F6F4",
            fg="#183D32"
        ).pack(anchor="w", padx=30, pady=(20, 10))

        columns = (
            "product_id",
            "name",
            "quantity",
            "reorder_level"
        )

        tree = ttk.Treeview(
            self.content,
            columns=columns,
            show="headings",
            height=10
        )

        tree.heading("product_id", text="Product ID")
        tree.heading("name", text="Product Name")
        tree.heading("quantity", text="Current Quantity")
        tree.heading("reorder_level", text="Reorder Level")

        tree.column("product_id", width=120)
        tree.column("name", width=200)
        tree.column("quantity", width=150)
        tree.column("reorder_level", width=150)

        for product_id, product in low_stock_products:
            tree.insert(
                "",
                "end",
                values=(
                    product_id,
                    product["name"],
                    product["quantity"],
                    product["reorder_level"]
                )
            )

        tree.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=10
        )

        if not low_stock_products:
            tk.Label(
                self.content,
                text="All products have sufficient stock.",
                font=("Arial", 10),
                bg="#F3F6F4",
                fg="#28634E"
            ).pack(anchor="w", padx=30, pady=5)

    