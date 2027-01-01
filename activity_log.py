import logging # import the logging module to enable logging functionality in the application
from pathlib import Path # import the Path class from the pathlib module for handling file paths

# Create the logs folder
LOG_FOLDER = Path(__file__).parent / "logs" # create a Path object for the logs folder located in the same directory as this script
LOG_FOLDER.mkdir(parents=True, exist_ok=True) # create the logs folder if it doesn't exist, allowing for the creation of parent directories if necessary

# Set the log file location
LOG_FILE = LOG_FOLDER / "inventory.log"

# Configure logging
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    encoding="utf-8",
    force=True
)

# Create application logger
logger = logging.getLogger("InventorySystem")

# Define logging functions for different activities and events in the application success
def log_activity(message):
    """Record a successful application activity."""
    # Log the activity with INFO level
    logger.info(message)

# Define specific logging functions for various events in the inventory management system application error
def log_error(message):
    """Record an application error."""

    # Log the error with ERROR level
    logger.error(message)

# Define specific logging functions for various events in the inventory management system warning
def log_warning(message):
    """Record a warning in the application."""

    # Log the warning with WARNING level
    logger.warning(message)

# Define specific logging functions for various events in the inventory management system add product
def log_product_added(product_id, name):
    """Record when a new product is added."""

    # Log the product addition with INFO level
    log_activity(f"Product added: {product_id} - {name}")

# Define specific logging functions for various events in the inventory management system update product
def log_product_updated(product_id, name):
    """Record when an existing product is updated."""

    # Log the product update with INFO level
    log_activity(f"Product updated: {product_id} - {name}")

# Define specific logging functions for various events in the inventory management system delete product
def log_product_deleted(product_id):
    """Record when a product is deleted."""
    # Log the product deletion with INFO level
    log_activity(f"Product deleted: {product_id}")

# Define specific logging functions for various events in the inventory management system search inventory
def log_inventory_search(search_term, result_count):
    """Record an inventory search and its result count."""

    # Log the inventory search with INFO level
    log_activity(
        f"Inventory search: '{search_term}' - "

        # Log the number of results found for the search term
        f"{result_count} result(s) found"
    )

# Define specific logging functions for various events in the inventory management system record inventory view
def log_inventory_viewed(product_count):
    """Record when the inventory list is opened."""

# Log the inventory view with INFO level
    log_activity(
        f"Inventory viewed: {product_count} product(s) displayed"
    )

# Define specific logging functions for various events in the inventory management system record stock report view
def log_report_viewed(total_products, total_stock, total_value):
    """Record when the stock report is opened."""

    # Log the stock report view with INFO level
    log_activity(
        f"Stock report viewed: {total_products} products, "
        f"{total_stock} stock units, "
        f"inventory value £{total_value:.2f}"
    )

# Define specific logging functions for various events in the inventory management system record inventory file operation errors
def log_file_error(operation, error):
    """Record an inventory file operation error."""
    log_error(f"File operation '{operation}' failed: {error}")

# Define specific logging functions for various events in the inventory management system record invalid user input
def log_validation_error(field, reason):
    """Record invalid user input."""
    log_warning(f"Validation failed for {field}: {reason}")
