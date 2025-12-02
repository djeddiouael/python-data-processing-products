import sys
import os
import time

# IMPORTANT: Ajoutez le chemin correct
sys.path.append('..')

from utils.product import Product

def main():
    file_path = 'data/raw/medium_data.txt'
    print(f"Traitement de {file_path}...")
    
    start = time.time()
    total = 0.0
    count = 0
    error_count = 0
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                if not line:
                    continue
                
                try:
                    name, price_str, qty_str = line.split(',')
                    price = float(price_str)
                    quantity = int(qty_str)
                    
                    product = Product(name, price, quantity)
                    total += product.total_value()
                    count += 1
                    
                    # Afficher la progression
                    if count % 20000 == 0:
                        elapsed = time.time() - start
                        print(f"  {count:,} produits traités ({elapsed:.1f}s)")
                        
                except (ValueError, IndexError) as e:
                    error_count += 1
                    continue
    
    except FileNotFoundError:
        print(f"ERREUR: Fichier non trouvé: {file_path}")
        return
    
    end_time = time.time()
    elapsed = end_time - start
    
    print(f"\n{'='*50}")
    print(f"RÉSULTATS:")
    print(f"  Produits traités: {count:,}")
    print(f"  Erreurs ignorées: {error_count:,}")
    print(f"  Ventes totales: {total:,.2f}€")
    
    if count > 0:
        print(f"  Moyenne par produit: {total/count:,.2f}€")
    
    print(f"\nPERFORMANCE:")
    print(f"  Temps total: {elapsed:.2f} secondes")
    print(f"  Vitesse: {count/elapsed:,.0f} produits/seconde")
    
    return total

if __name__ == "__main__":
    main()
