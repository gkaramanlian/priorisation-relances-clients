"""Ignévia — préparation après extraction SQL. Depuis notebooks/ : %run ../scripts/pipeline.py"""
from pathlib import Path
import logging
import sys
import pandas as pd

RACINE = Path(__file__).resolve().parent.parent
RAW = RACINE / "data/raw"
PROCESSED = RACINE / "data/processed"

journal = logging.getLogger("ignevia")
journal.setLevel(logging.INFO)
journal.propagate = False

# Seules les colonnes utiles aux traitements sont conservées.
COLONNES = {
    "balance": {
        "Période": "periode", "ASW": "asw", "CMS": "cms",
        "Raison Sociale": "raison_sociale", "Siren": "siren", "Siret": "siret",
        "Pièce": "piece", "Date Document": "date_document", "Date délai": "date_echeance",
        "Montant Total": "montant_total", "Montant Restant": "montant_restant",
        "Type transaction": "type_transaction", "Montant Non échu": "montant_non_echu",
        "Montant 1/30": "montant_1_30", "Montant 31/60": "montant_31_60",
        "Montant 61/90": "montant_61_90", "Montant 91/180": "montant_91_180",
        "Montant 181/360": "montant_181_360", "Montant 361+": "montant_361_plus",
        "Stop": "stop", "Délai Règlt": "delai_reglement",
        "Charge_recouvrement": "charge_recouvrement", "Contrat": "contrat",
        "Date_signature": "date_signature", "Frequence_annuelle": "frequence_annuelle"
    },
    "portfolio": {
        "Cle programme": "cle_programme", "Compte #": "cms", "AS400": "asw",
        "Contrat #": "contrat", "Type de client": "type_client",
        "Actif / Inactif": "statut_compte", "Programme Actif/Inactif": "statut_programme",
        "Cause désactivation": "cause_desactivation", "Date désactivation": "date_desactivation",
        "Valeur contrat": "valeur_contrat", "Mode facturation": "mode_facturation"
    },
    "litiges": {
        "NumLitige": "numero_litige", "npiece": "piece",
        "date_creation": "date_creation_litige", "date_action": "date_action_litige",
        "Commentaires": "motif_litige", "StatutLitige": "statut_litige"
    },
    "creditsafe": {
        "Account #": "cms", "JUGEMENT": "jugement", "DATE_JUGEMENT": "date_jugement",
        "RADIATION": "radiation", "DATE_RADIATION": "date_radiation",
        "DC_STATUT_LIBELLE": "statut_juridique"
    },
    "public": {"Identifiant": "siret"},
    "score": {"SIREN": "siren", "Score_simule_sur_100": "score_solvabilite"},
    "fd32": {
        "CMS": "cms", "Nb_factures_reglees_36m": "nb_factures_reglees_36m",
        "Retard_moyen_36m_j": "retard_moyen_36m_j",
        "Taux_paiement_retard_36m_pct": "taux_paiement_retard_36m_pct"
    },
    "calendrier": {"Annee": "annee", "Mois": "mois", "Nombre_jours_ouvres": "nombre_jours_ouvres"}
}
PORTFEUILLES = ["AD", "R", "Complementaire"]


def charger():
    """Reconnaître les exports sql_*.csv par leurs en-têtes."""
    tables = {}
    for chemin in sorted(RAW.glob("sql_*.csv")):
        df = pd.read_csv(chemin, sep=";", encoding="utf-8-sig", low_memory=False)
        df.columns = df.columns.str.strip()
        for nom, colonnes in COLONNES.items():
            if not set(colonnes).issubset(df.columns):
                continue
            if nom == "portfolio":
                mots = chemin.stem.lower().replace("-", "_").split("_")
                if "compl" in chemin.stem.lower() or "manquant" in chemin.stem.lower():
                    nom = "Complementaire"
                elif "ad" in mots or "a&d" in mots:
                    nom = "AD"
                elif "r" in mots:
                    nom = "R"
                else:
                    raise ValueError(f"Portefeuille non reconnu : {chemin.name}")
            if nom in tables:
                raise ValueError(f"Deux exports pour {nom}. Vérifier data/raw.")
            tables[nom] = df
            journal.info("%s : %s lignes (%s)", nom, len(df), chemin.name)
            break
    attendues = (set(COLONNES) - {"portfolio"}) | set(PORTFEUILLES)
    manque = attendues - set(tables)
    if manque:
        raise ValueError(f"Exports manquants ou en-têtes différents : {sorted(manque)}. Vérifier {RAW}")
    return tables


def nettoyer(tables):
    """Conserver les avoirs et les valeurs manquantes justifiées."""
    avant = len(tables["litiges"])
    tables["litiges"] = tables["litiges"].drop_duplicates()
    journal.info("Doublons de litiges supprimés : %s", avant - len(tables["litiges"]))
    for nom, df in tables.items():
        colonnes = COLONNES["portfolio" if nom in PORTFEUILLES else nom]
        tables[nom] = df[list(colonnes)].rename(columns=colonnes)
    return tables


