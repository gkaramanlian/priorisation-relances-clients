# Ignévia Solutions — Guide de priorisation des relances

Le responsable du recouvrement choisit les comptes à traiter en fonction du temps disponible et des créances qu’il souhaite couvrir en priorité. Chaque chargé retrouve ensuite ses comptes dans Power BI et consulte le détail des factures dans Excel.

Le portefeuille de démonstration repose sur la balance arrêtée au **30 novembre 2026**, avec les litiges actualisés jusqu’au **1er décembre 2026 inclus**. Changer le mois de simulation ajuste le calendrier de travail. Les factures et leur ancienneté restent celles de la clôture.

## 1. Choisir la stratégie du mois

### Estimer la capacité de l’équipe

Sur la page **Simulateur décisionnel**, sélectionner un seul mois, puis renseigner les quatre paramètres de ressources.

| Paramètre | Comment le renseigner | Exemple |
|---|---|---:|
| Nombre de chargés | Compter les collaborateurs mobilisables sur le mois | 4 |
| Comptes par jour et par chargé | Estimer le nombre de comptes traités pendant une journée entièrement consacrée aux relances | 11 |
| Jours d’absence cumulés | Additionner les jours d’absence de toute l’équipe | 11 |
| Temps consacré aux relances | Estimer la part du temps de présence réservée aux relances | 80 % |

En décembre 2026, les 22 jours ouvrés représentent 88 journées pour quatre personnes. Après déduction des 11 jours d’absence, il reste 77 journées de présence. À 80 % de disponibilité, l’équipe dispose de 61,6 journées de relance. À 11 comptes par jour, elle peut traiter **677 comptes** après arrondi à l’entier inférieur.

Si la productivité observée intègre déjà les réunions et les tâches administratives, utiliser 100 % de disponibilité ou recalculer la productivité sur une journée complète de relance. Appliquer deux fois la même réduction sous-estimerait la capacité.

Un compte mobilise une unité de capacité, quel que soit son nombre de factures. La capacité ne peut pas être négative. La sélection est limitée au nombre de comptes relançables.

### Comparer deux stratégies

1. Régler les poids du montant, de l’ancienneté et du risque à **20 %, 50 % et 30 %**. Les trois écarts avec la référence doivent être nuls.
2. Conserver les mêmes ressources. Modifier les poids selon l’objectif du mois. Leur somme doit atteindre 100 % pour afficher les résultats simulés.
3. Lire les taux et les écarts en points, puis consulter les montants en euros. Identifier les créances qui seraient moins couvertes avant de retenir une stratégie.
4. Ouvrir **Plan de relance** pour consulter les comptes sélectionnés avec ces réglages.

![Simulation privilégiant le montant des créances](../dashboard/02_simulateur_alternatif.png)

### Lire les trois taux de couverture

Chaque taux rapporte le montant des créances sélectionnées au montant total relançable de la même catégorie. Les résultats ci-dessous correspondent à une capacité de 677 comptes.

| Catégorie | Montant relançable | Référence 20/50/30 | Simulation 60/20/20 | Écart |
|---|---:|---:|---:|---:|
| Ensemble de l’échu relançable | 4 287 444,62 € | 31,63 % | 59,53 % | +27,89 pts |
| Factures ayant plus de 90 jours de retard | 1 192 495,17 € | 84,02 % | 73,98 % | −10,05 pts |
| Échu des comptes ayant un score de risque d’au moins 75 | 1 893 997,95 € | 42,80 % | 73,12 % | +30,33 pts |

Les écarts sont calculés avant arrondi. Une facture ancienne peut aussi être à risque. Les trois lignes ne doivent donc pas être additionnées.

Dans cet exemple, donner davantage de poids au montant augmente la couverture de l’échu global et de l’échu à risque. En contrepartie, l’équipe couvre environ 120 000 € de moins sur les factures de plus de 90 jours. Si la priorité du mois est de résorber les retards anciens, la stratégie de référence couvre davantage de ces créances.

