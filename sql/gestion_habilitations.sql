-- =====================================================
-- PROJET IGNEVIA SOLUTIONS
-- Gestion des habilitations
-- =====================================================

-- 1. Création du compte analyste local

CREATE USER 'analyste_ignevia'@'localhost'
IDENTIFIED BY RANDOM PASSWORD;

-- 2. Attribution des droits de lecture

GRANT SELECT
ON ignevia_pilotage.*
TO 'analyste_ignevia'@'localhost';

-- 3. Vérification des droits accordés

SHOW GRANTS FOR 'analyste_ignevia'@'localhost';