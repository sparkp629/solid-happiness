# Protocole d’extraction Haloscan — marché français

Statut : accès vérifié, pilote SEO France terminé, analyse approfondie en cours  
Date de vérification : 2026-08-29 UTC

## Références techniques

- Documentation officielle indiquée par Haloscan : `https://tool.haloscan.com/user/api`
- Base API documentée : `https://api.haloscan.com/api`
- Authentification : en-tête `haloscan-api-key`
- Spécification OpenAPI publique consultée : `occirank/Haloscan-openapi`, commit `9eb4e380ba0a4861358ee588474b6e10f6670b28`
- Marché couvert par défaut : France ; langue de libellé : `fr`

La documentation liée au compte nécessite une session Haloscan. La spécification publique sert à préparer le client, mais les réponses réelles de l’API restent la référence d’exécution.

## Secret

La clé est lue uniquement depuis la variable d’environnement `HALOSCAN_API_KEY`.

Interdictions :

- ne jamais écrire sa valeur dans Git, `.env.example`, un fichier Markdown, un test, un log ou un export ;
- ne jamais imprimer les en-têtes de requête ;
- ne jamais joindre le secret à un rapport d’erreur.

## Vérification réalisée

L’endpoint `GET /user/credit` a répondu HTTP 200 avec une structure contenant les champs `totalCredit` et `creditBreakdown`. Les valeurs n’ont pas été imprimées ni enregistrées. Cela confirme l’authentification et l’accès API au moment indiqué, sans préjuger des crédits disponibles lors des extractions futures.

## Manifeste obligatoire par extraction

Chaque run doit enregistrer, hors secret :

- identifiant de run et date/heure UTC ;
- pays : France ;
- langue : français (`fr`) ;
- appareil, si disponible ;
- période et historique demandés ;
- requête(s) graine(s) ;
- endpoint et paramètres/filtres ;
- version ou commit de la documentation utilisée ;
- statut HTTP, durée et identifiant de réponse s’il existe ;
- chemin et SHA-256 de la réponse brute ;
- crédits avant/après sous forme d’écart seulement si nécessaire au suivi, sans donnée de compte superflue.

## Endpoints utiles identifiés

- `/user/credit` : validation de l’accès ;
- `/keywords/overview` : métriques, historique, SERP et familles de mots-clés demandées explicitement ;
- endpoints de correspondances, questions, recherches associées, termes similaires et synonymes ;
- endpoint de recherche combinée ;
- endpoint de structure/clustering ;
- endpoints SERP historiques/comparatifs ;
- endpoints bulk ;
- endpoints domaines, pages et concurrents lorsque les URLs auront été fournies.

Les noms et schémas exacts doivent être lus depuis la spécification au moment de l’implémentation. Aucun champ absent ne sera fabriqué.

## Ordre d’exécution

1. Faire approuver la porte 0.
2. Obtenir les URLs et la vérité commerciale minimale, ou enregistrer une dérogation humaine explicitement limitée au SEO.
3. Faire valider la liste des graines et le budget de crédits. Le pilote borné utilise `inputs/haloscan/seeds-fr.json` ; tout élargissement important doit rester traçable.
4. Capturer le crédit sans enregistrer de valeur sensible inutile.
5. Sauvegarder chaque réponse brute avant transformation.
6. Normaliser sans remplacer les valeurs nulles.
7. Observer les SERP nécessaires et documenter l’intention.
8. Produire les clusters, limites et niveaux de confiance.

L’accès API vérifié n’autorise pas à franchir les portes de validation du workflow. La décision `DEFER_PRODUCT_INFORMATION_FOR_SEO` autorise uniquement l'analyse SEO ; elle ne valide aucun claim commercial ni contenu BOFU.
