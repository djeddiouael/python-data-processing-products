## 🎯 Présentation

Ce projet a été développé dans le cadre d'un TP de Data Science. Il illustre :
- Le traitement de données structurées (produits : nom, prix, quantité)
- Des techniques d'optimisation mémoire pour gros volumes
- La visualisation de données avec Matplotlib
- L'analyse statistique de ventes

**Objectifs pédagogiques :**
- Comprendre la différence entre chargement complet et traitement en streaming
- Gérer efficacement la mémoire avec de grandes datasets
- Créer des visualisations pertinentes
- Structurer un projet Python professionnel

## ✨ Fonctionnalités

### 🔧 **Traitement des données**
- ✅ Nettoyage automatique des lignes vides et espaces
- ✅ Parsing robuste avec gestion d'erreurs
- ✅ Support de multiples formats de données
- ✅ Validation des types (float pour prix, int pour quantité)

### ⚡ **Performance optimisée**
- 🐇 **Mode rapide** : Chargement en mémoire pour petits fichiers (< 10 000 lignes)
- 🐘 **Mode scalable** : Lecture ligne par ligne pour fichiers volumineux
- 📊 **Monitoring** : Temps d'exécution et utilisation mémoire
- 🔄 **Streaming** : Traitement sans charger tout en RAM

### 📈 **Analyse et Visualisation**
- 📊 Diagrammes en barres des ventes par produit
- 🥧 Diagrammes circulaires de répartition
- 📉 Nuages de points prix vs quantité
- 📋 Statistiques descriptives (moyenne, total, min, max)
- 💾 Export des résultats en CSV

### 🧪 **Tests de performance**
- ✅ 5 produits (données de test)
- ✅ 100 000 produits (test de performance)
- ✅ 1 000 000 produits (test extrême)
