-- =====================================================
-- PROJET IGNEVIA SOLUTIONS
-- Création de la base de données de pilotage
-- =====================================================

-- 1. Création de la base de données

CREATE DATABASE IF NOT EXISTS ignevia_pilotage
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

-- Sélection de la base de données

USE ignevia_pilotage;

-- =====================================================
-- 2. Création de la table entreprises
-- =====================================================

CREATE TABLE IF NOT EXISTS entreprises (
    siren CHAR(9) PRIMARY KEY,
    raison_sociale VARCHAR(150) NOT NULL,
    client_public BOOLEAN NOT NULL,
    score_solvabilite SMALLINT,

    CHECK (score_solvabilite BETWEEN 0 AND 100)
);

-- =====================================================
-- 3. Création de la table clients
-- =====================================================

CREATE TABLE IF NOT EXISTS clients (
    cms INT PRIMARY KEY,
    asw INT NOT NULL UNIQUE,
    siren CHAR(9) NOT NULL,
    siret CHAR(14) NOT NULL,
    charge_recouvrement VARCHAR(100) NOT NULL,
    statut_compte CHAR(1) NOT NULL,
    type_client VARCHAR(50) NOT NULL,
    stop CHAR(1) NOT NULL,
    jugement CHAR(3),
    date_jugement DATE,
    radiation CHAR(3),
    date_radiation DATE,
    statut_juridique VARCHAR(30),
    nb_factures_reglees_36m INT NOT NULL,
    retard_moyen_36m_j DECIMAL(8,2),
    taux_paiement_retard_36m_pct DECIMAL(5,2),

    FOREIGN KEY (siren) REFERENCES entreprises(siren),

    CHECK (nb_factures_reglees_36m >= 0),
    CHECK (taux_paiement_retard_36m_pct BETWEEN 0 AND 100)
);

-- =====================================================
-- 4. Création de la table contrats
-- =====================================================

CREATE TABLE IF NOT EXISTS contrats (
    contrat VARCHAR(30) PRIMARY KEY,
    cms INT NOT NULL,
    cle_programme VARCHAR(30) NOT NULL UNIQUE,
    date_signature DATE NOT NULL,
    frequence_annuelle SMALLINT NOT NULL,
    statut_programme CHAR(1) NOT NULL,
    cause_desactivation VARCHAR(100),
    date_desactivation DATE,
    valeur_contrat DECIMAL(15,2) NOT NULL,
    mode_facturation VARCHAR(30) NOT NULL,
    source_portfolio VARCHAR(30) NOT NULL,
    delai_reglement SMALLINT NOT NULL,

    FOREIGN KEY (cms) REFERENCES clients(cms),

    CHECK (frequence_annuelle > 0),
    CHECK (delai_reglement >= 0)
);

-- =====================================================
-- 5. Création de la table creances
-- =====================================================

CREATE TABLE IF NOT EXISTS creances (
    piece VARCHAR(30) PRIMARY KEY,
    contrat VARCHAR(30) NOT NULL,
    periode DATE NOT NULL,
    date_document DATE NOT NULL,
    date_echeance DATE NOT NULL,
    type_transaction CHAR(2) NOT NULL,
    montant_total DECIMAL(15,2) NOT NULL,
    montant_restant DECIMAL(15,2) NOT NULL,
    montant_non_echu DECIMAL(15,2) NOT NULL,
    montant_1_30 DECIMAL(15,2) NOT NULL,
    montant_31_60 DECIMAL(15,2) NOT NULL,
    montant_61_90 DECIMAL(15,2) NOT NULL,
    montant_91_180 DECIMAL(15,2) NOT NULL,
    montant_181_360 DECIMAL(15,2) NOT NULL,
    montant_361_plus DECIMAL(15,2) NOT NULL,

    FOREIGN KEY (contrat) REFERENCES contrats(contrat),

    CHECK (date_echeance >= date_document),
    CHECK (type_transaction IN ('FA', 'AV'))
);

-- =====================================================
-- 6. Création de la table litiges
-- =====================================================

CREATE TABLE IF NOT EXISTS litiges (
    numero_litige VARCHAR(30) PRIMARY KEY,
    piece VARCHAR(30) NOT NULL UNIQUE,
    date_creation_litige DATE NOT NULL,
    date_action_litige DATE NOT NULL,
    motif_litige VARCHAR(100) NOT NULL,
    statut_litige VARCHAR(30) NOT NULL,
    litige_ouvert BOOLEAN NOT NULL,

    FOREIGN KEY (piece) REFERENCES creances(piece),

    CHECK (date_action_litige >= date_creation_litige),
    CHECK (statut_litige IN ('Nouveau', 'En cours', 'Clôturé'))
);

-- =====================================================
-- 7. Création de la table calendrier
-- =====================================================

CREATE TABLE IF NOT EXISTS calendrier (
    annee SMALLINT NOT NULL,
    mois SMALLINT NOT NULL,
    nombre_jours_ouvres SMALLINT NOT NULL,

    PRIMARY KEY (annee, mois),

    CHECK (mois BETWEEN 1 AND 12),
    CHECK (nombre_jours_ouvres BETWEEN 1 AND 23)
);