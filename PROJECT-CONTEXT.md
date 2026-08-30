# Contexte de reprise — projet Ismcouture

Dernière mise à jour : 2026-08-29 16:18 UTC

## But

Construire un workflow LLM reproductible et traçable pour analyser d’abord le marché francophone avec Haloscan, tester les segments et secrets candidats, décider du nombre justifié de pages/sites, sélectionner les seules micro-parties utiles de Bulldozer et produire des briefs puis des textes de travail. Toute assertion doit rester distinguée comme fait sourcé, donnée mesurée, inférence, hypothèse, décision humaine ou information manquante.

## Verrou absolu

Le projet avance automatiquement par contrôles techniques et documentaires jusqu'au `Recap.md` final. Ne demander aucune validation humaine entre les portes 0 à 9. La seule validation humaine obligatoire concerne l'ordre explicite de mise en production. Aucune production Vercel avant :

1. un `Recap.md` complet ;
2. un ordre humain explicite de mettre le périmètre concerné en production.

L’absence de réponse ne vaut jamais ordre de production.

## Décisions humaines confirmées

- Le marché francophone est traité avant l’international.
- L'URL officielle du commerçant confirmée humainement est `https://ismcouture.com`. Elle avait été prise à tort pour le domaine du projet : le domaine du site affilié reste à choisir.
- Le compte Instagram officiel confirmé est `https://www.instagram.com/ismcouture/`.
- L'utilisateur, affilié Ismcouture, confirme les informations transmises par le commerçant et approuve les portes.
- L'analyse des fichiers `uploads/` est autorisée pour exploitation, sous réserve de ne pas inventer leurs droits, consentements ou portée probatoire.
- Le 2026-08-29, l'utilisateur a décidé de différer les informations produits de la porte 1 afin d'autoriser l'analyse SEO France. Cette dérogation n'autorise ni contenu BOFU final, ni claim produit, prix, qualité, stock, délai, garantie ou urgence non prouvé.
- Le 2026-08-29, l'utilisateur a supprimé toute validation humaine intermédiaire : poursuivre automatiquement jusqu'au `Recap.md`; ne solliciter un GO humain que pour la mise en production.
- L’hypothèse de neuf segments doit être testée, non imposée.
- Le point de départ est un domaine principal avec des pages distinctes ; plusieurs sites exigent une incompatibilité démontrée.
- Une page sert une intention dominante, un segment prioritaire, un niveau de conscience, une promesse, un véhicule et un CTA principal.
- Le corps est rédigé avant les titres.
- Tous les fichiers sources attendus sont désormais remplis.
- `2bulldozer-ismcouture.md` contient effectivement la source de la nomenclature ; `5 bulldozer et variantes.md` est sa version clarifiée/canonique. Conserver la correspondance, notamment le bloc source situé aux lignes 173–432 du fichier 2.
- `Copy.md` reprend les techniques auparavant associées à `Copy avancée.md`; traiter `Copy avancée.md` comme alias historique, sans restaurer ou écraser un fichier utilisateur sans demande.
- La variable `HALOSCAN_API_KEY` est présente et l’accès a été vérifié le 2026-08-29 : `GET /api/user/credit` a répondu HTTP 200. Aucune valeur de clé ou de crédit n’a été enregistrée.

## État vérifié du dépôt

Fichiers présents et non vides :

- `Task.md`
- `New Strategy.md`
- `Copy.md`
- `4 - bulldozer.md`
- `2bulldozer-ismcouture.md`
- `5 bulldozer et variantes.md`
- `Final-Prompt-Variante.md`
- `TitlesMagnetico.md`
- `Matière brute ismcouture.txt`

Le dossier `uploads/` contient 100 images JPEG et `bitcoin.pdf`. Un inventaire SHA-256 et une qualification initiale existent dans `artifacts/01-commercial-truth/`. Les images restent non qualifiées comme preuves faute de droits, consentements, source et portée confirmés. Le PDF Bitcoin semble hors périmètre mais n'a pas été déplacé ni supprimé.

État Git observé avant la création de ce fichier : `5 bulldozer et variantes.md` et `Matière brute ismcouture.txt` modifiés, `Copy avancée.md` supprimé, `Copy.md` et `.hermes/` non suivis. Ces changements sont considérés comme des changements utilisateur et ne doivent pas être annulés.

## Plan directeur

Le plan détaillé est :

`.hermes/plans/2026-08-29_133407-workflow-decisionnel-llm-ismcouture.md`

Ordre :

0. inventaire, alias, conflits, numérotation et risques ;
1. vérité commerciale et preuves ;
2. analyse SEO France Haloscan + SERP ;
3. segments et secrets candidats ;
4. architecture pages/sites ;
5. briefs éditoriaux ;
6. sélection des micro-parties ;
7. corps puis titres ;
8. funnel et urgence véridique ;
9. revues spécialisées ;
10. génération de `Recap.md` et arrêt ;
11. production seulement après approbation et GO explicites.

## Ordre de priorité des sources

1. données mesurées et faits vérifiés ;
2. informations confirmées par le commerçant ;
3. `Task.md` ;
4. `Final-Prompt-Variante.md` ;
5. `4 - bulldozer.md` ;
6. `5 bulldozer et variantes.md` ;
7. `2bulldozer-ismcouture.md` ;
8. `New Strategy.md` ;
9. `Copy.md` (`Copy avancée.md` comme alias historique) ;
10. matière brute ;
11. `TitlesMagnetico.md`.

## Haloscan et secrets

