# Journal d'utilisation de l'intelligence artificielle

**Projet :** Ignévia Solutions – Priorisation des relances clients  
**Auteur :** Garbis Karamanlian  
**Outil utilisé :** ChatGPT

## 1. Cadre d'utilisation

L'intelligence artificielle générative est utilisée comme outil
d'assistance à la réflexion métier, au développement technique
et à la documentation du projet.

Ce journal présente une sélection des principaux échanges, reformulés
pour faciliter leur lecture, ainsi que les arbitrages réalisés au
cours du projet.

La préparation des données synthétiques est décrite séparément
dans la documentation méthodologique.

## 2. Historique des échanges

| Date | Prompt | Éléments retenus | Éléments écartés et justification |
|---|---|---|---|
| 24/12/2026 | P01 – Problématique | Une problématique intégrant la priorisation des relances et les ressources disponibles. | Une approche uniquement descriptive des impayés, insuffisante pour répondre au besoin décisionnel. |
| 25/12/2026 | P02 – Recherche d'une API | L'API gouvernementale des jours fériés pour calculer la capacité mensuelle de traitement. | L'API BODACC, dont l'intégration aurait complexifié le rapprochement avec le référentiel client. |
| 27/12/2026 | P03 – Comportement de paiement | Un historique de paiement sur 36 mois et la prise en compte du retard par rapport à l'échéance contractuelle. | Un historique de 12 mois, peu représentatif dans un contexte de facturation majoritairement annuelle. |
| 27/12/2026 | P04 – Capacité de traitement | Un calcul dynamique intégrant les jours ouvrés, les effectifs et la productivité quotidienne. | Une capacité fixe de 800 comptes par mois, qui ne tient pas compte des variations du calendrier. |
| 27/12/2026 | P05 – Indicateurs de performance | Trois indicateurs de couverture permettant de comparer les stratégies de relance. | Une estimation directe des encaissements futurs, faute d'historique suffisant sur l'efficacité des relances. |
| 27/12/2026 | P06 – Cadrage du projet | La formalisation du besoin métier, des utilisateurs et des livrables attendus. | Une problématique limitée à un volume fixe de comptes à traiter. |
| 27/12/2026 | P07 – Documentation | La structure du README proposée par DataSuits, complétée par un tableau des technologies et un suivi d'avancement. | Les informations trop détaillées déjà présentes dans la fiche de cadrage. |
| 27/12/2026 | P08 – Vérification des importations | Utilisation de head(), shape, columns.tolist() et sheet_names pour contrôler les données collectées. | Contrôles approfondis reportés à la phase d'exploration et de diagnostic de qualité. |
| 27/12/2026 | P09 – Documentation du notebook | Rédaction de cellules Markdown présentant les sources, leur utilité métier et les objectifs des traitements. | Descriptions techniques trop détaillées écartées pour privilégier la lisibilité. |
| 27/12/2026 | P10 – Organisation du notebook | Organisation progressive des cellules, de l'importation des bibliothèques jusqu'à l'export du calendrier mensuel. | Nettoyage et consolidation des données reportés à un notebook distinct. |
| 28/12/2026 | P11 – Centralisation des données | Utilisation de la méthode to_sql() pour transférer les DataFrames Pandas dans MySQL. | Importation manuelle des fichiers écartée pour permettre les actualisations mensuelles. |
| 28/12/2026 | P12 – Connexion MySQL | Diagnostic des erreurs de connexion et actualisation des variables d'environnement. | Création d'un utilisateur supplémentaire écartée pour conserver une configuration locale simple. |
| 28/12/2026 | P13 – Qualification des données métier | Préparation de questions destinées au responsable du recouvrement pour identifier les règles de gestion et les colonnes utiles. | Hypothèses non confirmées laissées en attente de validation métier. |
| 28/12/2026 | P14 – Sélection des données SQL | Sélection des colonnes pertinentes à partir des besoins métier et des réponses recueillies. | Informations techniques, commerciales et comptables sans utilité pour les livrables écartées. |
| 28/12/2026 | P15 – Automatisation des extractions SQL | Lecture des fichiers SQL depuis Python et exécution des requêtes avec pd.read_sql(). | Duplication des requêtes dans le notebook écartée pour faciliter leur maintenance. |
| 29/12/2026 | P16 – Diagnostic de qualité des données | Identification des doublons, des valeurs manquantes et des incohérences métier à l'aide de pandas. | Suppression systématique des valeurs manquantes écartée, certaines étant justifiées par les règles métier. |
| 29/12/2026 | P17 – Harmonisation des données | Uniformisation des noms de colonnes, standardisation des SIREN et SIRET et conversion des dates. | Conversion systématique des identifiants internes écartée, les formats ASW et CMS étant déjà homogènes. |
| 29/12/2026 | P18 – Consolidation des données | Sélection des clés de jointure, consolidation des différentes sources et contrôle de l'intégrité comptable. | Jointures directes sur les comptes clients écartées lorsque les différences de granularité présentent un risque de duplication des montants. |
| 29/12/2026 | P19 – Automatisation du pipeline | Adaptation du modèle de script fourni par DataSuits aux traitements validés dans le notebook, avec journalisation et contrôles automatisés. | Automatisation des analyses métier écartée à ce stade afin de conserver un pipeline dédié à la préparation des données. |
| 29/12/2026 | P20 – Modélisation relationnelle | Identification des entités, des attributs, des clés primaires et des cardinalités à partir de la balance enrichie. | Conservation d'une table unique écartée afin de limiter les redondances et de garantir l'intégrité référentielle. |
| 29/12/2026 | P21 – Création et automatisation de la base MySQL | Création des tables, définition des contraintes, automatisation du chargement, gestion des transactions et contrôles d'intégrité. | Utilisation du paramètre replace écartée afin de préserver les contraintes relationnelles. |
| 29/12/2026 | P22 – Protection des données et RGPD | Démonstration de la pseudonymisation par SHA-256, gestion des habilitations MySQL, réflexion sur la conservation et rédaction de la documentation RGPD. | Modification des identifiants dans la balance opérationnelle écartée afin de préserver les besoins métier de répartition des portefeuilles. |
| 29/12/2026 | P23 – Développement de l'API REST | Adaptation du kit FastAPI fourni par DataSuits, création de routes de consultation et utilisation du compte MySQL en lecture seule. | Limitation du nombre de routes aux besoins métier afin de conserver une architecture simple. |
| 29/12/2026 | P24 – Sécurisation et contrôle de l'API | Authentification par clé API, validation des paramètres, contrôle des codes HTTP et documentation Swagger UI. | Déploiement externe écarté, une exécution locale étant suffisante dans le cadre du projet. |
| 30/12/2026 | P25 – Analyse descriptive du portefeuille | Analyse de la répartition des encours, de l'ancienneté des créances et de leur concentration avec Pandas et Seaborn. | Analyses complémentaires des profils clients, des litiges et des comportements de paiement écartées afin de limiter les redondances avec le modèle de priorisation. |
| 30/12/2026 | P26 – Granularité du modèle de priorisation | Distinction entre la pièce comptable pour les calculs, le compte ASW pour la charge de travail et le SIREN pour la consolidation du risque. | Priorisation exclusivement par SIREN écartée en raison de la gestion potentiellement indépendante des établissements. |
| 30/12/2026 | P27 – Construction du score de priorité | Utilisation de grilles de notation simples et des pondérations recueillies auprès du responsable recouvrement. | Modélisation prédictive écartée afin de privilégier une méthode explicable et compatible avec les besoins métier. |
| 30/12/2026 | P28 – Exploitation du modèle de priorisation | Génération d'un classeur Excel opérationnel et intégration des trois indicateurs de couverture dans l'API REST. | Paramétrage dynamique dans Excel écarté afin de centraliser les simulations dans Power BI. |
| 30/12/2026 | P29 – Conception du simulateur Power BI | Définition des paramètres de ressources, calcul de la capacité mensuelle et création des mesures DAX de référence. | Utilisation d'une capacité de traitement fixe écartée afin de permettre la simulation de différents scénarios. |
| 30/12/2026 | P30 – Priorisation dynamique en DAX | Adaptation du modèle Python en DAX avec des pondérations modifiables, un classement dynamique et un contrôle de validité des pondérations. | Utilisation exclusive du classement Python écartée afin de permettre la comparaison des stratégies. |
| 30/12/2026 | P31 – Optimisation des performances Power BI | Analyse des temps d'exécution, utilisation de TOPN et RANKX et précalcul du rang de départage dans Power Query. | Première méthode de classement par comparaisons successives écartée en raison de temps de réponse supérieurs à huit secondes. |
| 30/12/2026 | P32 – Comparaison des stratégies | Calcul des trois indicateurs de couverture et des écarts en points de pourcentage à capacité de traitement identique. | Comparaison de stratégies à ressources différentes écartée afin d'isoler l'effet des pondérations. |
| 31/12/2026 | P33 – Conception du rapport Power BI | Organisation du rapport en deux pages complémentaires, définition de la charte graphique et hiérarchisation des indicateurs. | Regroupement de l'ensemble des fonctionnalités sur une seule page écarté afin de préserver la lisibilité du rapport. |
| 31/12/2026 | P34 – Construction du plan de relance | Synchronisation des paramètres, visualisation de la charge de travail par collaborateur et création d'une liste dynamique des comptes prioritaires. | Réaffectation automatique des comptes écartée afin de conserver la responsabilité des arbitrages au responsable du recouvrement. |
| 31/12/2026 | P35 – Contrôle et validation du simulateur | Vérification de la cohérence des résultats entre Python, FastAPI et Power BI, tests des filtres, des scénarios et des performances. | Suppression de la page de contrôle écartée afin de faciliter la maintenance et les vérifications ultérieures. |
| 31/12/2026 | P36 – Rédaction de la documentation technique | Assistance à la rédaction de la documentation à partir des fichiers du projet, présentation de l'architecture, des prérequis, de l'ordre d'exécution des traitements et des procédures de contrôle. | Description détaillée de chaque ligne de code écartée afin de privilégier la reproductibilité et la maintenance de la solution. |
| 31/12/2026 | P37 – Rédaction de la documentation fonctionnelle | Assistance à la rédaction d'un guide utilisateur présentant les règles de gestion, l'utilisation du simulateur Power BI, l'interprétation des indicateurs et l'exploitation de la balance Excel. | Présentation des mécanismes techniques de calcul écartée du guide utilisateur afin de privilégier une approche opérationnelle adaptée aux utilisateurs métier. |
| 31/12/2026 | P38 – Contrôle de cohérence du projet | Assistance à la vérification de la cohérence entre les notebooks, les scripts, les documentations et les livrables. Recalcul des indicateurs de couverture et contrôle des dépendances Python. | Ajout de fonctionnalités supplémentaires écarté afin de préserver le périmètre initial du projet et de privilégier la fiabilité des traitements existants. |
| 01/01/2027 | P39 – Relecture et amélioration du rapport professionnel | Échanges sur la structure du rapport, assistance rédactionnelle, correction des formulations et vérification de la cohérence des informations présentées avec les travaux réalisés. | Certaines formulations proposées ont été écartées ou reformulées afin de préserver la précision des explications métier et le style personnel de rédaction. |

