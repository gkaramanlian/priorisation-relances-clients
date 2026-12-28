-- =====================================================
-- PROJET : Priorisation des relances clients
-- ENTREPRISE : Ignévia Solutions
-- OBJET : Extraction des informations CreditSafe
-- =====================================================

USE ignevia_recouvrement;

-- Extraction des informations financières et juridiques

SELECT

    -- Identification du client
    `Account #`,
    SIREN,
    SIRET,
    DC_SIREN,
    DC_SIRET,

    -- Informations judiciaires
    JUGEMENT,
    DATE_JUGEMENT,
    RADIATION,
    DATE_RADIATION,

    -- Informations relatives aux privilèges
    SUIVI_PRIVILEGE,
    PRIVILEGE,
    NB_ALL_PRIV,
    NB_URSSAF,
    NB_TRESOR,

    -- Statut de l'entreprise
    DC_STATUT_LIBELLE

FROM creditsafe;