La clé est injectée localement sous le nom `HALOSCAN_API_KEY`. Ne jamais écrire sa valeur dans ce fichier, un autre Markdown, le code, Git, les logs ou les exports. `.env` et variantes locales sont ignorés ; `.env.example` ne contient aucune valeur.

Protocole : `inputs/haloscan/README.md`. Base API documentée : `https://api.haloscan.com/api`; authentification par en-tête `haloscan-api-key`. La spécification publique consultée est `occirank/Haloscan-openapi` au commit `9eb4e380ba0a4861358ee588474b6e10f6670b28`. Pour chaque collecte conserver pays, langue, appareil, période, date UTC, requête de départ, filtres, endpoint/version et export brut. Ne jamais compléter une métrique absente.

## Porte 1 — travail réalisé

- Modèles structurés créés dans `inputs/merchant/` : marque, catalogue, économie unitaire, opérations, politiques, offres et preuves.
- Générateur/validateur : `scripts/build_commercial_truth.py`.
- Artefacts : `artifacts/01-commercial-truth/merchant-truth.csv`, `commercial-claims-register.csv/.md`, `upload-inventory.csv`, `upload-qualification.md` et `gate-result.json`.
- 101 uploads inventoriés (100 JPEG + 1 PDF), tous conservés et non qualifiés automatiquement.
- Huit claims sensibles sont `INTERDITE_FAUTE_PREUVE`, notamment luxe/haut de gamme, haute couture, centaines de clients, hausse de prix, pochette cuir, paiement fractionné, garantie et urgence.
- L'URL officielle a été enregistrée dans `inputs/merchant/brand.csv`. Le site est confirmé fonctionnel par l'utilisateur et une extraction antérieure a réussi ; certains accès automatisés actuels rencontrent un blocage/HTTP 503 qui ne doit pas être présenté comme une panne du site.
- La dérogation de portée est enregistrée dans `inputs/merchant/gate-decision.json` et reflétée par `artifacts/01-commercial-truth/gate-result.json`.
- Le test automatisé complet passe : 13 tests au 2026-08-29.

## Points encore bloquants

- budget total de crédits Haloscan pour l’analyse approfondie au-delà du pilote ;
- URLs exactes de tous les concurrents ; le pilote SERP a déjà confirmé plusieurs domaines candidats ;
- catalogue, coûts, marges, stocks, capacités, délais, retours et garanties ;
- propriétaires des preuves et approbateurs des portes ;
- liste fermée des sources religieuses autorisées ;
- statut probatoire, droits et consentements des fichiers de `uploads/`.

## État des portes

- Porte 0 : `PASSED`, approuvée explicitement par le commanditaire le 2026-08-29 à 14:14:30 UTC avec la déclaration « J'approuve la porte 0 ». Le reçu et les hachages approuvés sont dans `artifacts/00-inventory/gate-result.json`.
- Porte 1 : `DEFERRED_BY_HUMAN_FOR_SEO_ONLY`. Neuf catégories de faits commerciaux restent manquantes, mais l'analyse SEO est explicitement autorisée. Le BOFU et les claims commerciaux non prouvés restent bloqués.
- Porte 2 : `PASSED_TECHNICAL`. Run Haloscan `fr-pilot-20260829T1637Z` : 38 réponses brutes et 38 manifestes, 675 observations de correspondances, 700 questions brutes filtrées, 8 SERP détaillées, 336 observations SERP et 6 clusters provisoires. Rapport : `artifacts/02-seo-fr/report-seo-fr.md`. Aucune psychologie n'est déclarée prouvée.
- Porte 3 : `PASSED_TECHNICAL` — 9 candidats testés, 7 retenus, 1 rejeté, 1 fusionné.
- Porte 4 : `PASSED_TECHNICAL` — 1 site et 8 pages principales recommandés.
- Porte 5 : `PASSED_TECHNICAL` — 8 briefs et matrice de cohérence produits.
- Porte 6 : `PASSED_TECHNICAL` — trames sélectives, transitions et exclusions produites.
- Porte 7 : `PASSED_WITH_PUBLICATION_BLOCKS` — 8 textes de travail et titres, tous non publiables en l'état.
- Porte 8 : `PASSED_TECHNICAL` — funnel sans urgence, formulaires personnels désactivés et analytics documentés.
- Porte 9 : `COMPLETE_WITH_BLOCKERS_ESCALATED_TO_RECAP` — 7 revues et 5 bloqueurs de production.
- Porte 10 : `RECAP_AND_EXPERIMENT_STRATEGY_COMPLETE_PRODUCTION_NOT_ORDERED` — `Recap.md` final complété avec la qualification des captures WhatsApp, la fourchette exploratoire de 100 à 500 €, neuf A/B tests et leurs garde-fous. Les captures restent déclaratives et non publiables comme preuves.
- Build et preview Vercel : `AUTORISES` par le commanditaire le 2026-08-29. Le prototype statique et le workflow de preview sont créés ; le workflow doit fournir l'URL sur la pull request avec les secrets GitHub.
- Production : `NON_AUTORISEE`, interdite sans un nouvel ordre humain explicite après examen des aperçus.

## Instruction de reprise

Lors d’une nouvelle session :

1. lire ce fichier et le plan directeur ;
2. vérifier `git status` et l’état réel des sources ;
3. ne pas interpréter les changements utilisateur comme des erreurs à annuler ;
4. lire `Recap.md`; le travail d'analyse est terminé et aucun déploiement ne doit être entrepris sans ordre humain explicite ;
5. vérifier la présence de `HALOSCAN_API_KEY` sans l’afficher, puis suivre `inputs/haloscan/README.md` ;
6. mettre à jour ce fichier à chaque décision structurante afin qu’une actualisation de session ne perde pas le contexte.
