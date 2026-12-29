# Dictionnaire de données · Ignévia Solutions

Base MySQL `ignevia_pilotage` · Balance au 30 novembre 2026 · Litiges actualisés au 1er décembre inclus

Le modèle décrit la situation utilisée pour préparer les relances de décembre. Les volumes correspondent à cette clôture et peuvent varier d’un mois à l’autre. Les montants sont exprimés en euros.

## Modèle conceptuel des données (MCD)

```mermaid
flowchart TD
 E[Entreprise] ---|1,N| A{Regroupe}
 A ---|1,1| C[Compte client]
 C ---|0,N| B{Détient}
 B ---|1,1| T[Contrat]
 T ---|0,N| D{Génère}
 D ---|1,1| P[Pièce comptable]
 P ---|0,1| F{Fait l’objet de}
 F ---|1,1| L[Litige]
 M[Mois du calendrier]
```

Le calendrier sert au calcul de la capacité mensuelle. Il reste indépendant des pièces comptables.

## Modèle physique des données (MPD)

PK désigne la clé primaire, FK une clé étrangère et UK une contrainte d’unicité. Les tailles et précisions des types sont détaillées dans les tableaux.

```mermaid
erDiagram
    entreprises ||--|{ clients : regroupe
    clients ||--o{ contrats : detient
    contrats ||--o{ creances : genere
    creances ||--o| litiges : concerne
    entreprises {
        CHAR siren PK
        VARCHAR raison_sociale 
        BOOLEAN client_public 
        SMALLINT score_solvabilite 
    }
    clients {
        INT cms PK
        INT asw UK
        CHAR siren FK
        CHAR siret 
        VARCHAR charge_recouvrement 
        CHAR statut_compte 
        VARCHAR type_client 
        CHAR stop 
        CHAR jugement 
        DATE date_jugement 
        CHAR radiation 
        DATE date_radiation 
        VARCHAR statut_juridique 
        INT nb_factures_reglees_36m 
        DECIMAL retard_moyen_36m_j 
        DECIMAL taux_paiement_retard_36m_pct 
    }
    contrats {
        VARCHAR contrat PK
        INT cms FK
        VARCHAR cle_programme UK
        DATE date_signature 
        SMALLINT frequence_annuelle 
        CHAR statut_programme 
        VARCHAR cause_desactivation 
        DATE date_desactivation 
        DECIMAL valeur_contrat 
        VARCHAR mode_facturation 
        VARCHAR source_portfolio 
        SMALLINT delai_reglement 
    }
    creances {
        VARCHAR piece PK
        VARCHAR contrat FK
        DATE periode 
        DATE date_document 
        DATE date_echeance 
        CHAR type_transaction 
        DECIMAL montant_total 
        DECIMAL montant_restant 
        DECIMAL montant_non_echu 
        DECIMAL montant_1_30 
        DECIMAL montant_31_60 
        DECIMAL montant_61_90 
        DECIMAL montant_91_180 
        DECIMAL montant_181_360 
        DECIMAL montant_361_plus 
    }
    litiges {
        VARCHAR numero_litige PK
        VARCHAR piece UK, FK
        DATE date_creation_litige 
        DATE date_action_litige 
        VARCHAR motif_litige 
        VARCHAR statut_litige 
        BOOLEAN litige_ouvert 
    }
    calendrier {
        SMALLINT annee PK
        SMALLINT mois PK
        SMALLINT nombre_jours_ouvres 
    }
```

## entreprises · 9 800 entreprises

| Colonne | Type MySQL | Règles | Signification | Source |
|---|---|---|---|---|
| `siren` | CHAR(9) | PK | Identifiant de l’entité juridique | Balance âgée |
| `raison_sociale` | VARCHAR(150) | NOT NULL | Nom de l’entreprise | Balance âgée |
| `client_public` | BOOLEAN | NOT NULL | Appartenance au référentiel public par SIREN | Public · rapprochement SIREN |
| `score_solvabilite` | SMALLINT | NULL admis, 0 à 100 | Score simulé sur 100, une valeur élevée indique une meilleure solvabilité | Score simulé |

## clients · 12 000 comptes

