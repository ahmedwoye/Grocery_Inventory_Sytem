import unittest # import the unittest module for testing
import tempfile # import the tempfile module for creating temporary files and directories
from pathlib import Path # import the Path class from the pathlib module for handling file paths
from unittest.mock import patch # import the patch function from the unittest.mock module for mocking objects

from algorithm import linear_search, bubble_sort # import the linear_search and bubble_sort functions from the algorithm module
from storage import load_inventory, save_inventory # import the load_inventory and save_inventory functions from the storage module


class TestInventoryAlgorithms(unittest.TestCase): # Define a test class for inventory algorithms
    """Test the inventory search and sorting algorithms.""" # comment describing the purpose of the test class

    def setUp(self): # define a setup method that runs before each test
        """Create sample inventory data for testing.""" # comment describing the purpose of the setup method

        self.inventory = { # define a sample inventory dictionary with product IDs as keys and product details as values
            "G0001": {
                "name": "Apples",
                "category": "Fruit",
                "price": 1.29,
                "quantity": 35,
                "reorder_level": 10
            },
            "G0002": {
                "name": "Milk",
                "category": "Dairy",
                "price": 1.50,
                "quantity": 20,
                "reorder_level": 5
            },
            "G0003": {
                "name": "Bread",
                "category": "Bakery",
                "price": 1.20,
                "quantity": 15,
                "reorder_level": 5
            }
        }
# def test_search_by_product_name(self):
    def test_search_by_product_name(self):
        """Check that a product can be found by name."""

        results = linear_search(self.inventory, "Apples") # perform a linear search for the product name "Apples" in the inventory

        self.assertEqual(len(results), 1) # assert that the length of the search results is 1
        self.assertEqual(results[0][0], "G0001") # assert that the product ID of the first search result is "G0001"

    def test_search_by_product_id(self): #define a test method for searching by product ID
        """Check that a product can be found by ID.""" # comment describing the purpose of the test method

        results = linear_search(self.inventory, "G0002") # perform a linear search for the product ID "G0002" in the inventory

        self.assertEqual(len(results), 1) # assert that the length of the search results is 1
        self.assertEqual(results[0][1]["name"], "Milk") # assert that the name of the product in the first search result is "Milk"

    def test_search_is_case_insensitive(self): #define a test method for case-insensitive search
        """Check that searches ignore capital letters.""" # comment describing the purpose of the test method

        results = linear_search(self.inventory, "apples") # perform a linear search for the product name "apples" (lowercase) in the inventory

        self.assertEqual(len(results), 1) # assert that the length of the search results is 1

    def test_search_returns_no_results(self): #define a test method for searching with no results
        """Check that an unknown product returns no results.""" # comment describing the purpose of the test method

        results = linear_search(self.inventory, "XYZ999") # perform a linear search for the product ID "XYZ999" (which does not exist in the inventory)

        self.assertEqual(len(results), 0) # assert that the length of the search results is 0, indicating no results were found

    def test_search_partial_product_name(self): #define a test method for searching by partial product name
        """Check that part of a product name can be searched.""" # comment describing the purpose of the test method

        results = linear_search(self.inventory, "App")

        self.assertEqual(len(results), 1) # assert that the length of the search results is 1
        self.assertEqual(results[0][1]["name"], "Apples") # assert that the name of the product in the first search result is "Apples"

    def test_bubble_sort_alphabetically(self): #define a test method for sorting products alphabetically
        """Check that products are sorted by name.""" # comment describing the purpose of the test method

        results = linear_search(self.inventory, "") # perform a linear search with an empty string to get all products in the inventory

        sorted_results = bubble_sort(results) # sort the search results alphabetically by product name using the bubble_sort function

        names = [    # create a list of product names from the sorted results
            product["name"] #name of the product
            for product_id, product in sorted_results # iterate through the sorted results, unpacking each product ID and product details
        ]

        self.assertEqual( # assert that the list of product names is equal to the expected sorted list of names
            names,
            ["Apples", "Bread", "Milk"] # expected sorted list of product names
        )

    def test_bubble_sort_does_not_change_original_list(self): #define a test method to check that sorting does not modify the original list
        """Check that sorting does not change the original list.""" # comment describing the purpose of the test method

        original_results = linear_search(self.inventory, "") # perform a linear search with an empty string to get all products in the inventory
        original_copy = original_results.copy() # create a copy of the original search results

        bubble_sort(original_results) # sort the original search results using the bubble_sort function

        self.assertEqual(original_results, original_copy) # assert that the original search results are equal to the copy, confirming that the original list was not modified by the sorting operation


class TestInventoryStorage(unittest.TestCase): # define a test class for inventory storage
    """Test saving and loading inventory CSV files.""" # comment describing the purpose of the test class

    def setUp(self): #  define a setup method that runs before each test
        """Create a temporary folder for storage tests."""

        self.temp_directory = tempfile.TemporaryDirectory() # create a temporary directory for storing test files

        self.test_file = ( # define the path for the test CSV file within the temporary directory
            Path(self.temp_directory.name) / "test_inventory.csv" # create a Path object for the test CSV file named "test_inventory.csv" within the temporary directory
        )

        self.inventory = { # define a sample inventory dictionary with product IDs as keys and product details as values
            "G0001": {
                "name": "Apples",
                "category": "Fruit",
                "price": 1.29,
                "quantity": 35,
                "reorder_level": 10
            }
        }

    def tearDown(self): # define a teardown method that runs after each test
        """Remove the temporary test folder."""

        self.temp_directory.cleanup() # clean up and remove the temporary directory created for the tests

    def test_save_and_load_inventory(self): # define a test method to check that inventory can be saved and loaded
        """Check that inventory can be saved and loaded."""

        with patch("storage.DATA_FILE", self.test_file): # patch the DATA_FILE variable in the storage module to use the test CSV file path

            save_inventory(self.inventory) # save the sample inventory to the test CSV file
            loaded_inventory = load_inventory() # load the inventory from the test CSV file

        self.assertEqual( # assert that the loaded inventory is equal to the original inventory
            loaded_inventory, # the inventory loaded from the CSV file
            self.inventory # the original sample inventory that was saved to the CSV file
        )

    def test_load_missing_file(self): # define a test method to check that loading a missing CSV file returns an empty dictionary
        """Check that a missing CSV file returns an empty dictionary."""

        with patch("storage.DATA_FILE", self.test_file): # patch the DATA_FILE variable in the storage module to use the test CSV file path

            loaded_inventory = load_inventory() # load the inventory from the test CSV file, which does not exist yet

        self.assertEqual(loaded_inventory, {}) # assert that the loaded inventory is an empty dictionary, indicating that no data was found in the missing CSV file

    def test_save_creates_csv_file(self): # define a test method to check that saving the inventory creates the CSV file
        """Check that saving creates the CSV file."""

        with patch("storage.DATA_FILE", self.test_file): # patch the DATA_FILE variable in the storage module to use the test CSV file path

            save_inventory(self.inventory) # save the sample inventory to the test CSV file

        self.assertTrue(self.test_file.exists()) # assert that the test CSV file exists after saving the inventory, confirming that the save operation created the file


if __name__ == "__main__": # check if the script is being run directly (not imported as a module)
    unittest.main() # run the unit tests defined in the script using the unittest framework