## 3. Prompts de référence

### P01 – Formalisation de la problématique

> Je travaille sur un projet de recouvrement client. Le responsable
> doit répartir chaque mois les comptes à relancer entre quatre
> collaborateurs, avec une capacité de traitement limitée.
> Comment formuler ma problématique en une phrase sous la forme
> « Comment… pour… ? » en faisant ressortir la décision métier ?

### P02 – Recherche d'une API

> Je cherche une API publique et gratuite qui pourrait apporter
> une information complémentaire à mon projet de recouvrement.
> Quelles seraient les API les plus pertinentes, sachant que je
> souhaite conserver une architecture relativement simple ?

### P03 – Comportement de paiement

> La majorité de mes clients sont facturés une fois par an,
> avec des délais de paiement différents. Est-ce pertinent de
> calculer un délai moyen de paiement sur 12 mois ?
> Comment prendre en compte les nouveaux clients qui n'ont
> encore aucun historique de règlement ?

### P04 – Capacité de traitement

> Le responsable dispose de quatre chargés de recouvrement
> capables de traiter environ 200 comptes chacun par mois.
> Cependant, le nombre de jours travaillés varie selon les mois.
> Comment utiliser l'API des jours fériés pour calculer
> automatiquement une capacité de traitement plus réaliste ?

