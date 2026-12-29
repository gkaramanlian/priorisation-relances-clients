# Script de gestion du serveur local fourni par DataSuits

# Importation des bibliothèques
import os
import signal
import socket
import subprocess
import sys
import time
import requests
from pathlib import Path


# Configuration des chemins
DOSSIER_API = Path(__file__).resolve().parent
FICHIER_PID = DOSSIER_API / ".serveur.pid"
JOURNAL = DOSSIER_API.parent / "api.log"

# Configuration du serveur local
PORT = 8000
ADRESSE = f"http://127.0.0.1:{PORT}"


# Vérification de la disponibilité du port
def _port_occupe():

    with socket.socket() as s:
        return s.connect_ex(("127.0.0.1", PORT)) == 0


# Fonction d'arrêt du serveur
def arreter(silencieux=False):

    # Vérification de l'existence du fichier de processus
    if not FICHIER_PID.exists():

        if not silencieux:
            print("Aucune API en cours d'exécution.")

        return

    # Arrêt du processus associé au serveur
    try:
        os.kill(int(FICHIER_PID.read_text()), signal.SIGTERM)

    except (OSError, ValueError):
        pass

    # Suppression du fichier temporaire
    FICHIER_PID.unlink(missing_ok=True)

    # Attente de la libération du port
    for _ in range(50):

        if not _port_occupe():
            break

        time.sleep(0.1)

    # Confirmation de l'arrêt du serveur
    if not silencieux:
        print("API arrêtée.")


# Fonction de démarrage du serveur
def demarrer(module="main"):

    # Arrêt d'une éventuelle instance précédente
    arreter(silencieux=True)

    # Vérification de la disponibilité du port
    if _port_occupe():
        raise RuntimeError(
            f"Le port {PORT} est déjà utilisé par un autre programme."
        )

    # Création du fichier de journalisation
    with open(JOURNAL, "w", encoding="utf-8") as journal:

        # Lancement du serveur Uvicorn en arrière-plan
        programme = subprocess.Popen(
            [
                sys.executable,
                "-m",
                "uvicorn",
                f"{module}:app",
                "--port",
                str(PORT)
            ],
            cwd=DOSSIER_API,
            stdout=journal,
            stderr=subprocess.STDOUT
        )

    # Enregistrement de l'identifiant du processus
    FICHIER_PID.write_text(str(programme.pid))

    # Vérification du démarrage de l'API
    for _ in range(100):

        # Vérification de l'état du processus
        if programme.poll() is not None:
            break

        try:
            # Test de disponibilité de l'API
            requests.get(ADRESSE + "/openapi.json", timeout=0.5)

            # Affichage des adresses de consultation
            print(f"API démarrée : {ADRESSE}")
            print(f"Documentation : {ADRESSE}/docs")

            return

        except requests.ConnectionError:

            # Attente avant une nouvelle tentative
            time.sleep(0.2)

    # Arrêt du processus en cas d'échec
    arreter(silencieux=True)

    # Récupération des dernières lignes du journal
    fin = JOURNAL.read_text(
        encoding="utf-8",
        errors="replace"
    ).strip().splitlines()[-12:]

    # Affichage du message d'erreur
    raise RuntimeError(
        "Échec du démarrage de l'API. "
        "Dernières lignes du journal api.log :\n"
        + "\n".join(fin)
    )