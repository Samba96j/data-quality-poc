import os
import pandas as pd
import requests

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
Propose 2 actions d'automatisation concrètes en 3 lignes maximum."""

# 4) Appel API REST (si variable d'environnement définie), sinon mode démo
api_key = os.getenv("LLM_API_KEY", "")

if api_key:
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    data = {
        "model": "llama3-8b-8192",
        "messages": [{"role": "user", "content": prompt}],
    }
    r = requests.post(url, headers=headers, json=data, timeout=15)
    response = r.json()["choices"][0]["message"]["content"]
else:
    response = (
        "[MODE DÉMO] 1) Relance automatique pour collecter les emails manquants. "
        "2) Contrôle manuel des montants négatifs avant facturation."
    )

print("=== PROMPT ENVOYÉ ===")
print(prompt)
print("=== RÉPONSE AGENT IA ===")
print(response)