# Workflow décisionnel LLM Ismcouture — Plan de développement

> **Pour Hermes :** exécuter ce plan tâche par tâche. Charger `test-driven-development` avant toute implémentation de code et `requesting-code-review` avant la livraison. Les portes 0 à 9 sont des contrôles techniques et documentaires internes : les franchir automatiquement lorsque leurs critères sont satisfaits. Ne demander aucune validation humaine intermédiaire. La seule validation humaine obligatoire intervient après le `Recap.md` final et concerne l’ordre explicite de mise en production.

**Objectif :** construire un workflow reproductible, auditable et bloquant qui transforme les sources du projet, les données Haloscan et les preuves commerçant en décisions SEO, segments, architecture et briefs, puis s’arrête obligatoirement sur `Recap.md` avant toute rédaction finale, préproduction ou production.

**Architecture :** conserver les sources originales en lecture seule, normaliser leurs références dans des manifestes séparés, puis faire progresser des artefacts versionnés dans un pipeline à portes. Chaque assertion porte un type de connaissance et des références. Un validateur automatique vérifie la présence, la forme, la traçabilité et l’état de la porte ; il ne remplace jamais la décision humaine.

**Stack envisagée :** Python 3, JSON Schema, Markdown, CSV/JSONL pour les exports, `pytest` pour les tests. Le client Haloscan ne sera choisi et implémenté qu’après obtention de la documentation et d’un accès autorisé. Aucun framework web, Vercel ou domaine à ce stade.

---

## 1. Constat réel du dépôt au 29 août 2026

Le brief indiquait que les sources n’étaient pas matérialisées, mais une nouvelle inspection et la confirmation humaine du commanditaire établissent désormais :

- présentes et non vides : `Task.md`, `New Strategy.md`, `Copy.md`, `4 - bulldozer.md`, `2bulldozer-ismcouture.md`, `5 bulldozer et variantes.md`, `Final-Prompt-Variante.md`, `TitlesMagnetico.md` et `Matière brute ismcouture.txt` ;
- `Copy avancée.md` a été remplacé dans l’état de travail par `Copy.md`, dont le contenu reprend les techniques de persuasion ; l’alias doit être enregistré sans réécrire l’historique Git ;
- décision humaine confirmée : `2bulldozer-ismcouture.md` est la source contenant la nomenclature dont `5 bulldozer et variantes.md` constitue la version clarifiée/canonique ; la correspondance des lignes 173–432 vers le fichier 5 doit être conservée ;
- une clé API Haloscan doit être fournie par variable d’environnement locale `HALOSCAN_API_KEY`, jamais écrite dans un document, le dépôt ou un export ; sa présence et sa validité restent à vérifier avant l’analyse ;
- aucun export brut Haloscan, dossier de vérité commerçant, `Recap.md`, configuration Vercel ou architecture applicative n’est actuellement visible ;
- plusieurs images et captures existent dans `uploads/`, mais leur rôle probatoire n’est pas établi ; elles ne doivent pas être considérées comme preuves avant inventaire et qualification.

Conséquence : commencer par la porte 0 et ne produire aucune conclusion SEO, commerciale, religieuse ou psychologique avant sa validation.

## 2. Invariants du système

### 2.1 Hiérarchie de résolution

Appliquer cet ordre, sans écraser les contradictions :

1. données mesurées et faits vérifiés ;
2. informations confirmées par le commerçant ;
3. contraintes de `Task.md` ;
4. règles de `Final-Prompt-Variante.md` ;
5. structure source de `4 - bulldozer.md` ;
6. nomenclature de `5 bulldozer et variantes.md` ;
7. exemples de `2bulldozer-ismcouture.md` ;
8. objectifs de `New Strategy.md` ;
9. techniques de `Copy.md` (alias historique : `Copy avancée.md`) ;
10. matière brute créative ;
11. titres de `TitlesMagnetico.md`.

Une priorité supérieure gagne pour la décision, mais la contradiction et les deux passages restent consignés.

### 2.2 Types de connaissance obligatoires

Toute assertion structurante doit avoir exactement un statut :

- `FAIT_SOURCE` : fait vérifié dans une source externe ou interne identifiable ;
- `DONNEE_MESUREE` : valeur issue d’une extraction ou mesure documentée ;
- `INFERENCE` : conclusion raisonnable dérivée de faits/données cités ;
- `HYPOTHESE` : proposition à tester ;
- `DECISION_HUMAINE` : arbitrage daté, attribué et explicite ;
- `INFORMATION_MANQUANTE` : dépendance non disponible ;
- `INTERDIT_FAUTE_PREUVE` : claim non publiable en l’état.

