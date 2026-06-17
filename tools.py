import pandas as pd
import os

def read_sales_data(file_path: str = "sales_data.csv") -> str:
    """Reads historical sales and inventory data from a CSV file.

    Args:
        file_path: The path to the sales CSV file. Defaults to 'sales_data.csv'.

    Returns:
        A string representing the sales data table, or an error message if reading fails.
    """
    try:
        if not os.path.exists(file_path):
            return f"Error: Sales data file not found at {file_path}. Please check the path."
        
        # Read the CSV file using pandas
        df = pd.read_csv(file_path)
        
        # Convert to string for the LLM to inspect
        return df.to_string(index=False)
    except Exception as e:
        return f"Error reading sales data: {str(e)}"

def save_purchase_order(content: str, file_path: str = "draft_purchase_order.txt") -> str:
    """Saves a draft of a purchase order to a text file.

    Args:
        content: The text content of the purchase order draft.
        file_path: The path of the file to save. Defaults to 'draft_purchase_order.txt'.

    Returns:
        A success message with the file path, or an error message if writing fails.
    """
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Success: Purchase order saved to {os.path.abspath(file_path)}"
    except Exception as e:
        return f"Error saving purchase order: {str(e)}"
