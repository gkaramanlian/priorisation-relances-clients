-- =====================================================
-- PROJET : Priorisation des relances clients
-- ENTREPRISE : Ignévia Solutions
-- OBJET : Extraction des données comptables
-- =====================================================

USE ignevia_recouvrement;

-- Extraction des informations nécessaires à l'analyse
-- Une ligne correspond à une pièce comptable ouverte

SELECT

    -- Identification du client
    `Période`,
    ASW,
    CMS,
    `Raison Sociale`,
    Siren,
    Siret,

    -- Informations comptables
    `Pièce`,
    `Date Document`,
    `Date délai`,
    `Montant Total`,
    `Montant Restant`,
    `Type transaction`,

    -- Répartition des créances par ancienneté
    `Montant Non échu`,
    `Montant 1/30`,
    `Montant 31/60`,
    `Montant 61/90`,
    `Montant 91/180`,
    `Montant 181/360`,
    `Montant 361+`,

    -- Informations relatives au recouvrement
    `Stop`,
    `Délai Règlt`,
    Charge_recouvrement,

    -- Informations contractuelles
    Contrat,
    Date_signature,
    Frequence_annuelle

FROM aging;