### P05 – Indicateurs de performance

> Quels seraient les indicateurs les plus intéressants pour
> un responsable recouvrement qui souhaite prioriser les relances
> en fonction des montants échus, de l'ancienneté des créances
> et du risque client ? Je souhaite pouvoir comparer plusieurs
> stratégies à capacité de traitement identique.

### P06 – Cadrage du projet

> Le responsable du recouvrement extrait et consolide manuellement
> plusieurs fichiers chaque mois. Il souhaite automatiser cette
> préparation, disposer d'une balance enrichie et pouvoir simuler
> différentes stratégies de relance dans Power BI.
> Aide-moi à structurer une fiche de cadrage présentant le contexte,
> le besoin métier, les utilisateurs, les sources de données,
> les KPI et les livrables attendus.

### P07 – Rédaction du README

> Peux-tu m'aider à rédiger le README de mon projet GitHub
> en respectant le modèle fourni par DataSuits ?
> Je souhaite une présentation professionnelle et synthétique
> du projet, avec les sources de données, les technologies
> utilisées, l'organisation du dépôt et une checklist permettant
> de suivre son avancement.

### P08 – Vérification des importations

> Quels codes Python je peux utiliser pour vérifier que mes fichiers
> Excel et CSV ont bien été importés ? J'aimerais vérifier le nombre
> de lignes, les colonnes et les différents onglets en utilisant
> principalement les méthodes vues pendant la formation.

