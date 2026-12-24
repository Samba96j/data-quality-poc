from fastmcp import FastMCP
import pandas as pd

mcp = FastMCP("DataQualityPOC")


@mcp.tool()
def resume_qualite(chemin: str) -> str:
    """Retourne un résumé simple de la qualité des données clients."""
    df = pd.read_csv(chemin, dtype=str, keep_default_na=False)
    total = len(df)
    sans_email = (df["email"] == "").sum()
    statut_inconnu = (df["statut"] == "inconnu").sum()
    return (
        f"Clients: {total} | "
        f"Emails manquants: {sans_email} | "
        f"Statuts inconnus: {statut_inconnu}"
    )


@mcp.tool()
def extraire_anomalies(chemin: str) -> str:
    """Liste les clients avec montant négatif ou statut inconnu."""
    df = pd.read_csv(chemin, dtype=str, keep_default_na=False)
    montants = pd.to_numeric(df["montant_achat"], errors="coerce")
    mask = (montants < 0) | (df["statut"] == "inconnu")
    lignes = df.loc[mask, ["nom", "montant_achat", "statut"]]
    if lignes.empty:
        return "Aucune anomalie détectée."
    return lignes.to_string(index=False)


if __name__ == "__main__":
    mcp.run()