def homogeneiser(tables):
    for df in tables.values():
        for col in df.columns:
            if col.startswith("date_"):
                df[col] = pd.to_datetime(df[col])
        for col, taille in [("siren", 9), ("siret", 14)]:
            if col in df:
                df[col] = df[col].astype("string").str.zfill(taille)
                if df[col].isna().any() or not df[col].str.isdigit().all() or not (df[col].str.len() == taille).all():
                    raise ValueError(f"Format incorrect : {col}")
    b = tables["balance"]
    b["periode"] = pd.to_datetime(b["periode"].astype(str).str.zfill(6), format="%d%m%y")
    if b["periode"].nunique() != 1:
        raise ValueError("Une seule période comptable est attendue.")
    journal.info("Formats harmonisés. Clôture : %s", b["periode"].max().date())
    return tables


def assembler(tables):
    for nom in PORTFEUILLES:
        tables[nom]["source_portfolio"] = nom
    portfolios = pd.concat([tables[nom] for nom in PORTFEUILLES], ignore_index=True)
    b = tables["balance"].merge(portfolios.drop(columns="cms"), on=["asw", "contrat"],
                                  how="left", validate="many_to_one")

    # Inclure toute la journée suivant la clôture, même si les actions sont horodatées.
    limite = b["periode"].max() + pd.Timedelta(days=2)
    litiges = tables["litiges"]
    if litiges["date_action_litige"].isna().any():
        raise ValueError("Date d'action manquante.")
    litiges = litiges[litiges["date_action_litige"] < limite]
    if litiges.duplicated(["numero_litige", "date_action_litige"]).any():
        raise ValueError("Plusieurs actions à la même date pour un litige.")
    derniers = litiges.sort_values("date_action_litige").drop_duplicates("numero_litige", keep="last")
    b = b.merge(derniers, on="piece", how="left", validate="one_to_one")
    b["litige_ouvert"] = b["statut_litige"].isin(["Nouveau", "En cours"])
    b = b.merge(tables["creditsafe"], on="cms", how="left", validate="many_to_one")
    b["client_public"] = b["siren"].isin(tables["public"]["siret"].str[:9])
    b = b.merge(tables["score"], on="siren", how="left", validate="many_to_one")
    b = b.merge(tables["fd32"], on="cms", how="left", validate="many_to_one")
    journal.info("Balance enrichie : %s lignes, %s colonnes", *b.shape)
    return b


def controler(b, initiale, calendrier):
    montants = ["montant_restant", "montant_non_echu"]
    avant = initiale.set_index("piece")[montants].sort_index()
    apres = b.set_index("piece")[montants].sort_index()
    obligatoires = list(initiale.columns) + ["cle_programme", "nb_factures_reglees_36m"]
    controles = {
        "volume": len(b) == len(initiale) > 0 and b.shape[1] == 50,
        "unicité des pièces": b["piece"].is_unique,
        "champs obligatoires": not b[obligatoires].isna().any().any(),
        "dates": all(pd.api.types.is_datetime64_any_dtype(b[c]) for c in b
                     if c.startswith("date_") or c == "periode"),
        "montants par pièce": avant.equals(apres),
        "échéances": (b["date_echeance"] >= b["date_document"]).all(),
        "calendrier": (not calendrier.empty and not calendrier.isna().any().any()
                       and not calendrier.duplicated(["annee", "mois"]).any()
                       and calendrier["mois"].between(1, 12).all()
                       and calendrier["nombre_jours_ouvres"].between(1, 23).all()
                       and (calendrier.groupby("annee").size() == 12).all())
    }
    for nom, ok in controles.items():
        if not ok:
            raise ValueError(f"Contrôle échoué : {nom}. Export annulé.")
        journal.info("Contrôle OK : %s", nom)
    encours = b["montant_restant"].sum()
    journal.info("Encours net : %.2f | Échu net : %.2f", encours, encours - b["montant_non_echu"].sum())


def enregistrer(b, calendrier):
    PROCESSED.mkdir(parents=True, exist_ok=True)
    for nom, df in [("balance_enrichie", b), ("calendrier", calendrier)]:
        df.to_csv(PROCESSED / (nom + ".csv"), sep=";", encoding="utf-8-sig", index=False)
        journal.info("Export : %s.csv (%s lignes)", nom, len(df))


def lancer():
    # Fermer le journal en fin de traitement pour pouvoir relancer la cellule.
    for sortie in [logging.FileHandler(RACINE / "pipeline.log", encoding="utf-8"),
                   logging.StreamHandler(sys.stdout)]:
        sortie.setFormatter(logging.Formatter("%(asctime)s | %(levelname)s | %(message)s"))
        journal.addHandler(sortie)
    try:
        journal.info("Début de la préparation")
        tables = charger()
        tables = nettoyer(tables)
        tables = homogeneiser(tables)
        balance = assembler(tables)
        controler(balance, tables["balance"], tables["calendrier"])
        enregistrer(balance, tables["calendrier"])
        journal.info("Fin du pipeline")
    except Exception as erreur:
        journal.error("Arrêt : %s", erreur)
        raise
    finally:
        for sortie in journal.handlers.copy():
            journal.removeHandler(sortie)
            sortie.close()


if __name__ == "__main__":
    lancer()
