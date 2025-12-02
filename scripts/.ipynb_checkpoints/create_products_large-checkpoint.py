# scripts/create_products_large.py

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'utils'))

from utils.product import Product

def process_large_file(file_path):
    total_sales = 0.0
    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            stripped = line.strip()
            if not stripped:
                continue
            parts = stripped.split(',')
            if len(parts) != 3:
                continue
            try:
                name, price_str, qty_str = parts
                price = float(price_str)
                quantity = int(qty_str)
                product = Product(name, price, quantity)
                total_sales += product.total_value()
            except ValueError:
                continue
    
    print(f"Total Sales for 1M products: {total_sales}")

if __name__ == "__main__":
    file_path = os.path.join('data', 'raw', 'large_data.txt')
    process_large_file(file_path)