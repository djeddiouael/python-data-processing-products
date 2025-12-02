import sys
import os

# CORRECTION : Ajoute le dossier parent (lab3-data-science) au path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from utils.product import Product

def process_large_file(file_path):
    total_sales = 0.0
    count = 0
    
    print(f"Traitement du fichier: {file_path}")
    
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
                product_total = product.total_value()
                total_sales += product_total
                count += 1
                
                # Afficher la progression pour les gros fichiers
                if count % 1000 == 0:
                    print(f"  Traités: {count} produits...")
                    
            except ValueError:
                continue
    
    print(f"\nRÉSULTAT:")
    print(f"  Nombre de produits: {count}")
    print(f"  Ventes totales: {total_sales}")
    
    return total_sales

if __name__ == "__main__":
    # Utilisez un chemin relatif
    current_dir = os.path.dirname(__file__)
    file_path = os.path.join(current_dir, '..', 'data', 'raw', 'large_data.txt')
    
    # Vérifiez si le fichier existe
    if os.path.exists(file_path):
        process_large_file(file_path)
    else:
        print(f"ERREUR: Fichier non trouvé: {file_path}")
        print("Créez d'abord le fichier avec:")
        print("  cp data/raw/data.txt data/raw/large_data.txt")
