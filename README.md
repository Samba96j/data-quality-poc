# Data Quality POC — Nettoyage et validation de données clients

## Objectif
Démontrer une démarche de nettoyage, structuration et validation de données clients avant exploitation par une solution IA ou un processus d'affaires.

## Données d'entrée
`clients_sales.csv` contient volontairement des anomalies :
- doublons métier (même client avec deux identifiants)
- emails invalides ou manquants
- dates manquantes ou hétérogènes
- montants non numériques ou négatifs
- statuts manquants
- espaces parasites

## Traitement
Le script `clean_data.py` :
1. charge le CSV en texte pour éviter les erreurs de type ;
2. supprime les doublons selon la clé métier `nom + email + telephone` ;
3. nettoie les espaces ;
4. valide les emails avec une expression régulière ;
5. normalise les dates au format ISO `AAAA-MM-JJ` ;
6. convertit les montants en numérique et signale les valeurs négatives ;
7. remplace les statuts vides par `inconnu` ;
8. génère `clients_sales_clean.csv`.

## Exécution
```bash
pip install pandas
python clean_data.py