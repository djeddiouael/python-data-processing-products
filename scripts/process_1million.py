import sys
import os
import time

sys.path.append('..')
from utils.product import Product

def process_huge_file(file_path):
    print(f"Début du traitement: {file_path}")
    start_time = time.time()
    
    total_sales = 0.0
    count = 0
    error_count = 0
    
    # Pour surveiller la mémoire
    import psutil
    process = psutil.Process()
    
    with open(file_path, 'r', encoding='utf-8') as file:
        for line_num, line in enumerate(file, 1):
            try:
                stripped = line.strip()
                if not stripped:
                    continue
                
                parts = stripped.split(',')
                if len(parts) != 3:
                    error_count += 1
                    continue
                
                name, price_str, qty_str = parts
                price = float(price_str)
                quantity = int(qty_str)
                
                product = Product(name, price, quantity)
                total_sales += product.total_value()
                count += 1
                
                # Afficher la progression
                if count % 100000 == 0:
                    elapsed = time.time() - start_time
                    mem_mb = process.memory_info().rss / 1024 / 1024
                    print(f"  {count:,} produits | "
                          f"Temps: {elapsed:.1f}s | "
                          f"Mémoire: {mem_mb:.1f}MB")
                    
            except ValueError:
                error_count += 1
                continue
    
    end_time = time.time()
    elapsed = end_time - start_time
    
    print("\n" + "="*60)
    print("RÉSULTATS FINAUX:")
    print(f"  Produits traités avec succès: {count:,}")
    print(f"  Lignes erronées ignorées: {error_count:,}")
    print(f"  Ventes totales: {total_sales:,.2f}€")
    
    if count > 0:
        avg_per_product = total_sales / count
        print(f"  Moyenne par produit: {avg_per_product:,.2f}€")
    
    print(f"\nPERFORMANCE:")
    print(f"  Temps total: {elapsed:.2f} secondes")
    print(f"  Vitesse: {count/elapsed:,.0f} produits/seconde")
    print(f"  Mémoire max utilisée: {process.memory_info().rss/1024/1024:.1f} MB")
    
    return total_sales

if __name__ == "__main__":
    file_path = os.path.join('data', 'raw', 'real_large_data.txt')
    
    if os.path.exists(file_path):
        process_huge_file(file_path)
    else:
        print(f"Fichier non trouvé: {file_path}")
        print("Créez-le d'abord avec: python3 generate_1million.py")
