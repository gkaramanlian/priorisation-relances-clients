-- =====================================================
-- PROJET : Priorisation des relances clients
-- ENTREPRISE : Ignévia Solutions
-- OBJET : Extraction de l'historique des paiements
-- =====================================================

USE ignevia_recouvrement;

-- Extraction des indicateurs de comportement de paiement
-- sur les 36 derniers mois

SELECT
    CMS,
    Nb_factures_reglees_36m,
    Retard_moyen_36m_j,
    Taux_paiement_retard_36m_pct

FROM historique_paiements;