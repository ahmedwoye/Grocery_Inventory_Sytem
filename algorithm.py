def linear_search(inventory, search_term): # def linear_search(inventory, search_term):
    """
    Search for products by ID or name.

    Returns a list of matching product records.
    """
# array to hold search results
    results = []

    # Normalize the search term for case-insensitive comparison
    search_term = search_term.lower().strip()


# Loop through the inventory and check for matches
    for product_id, product in inventory.items():


# Check if the search term matches the product ID or name
        if (
            search_term in product_id.lower()
            or search_term in product["name"].lower()

            # Check if the search term matches the product ID or name
        ):
            results.append((product_id, product))
# Return the list of matching products
    return results

# bubble sort function to sort products alphabetically by name
def bubble_sort(products):
    """
    Sort products alphabetically by product name.

    Returns a sorted list of products.
    """
# Create a copy of the products list to avoid modifying the original
    sorted_products = products.copy()


# Get the number of products to sort
    n = len(sorted_products)

# Perform bubble sort algorithm
    for i in range(n):


# Initialize a flag to track if any swaps were made during this pass
        swapped = False


# Loop through the list, comparing adjacent products
        for j in range(0, n - i - 1):

# Compare the names of adjacent products (case-insensitive)
            if (
                sorted_products[j][1]["name"].lower()
                > sorted_products[j + 1][1]["name"].lower()
            ):
# Swap the products if they are in the wrong order
                sorted_products[j], sorted_products[j + 1] = (
                    sorted_products[j + 1],
                    sorted_products[j]
                )
# Set the swapped flag to True to indicate that a swap occurred
                swapped = True
# If no swaps were made during this pass, the list is sorted, and we can exit early
        if not swapped:
            break
# Return the sorted list of products
    return sorted_products