Champs minimaux : identifiant stable, texte, statut, source(s), emplacement précis, auteur/collecteur, date, marché, confiance, dépendances, notes et éventuelle date d’expiration.

### 2.3 Règles de progression

- Une étape lit uniquement les sources et artefacts déclarés dans son manifeste d’entrée.
- Chaque exécution crée un identifiant de run, un horodatage UTC, les versions/hachages d’entrée, les paramètres et les sorties.
- Les fichiers sources ne sont jamais renommés, corrigés ou écrasés. Les corrections vivent dans des tables d’alias/correspondance.
- Un validateur peut faire passer ou refuser les portes techniques 0 à 9 selon leurs critères vérifiables. Aucune approbation humaine intermédiaire n'est requise.
- `Recap.md` est produit à la fin des analyses et décisions. Seul un ordre humain explicite de mise en production, accompagné du périmètre exact, autorise le déploiement de production.
- L’absence de réponse, une approbation partielle ou un simple « vu » ne valent jamais ordre de production.
- Le GO de production doit référencer la version/hachage du `Recap.md` concerné. Toute modification structurante invalide le GO.

## 3. Arborescence cible

```text
.
├── sources/                         # Copies figées, jamais corrigées en place
│   ├── manifest.yaml
│   ├── aliases.yaml
│   ├── source-map.csv
│   └── originals/
├── inputs/
│   ├── merchant/                    # Données commerçant et registre de preuves
│   ├── haloscan/                    # Exports bruts immuables par run
│   ├── serp/                        # Observations SERP datées
│   ├── voice-of-customer/           # Avis, entretiens, recherche interne autorisés
│   └── religious/                   # Sources autorisées et validations séparées
├── schemas/                         # Contrats des artefacts
├── workflow/
│   ├── config.yaml                  # Marché FR, ordre, seuils, chemins
│   ├── gates.yaml                   # Entrées, sorties et bloqueurs par porte
│   └── claims-policy.yaml           # Claims permis/interdits et preuve requise
├── scripts/
│   ├── inventory_sources.py
│   ├── import_haloscan.py
│   ├── validate_artifact.py
│   ├── validate_gate.py
│   ├── build_traceability.py
│   └── check_recap_approval.py
├── artifacts/
│   └── runs/<run-id>/
│       ├── 00-inventory/
│       ├── 01-commercial-truth/
│       ├── 02-seo-fr/
│       ├── 03-segments/
│       ├── 04-architecture/
│       ├── 05-page-briefs/
│       ├── 06-micro-parts/
│       ├── 07-working-copy/
│       ├── 08-funnel/
│       ├── 09-reviews/
│       └── 10-recap/
├── tests/
└── Recap.md                         # Vue humaine générée, verrou de décision
```

Les noms sont proposés pour l’implémentation ; les sources actuellement à la racine restent intactes jusqu’à validation de l’inventaire et de la stratégie de copie.

## 4. Contrats d’artefacts à définir

Créer des schémas séparés pour :

- `source-entry` : fichier, nom canonique, alias, hachage, rôle, priorité, état, origine ;
- `claim` : statut épistémique, citation, emplacement, preuve et confiance ;
- `conflict` : sources en désaccord, règle de priorité, résolution et arbitre ;
- `merchant-fact` : SKU/offre, valeur, état de preuve, propriétaire et justificatif ;
- `seo-observation` : requête, métriques brutes, paramètres de collecte et référence d’export ;
- `serp-observation` : requête, date, appareil, fonctionnalités, types de pages et URLs ;
- `segment-candidate` : les quinze champs imposés par le brief ;
- `page-decision` : intention dominante, segment prioritaire, promesse, véhicule et CTA uniques ;
- `micro-part-decision` : identifiant source, action, raison, preuve, risque et phrase brute ;
- `copy-technique` : emplacement, raison, preuve requise, risque et surcharge ;
- `gate-result` : entrées, validations, erreurs bloquantes, avertissements et décision humaine ;
- `recap-decision` : état, approbateur, date, périmètre, hachage et commentaires.