| Colonne | Type MySQL | Règles | Signification | Source |
|---|---|---|---|---|
| `cms` | INT | PK | Identifiant du compte client | Balance âgée |
| `asw` | INT | UNIQUE, NOT NULL | Identifiant interne de recouvrement | Balance âgée |
| `siren` | CHAR(9) | FK → entreprises.siren, NOT NULL | Entreprise de rattachement | Balance âgée |
| `siret` | CHAR(14) | NOT NULL | Identifiant de l’établissement | Balance âgée |
| `charge_recouvrement` | VARCHAR(100) | NOT NULL | Agent affecté au compte | Balance âgée |
| `statut_compte` | CHAR(1) | NOT NULL | État du compte (A actif, D désactivé) | Portefeuilles |
| `type_client` | VARCHAR(50) | NOT NULL | Catégorie de clientèle | Portefeuilles |
| `stop` | CHAR(1) | NOT NULL | Indicateur de blocage des commandes | Balance âgée |
| `jugement` | CHAR(3) | NULL admis | Jugement signalé par le référentiel | Creditsafe |
| `date_jugement` | DATE | NULL admis | Date du jugement signalé | Creditsafe |
| `radiation` | CHAR(3) | NULL admis | Radiation signalée | Creditsafe |
| `date_radiation` | DATE | NULL admis | Date de radiation | Creditsafe |
| `statut_juridique` | VARCHAR(30) | NULL admis | Libellé du statut juridique | Creditsafe |
| `nb_factures_reglees_36m` | INT | NOT NULL, ≥ 0 | Factures réglées sur 36 mois | FD32 |
| `retard_moyen_36m_j` | DECIMAL(8,2) | NULL admis | Retard moyen en jours sur 36 mois, négatif en cas d’avance | FD32 |
| `taux_paiement_retard_36m_pct` | DECIMAL(5,2) | NULL admis, 0 à 100 | Part des paiements en retard sur 36 mois, en % | FD32 |

## contrats · 12 000 contrats

| Colonne | Type MySQL | Règles | Signification | Source |
|---|---|---|---|---|
| `contrat` | VARCHAR(30) | PK | Référence du contrat | Portefeuilles |
| `cms` | INT | FK → clients.cms, NOT NULL | Compte titulaire | Balance âgée |
| `cle_programme` | VARCHAR(30) | UNIQUE, NOT NULL | Identifiant du programme | Portefeuilles |
| `date_signature` | DATE | NOT NULL | Date de signature | Balance âgée |
| `frequence_annuelle` | SMALLINT | NOT NULL, > 0 | Nombre de facturations par an | Balance âgée |
| `statut_programme` | CHAR(1) | NOT NULL | État du programme | Portefeuilles |
| `cause_desactivation` | VARCHAR(100) | NULL admis | Motif de désactivation | Portefeuilles |
| `date_desactivation` | DATE | NULL admis | Date de désactivation | Portefeuilles |
| `valeur_contrat` | DECIMAL(15,2) | NOT NULL | Valeur du contrat | Portefeuilles |
| `mode_facturation` | VARCHAR(30) | NOT NULL | Périodicité de facturation | Portefeuilles |
| `source_portfolio` | VARCHAR(30) | NOT NULL | Portefeuille d’origine (AD, R ou complémentaire) | Portefeuilles |
| `delai_reglement` | SMALLINT | NOT NULL, ≥ 0 | Délai de règlement en jours | Balance âgée |

## creances · 12 784 pièces

