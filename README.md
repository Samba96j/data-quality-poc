# Data Quality POC — Nettoyage, validation de données et Agent IA

## Objectif

Démontrer une démarche complète de nettoyage, structuration et validation de données clients avant exploitation par une solution d'intelligence artificielle ou un processus d'affaires.

## Architecture du projet

```mermaid
flowchart LR
    A["clients_sales.csv<br/>(données sales)"] --> B["clean_data.py<br/>(nettoyage & validation)"]
    B --> C["clients_sales_clean.csv"]
    C --> D["agent_ia_poc.py<br/>(analyse métier + prompt)"]
    D --> E["API Google Gemini<br/>(LLM)"]
    C --> F["mcp_server_poc.py<br/>(outils MCP)"]
    F --> G["Client MCP<br/>(Claude Desktop / Cursor / Agent)"]
```

## Données d'entrée

Le fichier `clients_sales.csv` contient volontairement des anomalies :

- doublons métier (même client avec deux identifiants) ;
- emails invalides ou manquants ;
- dates manquantes ou hétérogènes ;
- montants non numériques ou négatifs ;
- statuts manquants ;
- espaces parasites.

## 1. Nettoyage des données (`clean_data.py`)

Le script `clean_data.py` :

1. charge le CSV en texte pour éviter les erreurs de type ;
2. supprime les doublons selon la clé métier `nom + email + telephone` ;
3. nettoie les espaces ;
4. valide les emails avec une expression régulière ;
5. normalise les dates au format ISO `AAAA-MM-JJ` ;
6. convertit les montants en numérique et signale les valeurs négatives ;
7. remplace les statuts vides par `inconnu` ;
8. génère `clients_sales_clean.csv`.

### Exécution

```bash
pip install pandas
python clean_data.py
```

### Résultat attendu

```text
Lignes avant nettoyage : 10
Lignes après nettoyage : 9
Doublons supprimés : 1
Montants négatifs détectés : 1
Fichier créé : clients_sales_clean.csv
```

## 2. Agent IA & intégration LLM (`agent_ia_poc.py`)

Ce script transforme les données nettoyées en recommandations d'automatisation :

1. relit `clients_sales_clean.csv` ;
2. calcule les indicateurs métier : clients sans email, montants négatifs, statuts inconnus ;
3. construit un prompt destiné à un modèle de langage (LLM) ;
4. appelle l'API **Google Gemini** (`google-genai`) pour générer des recommandations concrètes ;
5. en l'absence de clé API (`GEMINI_API_KEY`), bascule automatiquement en mode démo.

### Sécurité

La clé API n'est jamais écrite dans le code : elle est lue depuis la variable d'environnement `GEMINI_API_KEY`.

### Exécution (PowerShell — Windows)

```powershell
pip install google-genai
$env:GEMINI_API_KEY = "ta_cle_api"
python agent_ia_poc.py
```

### Exécution (Bash — Linux / macOS)

```bash
pip install google-genai
export GEMINI_API_KEY="ta_cle_api"
python agent_ia_poc.py
```

## 3. Serveur MCP minimal (`mcp_server_poc.py`)

Expose deux outils MCP via `fastmcp` :

- `resume_qualite(chemin)` : résumé des anomalies (clients, emails manquants, statuts inconnus) ;
- `extraire_anomalies(chemin)` : liste les clients avec montant négatif ou statut inconnu.

### Lancer le serveur

```bash
pip install fastmcp
python mcp_server_poc.py
```

Le serveur fonctionne en transport `stdio` et peut être connecté à un client compatible MCP (Claude Desktop, Cursor, etc.).

![Serveur MCP FastMCP en cours d'exécution](image.png)

## Installation des dépendances

Toutes les dépendances Python sont listées dans `requirements.txt` :

```bash
pip install -r requirements.txt
```

## Compétences démontrées

- Python, pandas, expressions régulières ;
- qualité, structuration et validation des données ;
- intégration d'API REST et de modèles de langage (Google Gemini) ;
- protocole MCP (Model Context Protocol) avec FastMCP ;
- Git, GitHub et documentation technique ;
- gestion sécurisée des secrets via variables d'environnement.

## Auteur

**Samba Coumba Ba**  
GitHub : [Samba96j](https://github.com/Samba96j)  
Dépôt : [data-quality-poc](https://github.com/Samba96j/data-quality-poc)