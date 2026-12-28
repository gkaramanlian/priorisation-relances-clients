-- =====================================================
-- PROJET : Priorisation des relances clients
-- ENTREPRISE : Ignévia Solutions
-- OBJET : Extraction du calendrier mensuel
-- =====================================================

USE ignevia_recouvrement;

-- Extraction du nombre de jours ouvrés par mois

SELECT
    Annee,
    Mois,
    Nombre_jours_ouvres

FROM calendrier

ORDER BY Annee, Mois;