### P09 – Documentation du notebook

> Peux-tu m'aider à rédiger les cellules Markdown de mon notebook
> de collecte ? Je voudrais expliquer à quoi sert chaque fichier,
> quelles informations il apporte et pourquoi il est utile pour
> répondre à ma problématique métier.

### P10 – Organisation du notebook

> Dans quel ordre tu organiserais les différentes cellules de mon
> notebook de collecte ? J'aimerais avoir un cheminement logique
> entre l'importation des bibliothèques, la récupération des fichiers,
> les vérifications et la collecte des données par API, sans commencer
> le nettoyage des données à cette étape.

### P11 – Centralisation des données

> J'ai déjà importé tous mes fichiers Excel et CSV dans Python avec
> Pandas. Est-ce qu'il existe une méthode simple pour envoyer directement
> mes DataFrames dans MySQL sans avoir à importer manuellement chaque
> fichier dans Workbench ?
> Je voudrais pouvoir actualiser mes données tous les mois.

### P12 – Résolution des problèmes de connexion MySQL

> Je rencontre une erreur 1045 lorsque j'essaie de me connecter à MySQL
> depuis Python alors que ma connexion fonctionne dans Workbench.
> Comment identifier l'origine du problème et actualiser les identifiants
> enregistrés dans mon fichier .env ?

### P13 – Qualification des données métier

> Avant de commencer mes extractions SQL, je voudrais échanger avec
> mon ancien responsable pour valider la signification des colonnes
> et les règles de gestion du recouvrement.
> Peux-tu m'aider à préparer une liste de questions par fichier source
> en tenant compte de ma problématique et de mes trois KPI ?

### P14 – Sélection des données SQL

> À partir des réponses obtenues auprès du responsable du recouvrement,
> peux-tu m'aider à identifier les colonnes à conserver dans chaque
> extraction SQL et à justifier celles que l'on peut écarter ?
> Je souhaite rester dans le périmètre défini dans ma fiche projet
> sans ajouter de nouveaux indicateurs.

