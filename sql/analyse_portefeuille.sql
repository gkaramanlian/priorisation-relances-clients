-- Extraction des données du portefeuille clients

SELECT

    -- Informations comptables
    cr.periode,
    cr.piece,
    cr.date_document,
    cr.date_echeance,
    cr.type_transaction,
    cr.montant_total,
    cr.montant_restant,
    cr.montant_non_echu,
    cr.montant_1_30,
    cr.montant_31_60,
    cr.montant_61_90,
    cr.montant_91_180,
    cr.montant_181_360,
    cr.montant_361_plus,

    -- Informations contractuelles
    ct.contrat,
    ct.cle_programme,
    ct.date_signature,
    ct.frequence_annuelle,
    ct.statut_programme,
    ct.cause_desactivation,
    ct.date_desactivation,
    ct.valeur_contrat,
    ct.mode_facturation,
    ct.source_portfolio,
    ct.delai_reglement,

    -- Informations clients
    c.cms,
    c.asw,
    c.siret,
    c.charge_recouvrement,
    c.statut_compte,
    c.type_client,
    c.stop,

    -- Informations juridiques
    c.jugement,
    c.date_jugement,
    c.radiation,
    c.date_radiation,
    c.statut_juridique,

    -- Historique des paiements
    c.nb_factures_reglees_36m,
    c.retard_moyen_36m_j,
    c.taux_paiement_retard_36m_pct,

    -- Informations entreprises
    e.siren,
    e.raison_sociale,
    e.client_public,
    e.score_solvabilite,

    -- Informations relatives aux litiges
    l.numero_litige,
    l.date_creation_litige,
    l.date_action_litige,
    l.motif_litige,
    l.statut_litige,
    COALESCE(l.litige_ouvert, 0) AS litige_ouvert

FROM creances cr

INNER JOIN contrats ct
    ON cr.contrat = ct.contrat

INNER JOIN clients c
    ON ct.cms = c.cms

INNER JOIN entreprises e
    ON c.siren = e.siren

LEFT JOIN litiges l
    ON cr.piece = l.piece;