| Colonne | Type MySQL | Règles | Signification | Source |
|---|---|---|---|---|
| `piece` | VARCHAR(30) | PK | Numéro de pièce | Balance âgée |
| `contrat` | VARCHAR(30) | FK → contrats.contrat, NOT NULL | Contrat de rattachement | Balance âgée |
| `periode` | DATE | NOT NULL | Date de clôture de la balance | Balance âgée |
| `date_document` | DATE | NOT NULL | Date du document | Balance âgée |
| `date_echeance` | DATE | NOT NULL, ≥ date_document | Date limite de paiement | Balance âgée |
| `type_transaction` | CHAR(2) | NOT NULL, FA ou AV | FA pour facture, AV pour avoir | Balance âgée |
| `montant_total` | DECIMAL(15,2) | NOT NULL | Montant initial signé | Balance âgée |
| `montant_restant` | DECIMAL(15,2) | NOT NULL | Solde restant signé | Balance âgée |
| `montant_non_echu` | DECIMAL(15,2) | NOT NULL | Part non échue | Balance âgée |
| `montant_1_30` | DECIMAL(15,2) | NOT NULL | Échu de 1 à 30 jours | Balance âgée |
| `montant_31_60` | DECIMAL(15,2) | NOT NULL | Échu de 31 à 60 jours | Balance âgée |
| `montant_61_90` | DECIMAL(15,2) | NOT NULL | Échu de 61 à 90 jours | Balance âgée |
| `montant_91_180` | DECIMAL(15,2) | NOT NULL | Échu de 91 à 180 jours | Balance âgée |
| `montant_181_360` | DECIMAL(15,2) | NOT NULL | Échu de 181 à 360 jours | Balance âgée |
| `montant_361_plus` | DECIMAL(15,2) | NOT NULL | Échu à partir de 361 jours | Balance âgée |

## litiges · 1 754 litiges

| Colonne | Type MySQL | Règles | Signification | Source |
|---|---|---|---|---|
| `numero_litige` | VARCHAR(30) | PK | Numéro du dossier | Historique des litiges |
| `piece` | VARCHAR(30) | UNIQUE, FK → creances.piece, NOT NULL | Pièce concernée | Historique des litiges |
| `date_creation_litige` | DATE | NOT NULL | Date d’ouverture | Historique des litiges |
| `date_action_litige` | DATE | NOT NULL, ≥ date_creation_litige | Date de la dernière action retenue | Historique des litiges |
| `motif_litige` | VARCHAR(100) | NOT NULL | Motif du litige | Historique des litiges |
| `statut_litige` | VARCHAR(30) | NOT NULL, Nouveau, En cours ou Clôturé | Dernier statut connu | Historique des litiges |
| `litige_ouvert` | BOOLEAN | NOT NULL | Vrai pour Nouveau ou En cours, faux pour Clôturé | Calcul sur statut_litige |

## calendrier · 36 mois

| Colonne | Type MySQL | Règles | Signification | Source |
|---|---|---|---|---|
| `annee` | SMALLINT | PK composite | Année civile | Calendrier calculé avec l’API des jours fériés |
| `mois` | SMALLINT | PK composite, 1 à 12 | Numéro du mois | Calendrier calculé avec l’API des jours fériés |
| `nombre_jours_ouvres` | SMALLINT | NOT NULL, 1 à 23 | Jours du lundi au vendredi hors jours fériés de métropole | Calendrier calculé avec l’API des jours fériés |

## Décisions de modélisation

- Les cinq tables métier reprennent les 50 champs de la balance enrichie. Les quatre clés étrangères assurent les liens entre les tables. Le calendrier apporte trois champs supplémentaires.
- Le SIREN identifie l’entreprise et le CMS identifie le compte. Les SIREN et SIRET restent au format texte pour conserver leurs zéros initiaux.
- Seuls les contrats présents dans la balance sont chargés. Un compte peut avoir plusieurs contrats dans le portefeuille complet.
- La base conserve une clôture à la fois. La pièce identifie une facture ou un avoir dans cette clôture. L’actualisation remplace la situation précédente.
- Une pièce peut avoir zéro ou un litige dans cette extraction. Les actions antérieures restent dans les sources. Pour une pièce sans litige, aucune ligne ne figure dans la table litiges.
- Les champs de bon de commande vides ou constants, les identifiants redondants et les indicateurs de privilèges constants ont été écartés avant la consolidation.
- Un score absent reste inconnu. Les comptes sans règlement ont des indicateurs de retard vides. Un jugement signalé ne suffit pas à lui seul à établir une procédure collective.
- Les tranches comptables reprennent les bornes du fichier source. Pour un seuil à 365 jours, calculer le retard à partir de la date d’échéance et de la clôture.

## Données personnelles

Le jeu de simulation utilisé pour ce projet pédagogique contient des entités et des agents fictifs, sans correspondance avec des personnes physiques réelles.