Les références de source doivent atteindre au minimum `fichier + lignes` ou `export + ligne/enregistrement + paramètres du run`. Une URL seule n’est pas une preuve suffisante si le contenu exact utilisé n’est pas identifiable.

## 5. Plan d’implémentation

### Tâche 1 — Figer le protocole et écrire les tests de sécurité

**Objectif :** transformer les règles non négociables du brief en tests exécutables avant de construire le pipeline.

**Fichiers :**
- créer `tests/test_gate_order.py` ;
- créer `tests/test_claim_status.py` ;
- créer `tests/test_recap_lock.py` ;
- créer `tests/test_source_immutability.py` ;
- créer `workflow/gates.yaml` et `workflow/claims-policy.yaml`.

**Étapes :**
1. Écrire un test qui refuse la porte N si la porte N−1 n’est pas `PASSED` et, lorsqu’exigé, humainement approuvée.
2. Vérifier l’échec initial avec `pytest tests/test_gate_order.py -v`.
3. Écrire un test qui refuse une assertion sans statut ni source.
4. Écrire un test qui refuse les claims commerciaux/religieux sensibles sans preuve admissible.
5. Écrire un test qui refuse la phase 11 lorsque `Recap.md` est absent, `PENDING`, modifié après approbation ou approuvé hors périmètre.
6. Écrire un test qui détecte la modification d’une source figée via son hachage.
7. Implémenter seulement les validateurs minimaux nécessaires.
8. Exécuter `pytest tests/test_gate_order.py tests/test_claim_status.py tests/test_recap_lock.py tests/test_source_immutability.py -v`.

**Acceptation :** toutes les voies de contournement connues échouent explicitement ; le chemin valide passe.

### Tâche 2 — Porte 0 : inventorier et figer les sources

**Objectif :** produire un inventaire exhaustif sans corriger ni réinterpréter les originaux.

**Fichiers :**
- créer `sources/manifest.yaml`, `sources/aliases.yaml`, `sources/source-map.csv` ;
- créer `scripts/inventory_sources.py` ;
- produire `artifacts/runs/<run-id>/00-inventory/inventory.md` ;
- produire `conflicts.csv`, `missing-dependencies.csv`, `risk-passages.csv`, `numbering-map.csv`.

**Étapes :**
1. Tester l’inventaire des huit fichiers attendus, des deux fichiers vides et de `Copy.md` absent.
2. Copier les sources dans `sources/originals/` sans modifier les fichiers racine ; enregistrer SHA-256, taille, date et chemin d’origine.
3. Déclarer `Final-Prompt-Variante.md` comme canonique et `6 Final Prompt Variantes.md` comme alias, sous réserve de confirmation humaine.
4. Déclarer les alias de `4 - bulldozer.md` et `5 bulldozer et variantes.md` sans renommer les fichiers.
5. Enregistrer la décision humaine selon laquelle le bloc embarqué aux lignes 173–432 de `2bulldozer-ismcouture.md` est la source de la nomenclature, et cartographier sa version clarifiée dans `5 bulldozer et variantes.md`.
6. Classer chaque passage en instruction, fait allégué, hypothèse, exemple, placeholder, matière créative ou risque.
7. Cartographier la numérotation originale vers la nomenclature clarifiée, en conservant la citation exacte.
8. Enregistrer `Copy.md` comme nom canonique actuel avec `Copy avancée.md` comme alias historique, et vérifier l’intégrité de tous les fichiers désormais non vides.

**Porte 0 :** `PASSED` uniquement si les alias sont approuvés, chaque source a un rôle/état, les fichiers vides et absents sont résolus ou explicitement exclus, et aucune dépendance silencieuse ne subsiste.

### Tâche 3 — Porte 1 : dossier de vérité commerciale

**Objectif :** empêcher qu’une idée stratégique devienne un claim public sans propriétaire de preuve.

**Fichiers :**
- créer des modèles dans `inputs/merchant/` pour catalogue, économie unitaire, capacité, stocks, délais, retours, garanties, paiements, preuves et offres ;
- produire `01-commercial-truth/merchant-truth.csv` et `commercial-claims-register.md`.

