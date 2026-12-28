-- =====================================================
-- PROJET : Priorisation des relances clients
-- ENTREPRISE : Ignévia Solutions
-- OBJET : Extraction de l'historique des litiges
-- =====================================================

USE ignevia_recouvrement;

-- Une ligne correspond à une action sur un litige

SELECT

    -- Identification du litige
    NumLitige,
    as400,
    npiece,

    -- Informations financières
    facture_mtsolde,

    -- Suivi du litige
    date_creation,
    date_action,
    Commentaires,
    StatutLitige

FROM historique_litiges;