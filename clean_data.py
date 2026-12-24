# ------------------------------------------------------------
# Projet : Data Quality POC
# Objectif : nettoyer et valider un fichier de données clients
#            avant exploitation par une solution IA / un processus métier.
# Auteur : Samba Coumba Ba
# ------------------------------------------------------------

import pandas as pd

# 1) LECTURE DU FICHIER
# dtype=str : on force toutes les colonnes en texte pour éviter
#             que "telephone" ou "montant_achat" soient lus comme nombres.
# keep_default_na=False : on garde les cellules vides comme chaînes ""
#                         au lieu de NaN, ce qui simplifie le nettoyage.
df = pd.read_csv("clients_sales.csv", dtype=str, keep_default_na=False)

# On mémorise le nombre de lignes AVANT nettoyage pour comparer à la fin.
n0 = len(df)

# 2) SUPPRESSION DES DOUBLONS MÉTIER
# On ne compare pas id_client (car 1 et 3 sont différents pour Awa Diop),
# mais la clé métier : même nom, même email, même téléphone = même client.
df = df.drop_duplicates(subset=["nom", "email", "telephone"])

# 3) NETTOYAGE DES CHAÎNES DE CARACTÈRES
# astype(str) : sécurité si une colonne n’est pas déjà du texte.
# .str.strip() : enlève les espaces au début et à la fin.
for c in ["nom", "email", "telephone", "ville", "statut"]:
    df[c] = df[c].astype(str).str.strip()

# 4) VALIDATION DES EMAILS
# Expression régulière : local@domaine.extension (extension >= 2 lettres)
# str.match() renvoie True si l'email respecte exactement ce format, False sinon.
ok = df["email"].str.match(r"^[\w\.-]+@[\w\.-]+\.\w{2,}$")

# ~ok = l'inverse de ok (donc les emails invalides)
# On remplace ces emails invalides par une chaîne vide "".
df.loc[~ok, "email"] = ""

# 5) NORMALISATION DES DATES
# to_datetime(..., dayfirst=True) : gère les formats jj/mm/aaaa et aaaa-mm-jj.
# errors="coerce" : une date invalide devient NaT (valeur manquante).
# Ensuite, on reformate en AAAA-MM-JJ ; les NaT deviennent "".
df["date_inscription"] = pd.to_datetime(
    df["date_inscription"], dayfirst=True, errors="coerce"
).dt.strftime("%Y-%m-%d").fillna("")

# 6) CONVERSION DES MONTANTS EN NOMBRE
# errors="coerce" : "abc" ou vide devient NaN (valeur numérique manquante).
df["montant_achat"] = pd.to_numeric(df["montant_achat"], errors="coerce")

# Détection des anomalies métier : montants négatifs
negatifs = (df["montant_achat"] < 0).sum()

# 7) GESTION DES STATUTS MANQUANTS
# Si le statut est vide, on le remplace par "inconnu" pour ne pas laisser de trou.
df.loc[df["statut"] == "", "statut"] = "inconnu"

# 8) SAUVEGARDE DU FICHIER NETTOYÉ
df.to_csv("clients_sales_clean.csv", index=False)

# 9) RAPPORT SIMPLE DANS LE TERMINAL
print("Lignes avant nettoyage :", n0)
print("Lignes après nettoyage :", len(df))
print("Doublons supprimés :", n0 - len(df))
print("Montants négatifs détectés :", negatifs)
print("Fichier créé : clients_sales_clean.csv")