**Étapes :**
1. Écrire des validations de champs minimaux par SKU et par offre.
2. Collecter les URLs officielles, catalogue, matières, tailles, confection et politiques.
3. Documenter prix, coûts, marge, capacité, variabilité des couturiers, stock et délais.
4. Inventorier chaque photo, avis, capture et justificatif ; noter propriétaire, consentement, date et portée.
5. Séparer offre actuelle et pistes : hausse de prix, luxe, pochette cuir, paiement fractionné, précommande, réservation et affiliation.
6. Attribuer à chaque claim : `PROUVEE`, `PROUVABLE`, `A_TESTER` ou `INTERDITE_FAUTE_PREUVE`.
7. Refuser tout brief BOFU tant que produit, prix, marge, capacité, délais, retours, garantie, stock et preuves minimales ne sont pas disponibles.

**Porte 1 :** chaque promesse structurante a une preuve, un propriétaire de preuve ou un blocage explicite.

### Tâche 4 — Construire l’import Haloscan reproductible

**Objectif :** importer des exports réels sans inventer de métrique et sans enfermer le workflow dans une API non documentée.

**Fichiers :**
- créer `scripts/import_haloscan.py` ;
- créer `schemas/seo-observation.schema.json` ;
- créer `tests/fixtures/haloscan/` avec un petit export anonymisé fourni ou autorisé ;
- créer `inputs/haloscan/README.md` décrivant le protocole.

**Étapes :**
1. Obtenir documentation API/export, mode d’authentification et autorisation ; ne jamais stocker la clé dans Git.
2. Définir les champs réellement disponibles avant de coder : pays, langue, appareil, période, volume, CPC, difficulté, saisonnalité et autres métriques.
3. Écrire des tests qui conservent les valeurs nulles et refusent toute métrique synthétisée.
4. Sauvegarder l’export brut immuable avant normalisation.
5. Générer un manifeste de collecte : France, français, appareil, période, date UTC, requête de départ, filtres, endpoint/version et identifiant d’export.
6. Rendre l’import idempotent et traçable jusqu’à la ligne brute.

**Acceptation :** le même export et la même configuration produisent le même jeu normalisé ; aucun champ absent n’est complété par supposition.

### Tâche 5 — Porte 2 : analyse SEO France et SERP

**Objectif :** établir des clusters et intentions à partir de demande observée, pas de psychologie supposée.

**Fichiers :**
- produire `02-seo-fr/methodology.md`, `keywords.csv`, `serp-observations.csv`, `clusters.csv`, `competitors.csv`, `hypothesis-tests.md`, `limits.md` ;
- conserver tous les exports dans `inputs/haloscan/<run-id>/raw/`.

**Étapes :**
1. Faire valider les graines : catégories, problèmes, usages, saisons, concurrents, pages et objections.
2. Extraire courte, moyenne et longue traîne, questions et modificateurs selon les capacités réelles de Haloscan.
3. Observer manuellement les SERP pour chaque échantillon décisionnel : type de pages, fonctionnalités, proximité et intention dominante.
4. Calculer le chevauchement de résultats selon une formule documentée ; garder le score brut et les URLs comparées.
5. Regrouper les requêtes par intention et chevauchement, puis séparer les problèmes/stades incompatibles.
6. Tester les hypothèses du brief avec possibilité explicite de rejet.
7. Croiser SEO, voix du client et comportements ; marquer la confiance faible si une seule famille de données existe.
8. Interdire l’usage de « LSI » comme métrique ; le conserver seulement comme vocabulaire hérité dans les briefs.

**Porte 2 :** rapport daté, données brutes présentes, intentions justifiées par SERP et limites explicites. Aucune émotion n’est marquée « prouvée » par le SEO seul.

### Tâche 6 — Porte 3 : segments et secrets candidats

**Objectif :** tester jusqu’à neuf segments, sans quota artificiel.

**Fichiers :**
- produire `03-segments/segment-matrix.csv`, `secret-candidates.md`, `rejected-or-merged.md` ;
- créer `schemas/segment-candidate.schema.json`.

**Étapes :**
1. Générer au maximum trois candidats `Problem Aware`, trois `Solution Aware` et trois `Product Aware`.
2. Renseigner pour chaque candidat : identifiant stable, cluster, requêtes/URL d’intention, situation, problème, croyance intérieure, croyance extérieure, véhicule, promesse, objections, preuves, funnel, CTA et confiance motivée.
3. Vérifier que la croyance extérieure est un mécanisme ou contexte démontrable, jamais un bouc émissaire.
4. Tester la distinction des candidats par intention, problème, véhicule, promesse et action.
5. Fusionner ou rejeter les doublons ; publier le nombre réellement défendable, même inférieur à neuf.
6. Marquer les formulations psychologiques sans convergence comme hypothèses.

