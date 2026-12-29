# Fiche RGPD · Ignévia Solutions

**Pilotage mensuel des relances clients · Démonstration pédagogique**

La démonstration porte sur des données simulées. Les mesures testées et les dispositions à prévoir pour une utilisation avec des données réelles sont distinguées ci-dessous.

## Périmètre et choix de traitement

| Question | Réponse |
|---|---|
| Traitement | Préparation de la balance mensuelle, rapprochement des données commerciales et financières et chargement de six tables dans MySQL, base `ignevia_pilotage`. |
| Finalité | Aider le responsable du recouvrement à choisir les comptes à relancer selon les créances et les ressources disponibles. |
| Base légale | Le jeu de simulation ne représente aucune personne physique réelle. Avant une exploitation réelle, le responsable du traitement devra déterminer et documenter la base légale de chaque finalité, notamment pour le suivi des collaborateurs. |
| Personnes concernées | Le scénario comprend quatre agents fictifs et 12 000 comptes clients rattachés à 9 800 entités. En production, examiner notamment les informations concernant les salariés, entrepreneurs individuels et contacts clients. |
| Sources | Balance âgée, trois portefeuilles, litiges, Creditsafe, référentiel public, scores simulés, historique FD32 et calendrier calculé à partir des jours fériés. Le [dictionnaire](dictionnaire_donnees.md) détaille les champs stockés et leurs sources. |
| Minimisation | Le pilotage utilise les identifiants de rapprochement, les affectations, les contrats, les montants, les échéances, les litiges et les informations de risque et de paiement. Les coordonnées des contacts et les adresses détaillées sont écartées de la base finale. Les sources brutes restent à traiter séparément. |
| Pseudonymisation | Dans le notebook 04, une copie de la colonne `charge_recouvrement` est transformée par SHA-256 avec un secret local. Les 12 000 lignes donnent quatre pseudonymes. La répartition est conservée. La colonne MySQL reste inchangée. |
| Limites | Les effectifs de 2 981 et 2 993 comptes permettent de distinguer deux agents si leur portefeuille est connu. Les résultats publiés doivent éviter les recoupements identifiants. |
| Habilitations testées | Le compte local `analyste_ignevia` dispose de SELECT sur la base de pilotage. La lecture a renvoyé 12 784 pièces et MySQL a refusé la suppression sur `creances` (1142). Ce droit permet encore de lire les affectations d’origine. Le chargement utilise un compte administrateur. |
| Protection à prévoir | En production, séparer les accès au chargement et à l’analyse. Limiter les données visibles selon le rôle, notamment par une vue excluant les noms des collaborateurs si les analyses ne les nécessitent pas. |
| Sécurité | Les secrets sont conservés dans le fichier local `.env`. Avant publication, vérifier les fichiers suivis par Git et les sorties des notebooks. Les données sources, exports, secrets et journaux doivent rester hors du dépôt. |
| Droits des personnes | Pour un usage réel, indiquer un point de contact et organiser le traitement des demandes d’accès, de rectification, d’effacement ou d’opposition selon les droits applicables. |

## Conservation et fin de traitement

| Support | Pratique observée ou règle proposée |
|---|---|
| Base de pilotage | Le chargement remplace la clôture précédente dans une transaction. Une créance encore ouverte peut réapparaître chaque mois. |
| Historique FD32 | Les 36 mois décrivent la période de calcul des indicateurs. Cette fenêtre ne fixe aucune échéance de suppression. |
| Fichiers et copies du projet pédagogique | Proposition pour la simulation : après validation finale du projet, faire l’inventaire des copies locales et supprimer les exports et copies de travail devenus inutiles. Aucune purge automatique démontrée. |
| Données réelles | Avant mise en service, définir par support les durées, le point de départ, le responsable et la procédure de suppression, y compris pour la base intermédiaire, les journaux et sauvegardes. Isoler les archives nécessaires aux obligations légales ou aux litiges et en restreindre l’accès. |

Référence : [CNIL, Tables Informatique et Libertés, édition 2026](https://www.cnil.fr/sites/default/files/2026-03/tables_il.pdf#page=94).