### P15 – Automatisation des extractions SQL

> Mes requêtes SQL sont déjà écrites et enregistrées dans des fichiers
> .sql depuis MySQL Workbench. Comment les exécuter directement dans
> mon notebook Python sans avoir à les recopier ?
> Je voudrais récupérer les résultats dans des DataFrames Pandas,
> vérifier leurs dimensions et les exporter au format CSV.

### P16 – Diagnostic de qualité des données

> Je dispose de plusieurs fichiers contenant des données comptables,
> commerciales et financières relatives au recouvrement client.
> Quels contrôles de qualité puis-je réaliser avec pandas pour
> identifier les doublons, les valeurs manquantes et les incohérences
> métier tout en distinguant les anomalies des situations légitimes ?

### P17 – Harmonisation des données

> Mes différentes sources présentent des noms de colonnes et des
> formats de données hétérogènes. Certains identifiants SIREN et
> SIRET ont également perdu leurs zéros initiaux lors de l'importation.
> Comment harmoniser ces données avec pandas afin de préparer
> les futures jointures entre les différentes sources ?

### P18 – Consolidation des données

> Je souhaite enrichir ma balance âgée avec les informations issues
> des portefeuilles clients, des litiges, des données juridiques,
> des scores de solvabilité et de l'historique des paiements.
> Comment consolider ces sources présentant des niveaux de granularité
> différents tout en conservant une ligne par pièce comptable ?
> Quels contrôles mettre en place pour garantir la conservation
> des montants comptables avant et après les jointures ?

### P19 – Automatisation du pipeline

> Comment adapter le modèle de pipeline Python fourni dans
> la séquence 4 de la formation aux traitements réalisés
> dans mon notebook de préparation des données ?
> Je souhaite automatiser leur exécution, conserver les
> contrôles d'intégrité et disposer d'un journal d'exécution.

### P20 – Modélisation relationnelle

> Je dispose d'une balance enrichie contenant 50 colonnes
> et plusieurs niveaux de granularité.
> Comment identifier les entités métier, leurs attributs,
> leurs clés primaires et leurs cardinalités afin de construire
> un modèle conceptuel et physique de données cohérent ?

### P21 – Création et automatisation de la base MySQL

> Comment créer et alimenter une base relationnelle MySQL
> à partir de mes données préparées avec pandas ?
> Comment automatiser son actualisation mensuelle tout en
> respectant les clés étrangères, en conservant la structure
> des tables et en contrôlant l'intégrité des données ?

### P22 – Protection des données et RGPD

> Comment appliquer les principes de protection des données
> étudiés pendant la formation à mon projet de recouvrement ?
> Je souhaite notamment démontrer la pseudonymisation des
> collaborateurs, la gestion des droits d'accès à MySQL
> et documenter les règles de conservation des données.

### P23 – Développement de l'API REST

> Je souhaite développer une API REST à partir de ma base
> de données MySQL en reprenant les méthodes enseignées
> dans le kit pédagogique DataSuits.
> Comment adapter les fichiers fournis à mon projet de
> recouvrement tout en conservant une architecture simple ?

### P24 – Sécurisation et contrôle de l'API

> Comment sécuriser les accès à mon API avec le compte MySQL
> en lecture seule déjà créé et une clé stockée dans le fichier .env ?
> Quels tests réaliser pour vérifier le fonctionnement des routes,
> la gestion des erreurs et la validité des réponses HTTP ?

### P25 – Analyse descriptive du portefeuille

> Quelles analyses descriptives seraient pertinentes pour
> caractériser mon portefeuille de créances et justifier
> les critères de priorisation des relances ?
> Je souhaite limiter cette analyse aux observations nécessaires
> à la compréhension de la problématique métier, compte tenu
> des fonctionnalités prévues dans Power BI.

### P26 – Granularité du modèle de priorisation

> Quels sont les avantages et les inconvénients d'une priorisation
> des relances par facture, par compte client ou par SIREN ?
> Une même entreprise peut disposer de plusieurs établissements
> dont les comptabilités sont indépendantes.
> Quelle granularité retenir pour estimer la charge de travail ?

