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

## Agent IA & intégration LLM (`agent_ia_poc.py`)

Ce script montre comment transformer des données nettoyées en décisions d'automatisation :

1. Relit `clients_sales_clean.csv`.
2. Calcule les indicateurs métier : clients sans email, montants négatifs, statuts inconnus.
3. Construit un prompt destiné à un modèle de langage (LLM).
4. Appelle l'API **Google Gemini** (`google-genai`) pour générer des recommandations concrètes.
5. En l'absence de clé API (`GEMINI_API_KEY`), bascule automatiquement en mode démo.

### Sécurité
La clé API n'est jamais écrite dans le code : elle est lue depuis la variable d'environnement `GEMINI_API_KEY`.

### Exécution
```bash
pip install google-genai
export GEMINI_API_KEY="ta_cle_api"
python agent_ia_poc.py


## Serveur MCP minimal (`mcp_server_poc.py`)

Expose deux outils MCP via `fastmcp` :

- `resume_qualite(chemin)` : résumé des anomalies (clients, emails manquants, statuts inconnus).
- `extraire_anomalies(chemin)` : liste les clients avec montant négatif ou statut inconnu.

### Lancer le serveur
```bash
pip install fastmcp
python mcp_server_poc.py

![alt text](image.png)