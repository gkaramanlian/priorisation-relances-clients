-- =====================================================
-- PROJET : Priorisation des relances clients
-- ENTREPRISE : Ignévia Solutions
-- OBJET : Extraction des scores de solvabilité
-- =====================================================

USE ignevia_recouvrement;

-- Extraction des scores de solvabilité par entité juridique

SELECT
    SIREN,
    Score_simule_sur_100

FROM credit_score;