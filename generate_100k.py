import random

products = ["Laptop", "Phone", "Tablet", "Monitor", "Camera"]

print("Génération de 100,000 produits...")

with open('data/raw/medium_data.txt', 'w') as f:
    for i in range(100000):
        name = random.choice(products)
        price = round(random.uniform(100, 2000), 2)
        quantity = random.randint(1, 50)
        f.write(f"{name},{price},{quantity}\n")
        
        if i > 0 and i % 20000 == 0:
            print(f"  {i:,} produits générés...")

print(f"✓ Fichier créé: data/raw/medium_data.txt")
