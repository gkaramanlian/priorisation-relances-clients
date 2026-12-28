-- =====================================================
-- PROJET : Priorisation des relances clients
-- ENTREPRISE : Ignévia Solutions
-- OBJET : Extraction du référentiel des clients publics
-- =====================================================

USE ignevia_recouvrement;

-- Extraction des identifiants des organismes publics

SELECT
    TypeIdentifiant,
    Identifiant,
    RaisonSociale

FROM clients_publics;