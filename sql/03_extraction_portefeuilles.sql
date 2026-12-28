-- =====================================================
-- PROJET : Priorisation des relances clients
-- ENTREPRISE : Ignévia Solutions
-- OBJET : Extraction des portefeuilles clients
-- =====================================================

USE ignevia_recouvrement;

-- Extraction des comptes actifs et désactivés
-- Une ligne correspond à un programme de maintenance

SELECT

    -- Identification du compte et du programme
    `Cle programme`,
    `Compte #`,
    AS400,
    `Contrat #`,

    -- Qualification du client
    `Type de client`,
    `Actif / Inactif`,
    `Programme Actif/Inactif`,
    `Cause désactivation`,
    `Date désactivation`,

    -- Informations contractuelles
    `Valeur contrat`,
    `Mode facturation`,
    `Frequence facturation`,
    `délai de règlement`,

    -- Gestion des bons de commande
    `BDC Obligatoire`,
    BDC,
    `BDC Date EXP`

FROM portfolio_ad;

-- Extraction des comptes résiliés

SELECT

    -- Identification du compte et du programme
    `Cle programme`,
    `Compte #`,
    AS400,
    `Contrat #`,

    -- Qualification du client
    `Type de client`,
    `Actif / Inactif`,
    `Programme Actif/Inactif`,
    `Cause désactivation`,
    `Date désactivation`,

    -- Informations contractuelles
    `Valeur contrat`,
    `Mode facturation`,
    `Frequence facturation`,
    `délai de règlement`,

    -- Gestion des bons de commande
    `BDC Obligatoire`,
    BDC,
    `BDC Date EXP`

FROM portfolio_r;

-- Extraction des comptes manquants assimilés aux comptes résiliés

SELECT

    -- Identification du compte et du programme
    `Cle programme`,
    `Compte #`,
    AS400,
    `Contrat #`,

    -- Qualification du client
    `Type de client`,
    `Actif / Inactif`,
    `Programme Actif/Inactif`,
    `Cause désactivation`,
    `Date désactivation`,

    -- Informations contractuelles
    `Valeur contrat`,
    `Mode facturation`,
    `Frequence facturation`,
    `délai de règlement`,

    -- Gestion des bons de commande
    `BDC Obligatoire`,
    BDC,
    `BDC Date EXP`

FROM portfolio_complement;