### P27 – Construction du score de priorité

> Comment construire un score de priorité simple et explicable
> à partir du montant des créances, de leur ancienneté
> et du risque client ?
> Je souhaite respecter les pondérations communiquées par
> le responsable recouvrement et obtenir cinq niveaux de priorité.

### P28 – Exploitation du modèle de priorisation

> Comment organiser l'export Excel pour permettre aux chargés
> de recouvrement de consulter leurs comptes prioritaires
> et le détail des factures associées ?
> Comment réutiliser ces résultats dans mon API REST pour
> calculer les indicateurs de couverture selon une capacité
> de traitement donnée ?

### P29 – Conception du simulateur Power BI

> Je souhaite permettre au responsable du recouvrement de modifier
> le nombre de collaborateurs, leur productivité, leurs absences
> et le temps consacré aux relances. Comment calculer une capacité
> mensuelle dynamique en tenant compte des jours ouvrés du mois ?

### P30 – Priorisation dynamique en DAX

> Mon modèle Python calcule un score de priorité à partir du
> montant, de l'ancienneté et du risque client.
> Comment reproduire ce classement dans Power BI avec des
> pondérations modifiables tout en conservant les mêmes règles
> de départage des comptes ?

### P31 – Optimisation des performances Power BI

> Lorsque je modifie le curseur d'effectif, Power BI met environ
> neuf secondes à afficher les résultats.
> Comment identifier l'origine du ralentissement et optimiser
> mes mesures DAX sans modifier les résultats métier ?

### P32 – Comparaison des stratégies

> Comment comparer les résultats de la stratégie de référence
> calculée en Python avec ceux d'une stratégie simulée dans
> Power BI, en conservant la même capacité de traitement ?

### P33 – Conception du rapport Power BI

> Quelle structure donner à mon rapport Power BI pour permettre
> au responsable du recouvrement de comparer les stratégies
> et aux collaborateurs de consulter leur plan de relance ?
> Je souhaite conserver une interface simple et lisible.

### P34 – Construction du plan de relance

> Comment afficher uniquement les comptes sélectionnés par
> le simulateur et permettre un filtrage par chargé de
> recouvrement sans modifier le classement global des comptes ?

### P35 – Contrôle et validation du simulateur

> Quels contrôles effectuer pour vérifier la cohérence des
> résultats entre mon notebook Python, mon API REST et mon
> rapport Power BI, notamment lorsque les paramètres de
> simulation sont modifiés ?

### P36 – Rédaction de la documentation technique

> À partir de l'ensemble des fichiers de mon projet, peux-tu
> m'aider à rédiger une documentation technique permettant
> à une autre personne de préparer son environnement,
> d'exécuter les traitements et d'actualiser les données
> chaque mois ?
> Je souhaite une documentation simple, fidèle au code
> existant et suffisamment détaillée pour permettre la
> reprise du projet.

### P37 – Rédaction de la documentation fonctionnelle

> Peux-tu m'aider à rédiger un guide destiné au responsable
> du recouvrement et aux chargés de recouvrement ?
> L'objectif est de leur permettre de comprendre les règles
> de priorisation, de comparer différentes stratégies dans
> Power BI et d'exploiter le plan de relance ainsi que la
> balance Excel, sans nécessiter de connaissances techniques.

### P38 – Contrôle de cohérence du projet

> Peux-tu effectuer un dernier contrôle de cohérence de
> l'ensemble de mon projet à partir de la version actualisée
> du dépôt ? Je souhaite notamment vérifier la concordance
> des résultats entre les différents livrables, les dépendances
> nécessaires à l'exécution des scripts et la cohérence
> des documentations.

### P39 – Relecture et amélioration du rapport professionnel

> Peux-tu relire mon rapport professionnel et me proposer
> des corrections de formulation, de clarté et de cohérence ?
> Je souhaite également échanger sur la pertinence des
> explications techniques et métier au regard des travaux
> réalisés et des compétences évaluées.