import random

products = ["Laptop", "Phone", "Tablet", "Monitor", "Camera", 
            "Headphones", "Keyboard", "Mouse", "Printer", "Speaker"]

print("Génération de 1,000,000 produits...")

with open('data/raw/real_large_data.txt', 'w') as f:
    for i in range(1000000):
        name = random.choice(products)
        price = round(random.uniform(50, 5000), 2)
        quantity = random.randint(1, 100)
        f.write(f"{name}_{i%10000},{price},{quantity}\n")
        
        # Afficher la progression
        if i > 0 and i % 100000 == 0:
            print(f"  {i:,} produits générés...")

print(f"✓ Fichier créé: data/raw/real_large_data.txt")
print(f"  Taille: environ 50-70MB")