**Un montant couvert correspond à une créance inscrite au plan de relance.** Le rapport ne mesure ni les contacts effectivement réalisés ni les encaissements futurs.

## 2. Utiliser le plan de relance

![Répartition entre les chargés et liste des comptes à traiter](../dashboard/03_plan_relance.png)

### Pour le responsable

- Effacer les filtres locaux avant de vérifier les totaux de l’équipe.
- Comparer le nombre de comptes et le montant à relancer par chargé. Un volume de comptes similaire peut représenter des enjeux financiers différents.
- Examiner les déséquilibres avec l’équipe. Le simulateur conserve les affectations du portefeuille. Une réduction de l’effectif simulé change la capacité globale sans transférer automatiquement les dossiers.

### Pour le chargé de recouvrement

1. Sélectionner son nom dans le filtre du chargé. Utiliser le numéro ASW ou la raison sociale pour retrouver un compte précis.
2. Trier le tableau par rang croissant. Le rang reste celui de l’équipe entière. Une liste individuelle peut donc commencer au rang 2 et comporter des interruptions.
3. Relever le compte ASW, le montant à relancer, le nombre de factures et le retard maximal.
4. Dans Excel, consulter les pièces éligibles de ce compte avant de préparer la relance. Vérifier les règlements et litiges intervenus depuis la clôture.
5. Effacer les filtres avant de revenir à la vue d’ensemble.

## 3. Retrouver les factures dans Excel

Le classeur `data/processed/balance_priorisee.xlsx` comporte deux feuilles. Les filtres sont disponibles dans la première ligne de chacune.

| Feuille | Une ligne représente | Utilisation |
|---|---|---|
| `Priorisation` | Un compte ASW ayant au moins une facture relançable | Consulter les 2 804 comptes classés selon la stratégie de référence |
| `Balance` | Une pièce comptable ouverte | Retrouver les 12 784 pièces, y compris les avoirs et les factures exclues |

**Pour préparer une relance**, filtrer la feuille `Balance` sur le numéro `asw`, puis sur `motif_eligibilite` égal à `Relançable`. Vérifier les numéros de pièce et additionner uniquement la colonne `montant_relancable`. Le résultat doit correspondre au montant du compte dans la feuille `Priorisation` pour la même clôture.

Le classeur conserve les rangs de référence calculés en Python. Si les pondérations ont changé dans Power BI, suivre l’ordre du **Plan de relance** et utiliser le numéro ASW pour retrouver les factures dans Excel. Un même SIREN peut regrouper plusieurs comptes ASW.

## 4. Comprendre les exclusions

Le solde d’un compte additionne les montants restant ouverts de toutes ses factures et de tous ses avoirs, échus ou non. Chaque pièce reçoit un motif unique. La première règle applicable dans le tableau détermine ce motif.

| Ordre | Motif | Règle | Pièces |
|---:|---|---|---:|
| 1 | Avoir | La pièce est un avoir | 820 |
| 2 | Compte créditeur ou soldé | Le solde global du compte est négatif ou nul | 47 |
| 3 | Client douteux | Un jugement ou une radiation est signalé | 251 |
| 4 | Litige ouvert | La facture fait l’objet d’un litige ouvert | 1 276 |
| 5 | Non échue | Le montant échu de la pièce est nul ou négatif | 7 515 |
| 6 | Relançable | La facture présente un échu positif après les exclusions | 2 875 |

Sur un compte débiteur, les avoirs ne sont pas automatiquement imputés aux factures individuelles. Le montant des factures relançables peut donc dépasser le solde net du compte. Vérifier les avoirs disponibles avant tout contact.

Le statut public ou la résiliation du contrat ne suffisent pas à exclure un compte. Le classement systématique des jugements et radiations en créances douteuses est une simplification du projet, car la nature des jugements est inconnue.

## 5. Expliquer le rang d’un compte

### Risque client