**Porte 3 :** chaque segment retenu est relié à des requêtes, preuves requises et action distincte ; tous les rejets/fusions sont justifiés.

### Tâche 7 — Porte 4 : architecture sites/pages

**Objectif :** déduire le nombre de pages et de sites à partir des données.

**Fichiers :**
- produire `04-architecture/site-decision.md`, `pages.csv`, `url-tree.md`, `internal-links.csv`, `cannibalization-tests.csv`.

**Étapes :**
1. Mesurer le chevauchement d’intention/SERP entre clusters.
2. Affecter une intention dominante, un segment prioritaire, un niveau de conscience, une promesse, un véhicule et un CTA principal à chaque page proposée.
3. Fusionner les segments compatibles partageant intention, offre et promesse.
4. Documenter chaque séparation de page par un risque de dilution/cannibalisation.
5. N’autoriser un autre site que si marque, langue/pays, assortiment, gamme de prix, promesse, public ou SERP est durablement incompatible.
6. Reporter le choix du nom de domaine.

**Porte 4 :** nombre chiffré de sites/pages, arborescence et raisons ; aucune règle « un segment = une page/site ».

### Tâche 8 — Porte 5 : briefs éditoriaux

**Objectif :** créer un contrat de contenu unique par page.

**Fichiers :**
- produire `05-page-briefs/<page-id>.md` et `coherence-matrix.csv`.

**Étapes :**
1. Inclure thème, segment, conscience, funnel, intention, cluster, problème, croyances, véhicule, mécanisme, promesse, bénéfices, objections, preuves, offre, CTA, urgence, ton, exclusions et KPI.
2. Répondre aux cinq questions de cohérence imposées.
3. Tester automatiquement qu’une page n’a qu’une valeur dominante pour segment, intention, promesse, véhicule et CTA.
4. Bloquer les briefs BOFU incomplets et les claims religieux non validés séparément.

**Porte 5 :** aucun brief ne mélange deux segments/promesses incompatibles et chaque claim a une source ou un placeholder bloquant explicite.

### Tâche 9 — Porte 6 : sélection des micro-parties

**Objectif :** construire une trame propre à chaque page sans appliquer Bulldozer intégralement.

**Fichiers :**
- produire `06-micro-parts/<page-id>-selection.csv`, `<page-id>-outline.md`, `<page-id>-transitions.md`.

**Étapes :**
1. Lire `4 - bulldozer.md` comme structure source, la nomenclature validée comme index et `Final-Prompt-Variante.md` comme règle de sélection.
2. Évaluer chaque micro-partie : intention, fonction, continuité, preuve, risque et redondance.
3. Affecter `RETENUE`, `FUSIONNEE`, `DEPLACEE`, `REECRITE` ou `SUPPRIMEE`, avec raison.
4. Conserver l’identifiant et la phrase brute exacte pour chaque reformulation.
5. Construire les transitions douleur → mécanisme → preuve → offre → CTA avant la prose.
6. Interdire par défaut faux prix, fausse rareté, conspiration, ennemi humain, menace, stigmatisation et preuve sociale non contrôlée.

**Porte 6 :** la trame sert une seule trajectoire de décision et chaque exclusion comme chaque ajout est traçable.

### Tâche 10 — Porte 7 : texte de travail puis titres

**Objectif :** produire une copie de travail auditée, jamais publiable tant qu’un placeholder bloquant subsiste.

**Fichiers :**
- produire `07-working-copy/<page-id>-body.md`, `<page-id>-titles.md`, `<page-id>-claims.csv`, `<page-id>-techniques.csv`.

**Étapes :**
1. Rédiger le corps avant les titres.
2. Intégrer le champ lexical et les questions naturellement, sans bourrage.
3. Choisir quatre à six techniques maximum de `Copy avancée.md` ; documenter emplacement, fonction, preuve et risque.
4. Exiger une justification spécifique et transparente pour toute porte-au-nez.
5. Insérer les preuves au point de l’objection ; employer `[PREUVE BLOQUANTE : …]` si absente.
6. Générer ensuite les titres à partir du mécanisme réellement délivré.
7. Vérifier titres et paragraphes par paires : promesse livrée, chiffres prouvés, absence de danger artificiel et antagoniste admissible.
8. Faire des passes séparées contradictions, répétitions, claims, urgence, mobile et stigmatisation.

