import time
from data_structures.heap import MaxHeap
from data_structures.bst import BST
from data_structures.hashmap import HashMap
from utils.fetch_data import fetch_stock_data
from utils.visualize import create_table, live_display

# List of stock symbols to track
SYMBOLS = ["AAPL", "MSFT", "TSLA", "AMZN", "GOOG", "NVDA", "META", "NFLX"]

def build_table():
    """Fetch live data, build data structures, and return a formatted table."""
    stock_data = fetch_stock_data(SYMBOLS)
    
    # Initialize data structures
    bst = BST()           # For sorted stock listing
    heap = MaxHeap()      # For top gainers
    hashmap = HashMap()   # For quick lookup

    # Insert data into structures
    for symbol, price, change in stock_data:
        bst.insert(symbol, price)
        heap.insert((symbol, change))
        hashmap.put(symbol, (price, change))

    # Get sorted stocks by name (symbol, price)
    sorted_symbols = bst.inorder()

    # Combine price + change for each stock
    sorted_data = []
    for symbol, price in sorted_symbols:
        value = hashmap.get(symbol)
        if value:  # prevent NoneType errors
            _, change = value
            sorted_data.append((symbol, price, change))

    # Get top 5 performers
    top_stocks = heap.get_top_n(5)
    return create_table(sorted_data, top_stocks)


if __name__ == "__main__":
    print("📈 Starting Real-Time Stock Data Analyzer...")
    print("Press Ctrl+C to stop.\n")
    time.sleep(2)

    # Display live dashboard
    live_display(build_table, interval=2)