Le modèle donne un score de risque nul aux clients publics. Il attribue ensuite 100 aux clients douteux privés. Pour les autres clients privés, il utilise la solvabilité de l’entreprise.

| Score de solvabilité | Score de risque initial |
|---|---:|
| 75 à 100 | 25 |
| 50 à moins de 75 | 50 |
| 30 à moins de 50 | 75 |
| Moins de 30 | 100 |
| Note absente | 50 |

À partir de trois factures réglées sur les 36 derniers mois, un retard moyen d’au moins 32 jours **ou** une proportion de paiements en retard d’au moins 50 % ajoute 10 points aux clients privés. Le score reste plafonné à 100. Un historique insuffisant ne donne lieu à aucune majoration.

### Montant et ancienneté

Les deux barèmes se lisent indépendamment. Le montant correspond à la somme des factures relançables du compte. Le retard maximal correspond à la plus ancienne de ces factures.

| Points | Montant relançable | Retard maximal |
|---:|---|---|
| 20 | Moins de 500 € | Jusqu’à 30 jours |
| 40 | De 500 € à moins de 1 000 € | 31 à 60 jours |
| 60 | De 1 000 € à moins de 2 000 € | 61 à 90 jours |
| 80 | De 2 000 € à moins de 5 000 € | 91 à 180 jours |
| 100 | 5 000 € ou plus | Plus de 180 jours |

Le montant ancien additionne uniquement les factures ayant **plus de 90 jours** de retard. Un compte comportant une facture de 100 jours et une autre de 15 jours reçoit 80 points d’ancienneté. Seule la première facture entre dans le montant ancien.

### Score et départage

Le score de priorité est la somme des trois scores multipliés par leurs poids respectifs. Par exemple, le compte ASW 6000004 présente 6 385,53 € à relancer, 183 jours de retard maximal et un risque de 25. Avec les poids de référence, il obtient **100 × 20 % + 100 × 50 % + 25 × 30 % = 77,50**, soit P2. Avec les poids 60/20/20, il atteint **85**, soit P1.

| Niveau | Score de priorité |
|---|---|
| P1 | 80 ou plus |
| P2 | 65 à moins de 80 |
| P3 | 50 à moins de 65 |
| P4 | 35 à moins de 50 |
| P5 | Moins de 35 |

Le classement suit le score décroissant. En cas d’égalité, le montant le plus élevé passe en premier, puis le retard maximal le plus long, puis le numéro ASW le plus petit. La capacité peut couper un niveau de priorité. Avec 686 places et les poids de référence, l’équipe traite 224 comptes P1, 453 comptes P2 et les 9 premiers comptes P3.

## 6. Interpréter le provisionnement

Le barème de provisionnement est une hypothèse de gestion du projet. Les avoirs et les clients publics reçoivent un taux nul. Les clients douteux privés sont provisionnés à 100 %, quelle que soit l’échéance. Le barème suivant s’applique aux autres factures.

| Situation | Taux |
|---|---:|
| Non échue | 0,1 % |
| Échue avec 0 à 30 jours de retard | 0,2 % |
| 31 à 60 jours | 0,4 % |
| 61 à 90 jours | 1 % |
| 91 à 180 jours | 4 % |
| 181 à 365 jours | 25 % |
| Plus de 365 jours | 100 % |

Le calcul est arrondi au centime par pièce. Dans la feuille `Balance`, la colonne `bad_debt` applique le taux au montant restant et `bad_debt_relancable` au montant relançable. Le portefeuille de démonstration représente respectivement **673 573,76 €** et **215 817,68 €** de provisions estimées.

Une facture litigieuse peut rester provisionnée alors que la relance classique est suspendue. Le taux de provisionnement ne détermine pas directement le rang de traitement.

## Pour aller plus loin

- [Présentation du projet](../README.md)
- [Guide du simulateur Power BI](../dashboard/README.md)
- [Dictionnaire des données](dictionnaire_donnees.md)
- [Installation et actualisation](documentation_technique.md)