**Porte 7 :** texte complet et sourcé ; aucun placeholder ne peut être confondu avec du contenu publiable.

### Tâche 11 — Porte 8 : funnel, formulaires et urgence

**Objectif :** rendre chaque interaction honnête, opérationnelle et mesurable.

**Fichiers :**
- produire `08-funnel/funnel-map.md`, `forms.yaml`, `branching-tests.csv`, `urgency-register.csv`, `analytics-plan.md`, `privacy-review.md`.

**Étapes :**
1. Décrire pour chaque CTA l’action, la destination, les données collectées et ce qui arrive ensuite.
2. Limiter les questions de qualification au nécessaire ; bannir les réponses truquées et la culpabilisation.
3. Faire valider confidentialité, consentement et prospection avant implémentation.
4. Autoriser un quiz chronométré seulement si le temps mesure quelque chose d’utile et explicite.
5. Relier toute urgence à une date, capacité, stock ou échéance vérifiable.
6. Définir une source serveur unique pour l’expiration et tester l’égalité interface/serveur lors de la phase d’implémentation.
7. Définir les événements analytics sans prétendre à une attribution indisponible.

**Porte 8 :** chaque branche et urgence correspond à un fait opérationnel et chaque sortie respecte l’utilisateur.

### Tâche 12 — Porte 9 : revues spécialisées

**Objectif :** séparer les disciplines pour éviter qu’une validation SEO soit prise pour une validation commerciale ou religieuse.

**Fichiers :**
- produire sept checklists signées dans `09-reviews/` : SEO, factuelle, religieuse, éditoriale, conversion, opérationnelle et technique ;
- produire `blockers.csv` et `risk-acceptances.csv`.

**Étapes :**
1. Affecter un responsable compétent à chaque revue.
2. Pour le religieux, limiter les sources à la liste autorisée fournie par le commanditaire et conserver arabe, traduction intégrale, rapporteur, authenticité et lien précis.
3. Exiger une validation distincte de l’usage commercial d’un passage religieux.
4. Vérifier stock, capacité, confection et livraison contre chaque échéance.
5. Classer les constats `BLOCKER`, `MAJOR`, `MINOR` ou `ACCEPTED_RISK` ; seul un humain identifié accepte un risque.

**Porte 9 :** zéro bloqueur ouvert, ou arbitrage humain explicite remonté dans le récapitulatif sans masquer le risque.

### Tâche 13 — Porte 10 : générer et verrouiller `Recap.md`

**Objectif :** fournir la décision structurante en  un document humain et arrêter le workflow.

**Fichiers :**
- créer `scripts/build_recap.py`, `scripts/check_recap_approval.py` ;
- produire `artifacts/runs/<run-id>/10-recap/Recap.md` puis une copie contrôlée à la racine `Recap.md`.

**Contenu obligatoire :**
- nombre de sites/pages et justification ;
- arborescence et fonction de chaque page ;
- segments, problèmes, croyances, véhicules et solutions ;
- idée générale de chaque page limitée à 500 caractères espaces compris, vérifiée automatiquement ;
- micro-parties retenues/fusionnées/supprimées et raisons ;
- leviers émotionnels et techniques, risques et preuves ;
- offre, CTA et urgence exacte ;
- hypothèses faibles, informations manquantes et arbitrages ;
- décision : `PENDING`, `CHANGES_REQUESTED`, `REJECTED` ou `APPROVED` ;
- approbateur, date UTC, périmètre et hachage du contenu approuvé.

**Étapes :**
1. Générer d’abord avec `PENDING`.
2. Tester les limites de 500 caractères et toutes les références d’artefacts.
3. Arrêter le processus et solliciter la décision humaine.
4. En cas de modification demandée, rouvrir la première porte affectée, créer un nouveau run et préserver l’historique.
5. En cas d’approbation, figer le hachage ; ne rien produire encore tant qu’un GO explicite ne référence pas cette version.

**Porte 10 :** approbation humaine explicite et vérifiable. Sans elle, la commande de phase 11 doit retourner un refus non contournable.

### Tâche 14 — Phase 11, uniquement après GO explicite

**Objectif :** générer les pages approuvées, tester une préproduction, puis déployer uniquement après une seconde validation ciblée.

**Prérequis :** `Recap.md` approuvé, hachage inchangé, GO explicite, stack et domaine exacts approuvés, données réelles disponibles.

