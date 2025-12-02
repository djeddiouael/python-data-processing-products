# utils/helpers.py

def clean_lines(lines):
    """
    Nettoie une liste de chaînes : supprime les lignes vides et les espaces inutiles.
    """
    cleaned = []
    for line in lines:
        stripped = line.strip()
        if stripped:  # si la ligne n'est pas vide après strip
            cleaned.append(stripped)
    return cleaned

def parse_products(lines):
    """
    Parse une liste de chaînes formatées "nom,prix,quantité" en tuples.
    Ignore les lignes mal formatées.
    """
    products = []
    for line in lines:
        parts = line.split(',')
        if len(parts) == 3:
            try:
                name = parts[0].strip()
                price = float(parts[1].strip())
                quantity = int(parts[2].strip())
                products.append((name, price, quantity))
            except ValueError:
                continue  # ignore les lignes mal formatées
    return products