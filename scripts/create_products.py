import sys
import os

# Ajoute le dossier parent au chemin Python
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from utils.helpers import clean_lines, parse_products
from utils.product import Product

def main():
    # Chemin du fichier
    file_path = os.path.join('data', 'raw', 'data.txt')
    
    # Lecture du fichier
    print(f"Lecture du fichier: {file_path}")
    with open(file_path, 'r', encoding='utf-8') as file:
        raw_lines = file.readlines()
    
    # Nettoyage
    cleaned_lines = clean_lines(raw_lines)
    print(f"Lignes après nettoyage: {len(cleaned_lines)}")
    
    # Parsing
    parsed_data = parse_products(cleaned_lines)
    print(f"Produits parsés: {len(parsed_data)}")
    
    # Création des objets Product
    products = []
    total_sales = 0.0
    
    print("\nDétails par produit:")
    print("-" * 40)
    
    for name, price, quantity in parsed_data:
        product = Product(name, price, quantity)
        products.append(product)
        product_total = product.total_value()
        total_sales += product_total
        print(f"{name:15} | {price:8.2f}€ × {quantity:2} = {product_total:8.2f}€")
    
    print("-" * 40)
    print(f"\nTotal Sales: {total_sales:.2f}€")
    
    return products, total_sales

if __name__ == "__main__":
    main()
