"""The Grocery Inventory Management System."""
#To Read, save Store handle csv
import csv
#Used to create a graphical user interfaces
import tkinter as tk
#This import the message box module
from tkinter import messagebox
#This statement imports two functions, load_inventory and load_batches, from a separate Python module called storage.py.
from storage import load_inventory, load_batches
#This imports Inventory Application class from a separate ython module
from gui import InventoryApplication

#define global configuration constants for your Grocery Inventory Management System.
APP_TITLE = "Grocery Inventory Management System"
#defines a constant called WINDOW_WIDTH, which stores the width of the application window.
WINDOW_WIDTH = 1100
#defines a constant called WINDOW_HEIGHT, which stores the height of the application window.
WINDOW_HEIGHT = 700

# defines the main function that controls the application startup process.
def main():
    """Load saved data and launch the Tkinter application."""
    #initialises the window variable before the application starts.
    window = None
    """ try starts an exception-handling block.

load_inventory() retrieves previously saved product information.

load_batches() retrieves previously saved stock batch information.

The retrieved information is stored in inventory_data and batch_data."""
    try:
        inventory_data = load_inventory()
        batch_data = load_batches()
# creates the main Tkinter application window.
        window = tk.Tk()
        #sets the application window title to Grocery Inventory Management System.
        window.title(APP_TITLE)
        # specifies the dimensions of the application window.
        window.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
#creates an instance of the application class imported from gui.py.
        InventoryApplication(window, inventory_data, batch_data)
        #starts the Tkinter event loop, keeping the application open and allowing users to interact with it.
        window.mainloop()
#Handles file-related errors, such as missing files or permission problems.
#Handles invalid data values.
#Handles missing dictionary keys.
#Handles errors when reading CSV files.
    except (OSError, ValueError, KeyError, csv.Error) as error:
        messagebox.showerror(
            "Startup Error",
            f"Unable to load inventory or batch data:\n{error}",
            parent=window,
        )
        #Exception catches other unexpected errors that are not handled by the previous exception block.
    except Exception as error:
        #The error details are displayed in a message box.
        messagebox.showerror(
            "Application Error",
            f"An unexpected error occurred:\n{error}",
            parent=window,
        )
        #finally executes whether an exception occurs or not.
    finally:
        #checks whether the Tkinter window was created.
        if window is not None:
            try:
                #closes and releases the application window.
                window.destroy()
                # handles situations where the window has already been destroyed.
            except tk.TclError:
                #It allows the program to continue without performing another action when this error occurs.
                pass

#It is conditon to check whether a python file is being executed directly rather than imported as a module
#_name_ s a special python variable
if __name__ == "__main__":
    #main  is called only when the condition is true
    main()
