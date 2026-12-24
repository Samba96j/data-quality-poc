import os
import pandas as pd
import requests 
from google import genai

# 1) LECTURE DU FICHIER NETTOYÉ
df = pd.read_csv("clients_sales_clean.csv", dtype=str, keep_default_na=False)

# 2) ANALYSE MÉTIER
total = len(df)
sans_email = (df["email"] == "").sum()

# Conversion des montants en nombres avant comparaison
montants = pd.to_numeric(df["montant_achat"], errors="coerce")
montants_neg = (montants < 0).sum()

statut_inconnu = (df["statut"] == "inconnu").sum()

# 3) PROMPT POUR LE LLM
prompt = f"""Tu es assistant d'affaires.
Nous avons {total} clients.
Anomalies : {sans_email} email(s) vide(s), {montants_neg} montant(s) négatif(s), {statut_inconnu} statut(s) inconnu(s).
Propose 2 actions d'automatisation concrètes en 5 lignes maximum."""

# 4) APPEL À L'API GEMINI
try:
    client = genai.Client()  # Lit GEMINI_API_KEY depuis l'environnement
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",  # ou un modèle plus récent comme gemini-3.6-flash
        contents=prompt,
    )
    reponse_ia = response.text
except Exception as e:
    reponse_ia = f"[ERREUR API] Impossible de contacter Gemini : {e}"

print("=== PROMPT ENVOYÉ ===")
print(prompt)
print("=== RÉPONSE AGENT IA ===")
print(reponse_ia)