**Étapes :**
1. Choisir la stack en fonction du besoin approuvé, pas avant.
2. Générer seulement les pages et composants du périmètre approuvé.
3. Ajouter les mesures définies et tester CTA, formulaires, consentement, accessibilité, SEO, mobile, performance et compte à rebours.
4. Déployer une preview, jamais directement en production.
5. Faire relire la preview avec données/offres réelles.
6. Obtenir un GO de production distinct citant URL de preview et domaine exact.
7. Déployer sur Vercel puis vérifier par lecture réelle chaque page, formulaire, redirection, événement essentiel et expiration serveur.
8. Mesurer et créer un nouveau cycle ; ne jamais réécrire les décisions historiques.

## 6. Stratégie de tests globale

### Tests unitaires

- validation des statuts et références ;
- parsing des sources et conservation des lignes ;
- hachage/immutabilité ;
- normalisation Haloscan sans valeurs inventées ;
- schémas segment/page/micro-partie ;
- limite de 500 caractères ;
- verrou `Recap.md` et invalidation après modification.

### Tests d’intégration

- exécution d’un run miniature de la porte 0 à 10 avec fixtures non commerciales ;
- refus d’un saut de porte ;
- refus d’une page BOFU sans vérité commerciale minimale ;
- refus d’un claim religieux sans validation dédiée ;
- traçabilité d’une phrase finale jusqu’à la phrase brute et aux données ;
- reproduction exacte à partir des mêmes entrées/configurations.

### Tests manuels

- échantillonnage SERP ;
- contrôle des preuves commerçant ;
- revue religieuse indépendante ;
- revue éthique/stigmatisation ;
- cohérence offre-capacité-échéance ;
- vérification preview et production, seulement en phase 11.

### Commandes de vérification prévues

```bash
python -m pytest -v
python scripts/inventory_sources.py --check
python scripts/validate_artifact.py artifacts/runs/<run-id>
python scripts/validate_gate.py --run <run-id> --gate 10
python scripts/check_recap_approval.py --recap Recap.md --expected-hash <hash>
```

Les options exactes devront être implémentées et documentées ; ces commandes constituent l’interface cible du plan.

## 7. Risques et mesures de maîtrise

- **Sources incomplètes ou vides :** blocage de la porte 0, jamais de reconstruction silencieuse.
- **API Haloscan inconnue :** adapter l’import au format réel après documentation ; permettre l’import d’exports manuels autorisés.
- **Biais de confirmation des neuf segments :** journaliser candidats rejetés/fusionnés et publier le nombre soutenu.
- **Confusion SEO/psychologie :** exiger convergence des familles de données et statut d’hypothèse sinon.
- **Claims premium/luxe :** contrôler produit, finitions, service, prix, livraison, emballage et preuve ensemble.
- **Religion et réputation :** revue indépendante, sources fermées à la liste autorisée et suppression par défaut des contenus violents/stigmatisants.
- **Urgence artificielle :** registre opérationnel et, plus tard, source serveur unique.
- **Fuite de données/secrets :** secrets hors Git, minimisation des données, droits d’accès et conservation définie.
- **Dérive du LLM :** contrats structurés, température/configuration enregistrée si applicable, citations obligatoires et validation déterministe.
- **Approbation ambiguë :** état structuré, personne, date, portée et hachage.

## 8. Questions bloquantes à résoudre pendant les portes 0 et 1

1. Quelle est la liste fermée des savants, sites, ouvrages archive.org et chaînes officielles autorisés ?
2. Quelles URLs appartiennent à la marque, aux produits et aux concurrents ?
3. Qui est propriétaire de chaque catégorie de preuve et qui approuve chaque porte ?
4. Quel mode d’accès Haloscan est autorisé, quelle documentation/version et quels quotas s’appliquent ?
5. Quelles données de catalogue, coûts, marges, stocks, capacités, délais, retours et garanties peuvent être fournies ?
6. Les images de `uploads/` peuvent-elles être inventoriées comme preuves, et avec quels droits/consentements ?

## 9. Critère de fin du présent projet de décision

La première livraison est terminée lorsque les portes 0 à 9 sont validées, que `Recap.md` est généré avec toutes les décisions et limites, puis que le système s’arrête effectivement en attente d’une décision humaine. La création des pages, le choix définitif du domaine, Vercel et l’international sont hors périmètre tant qu’un `APPROVED` puis un GO explicite n’ont pas été reçus.
