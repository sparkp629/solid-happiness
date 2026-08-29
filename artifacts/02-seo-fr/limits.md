# Limites du pilote SEO France

- La porte 1 a été différée par décision humaine pour l'analyse SEO uniquement. Le catalogue, les coûts, marges, stocks, capacités, délais et garanties restent inconnus.
- `ismcouture.com` ne présente aucun meilleur mot-clé, aucune meilleure page et aucun concurrent dans l'index domaine Haloscan du pilote. Cela signifie « aucun résultat Haloscan observé », pas « aucune visibilité réelle ».
- La classification de catégories du domaine repose sur seulement trois signaux et paraît hors sujet ; elle ne doit pas guider la stratégie.
- L'appel complet `/keywords/overview` pour `mode islamique` a retourné `REQUEST_TIMEOUT`; les appels ciblés `metrics + serp` ont réussi.
- Un appel erroné à `/domains/competitors` a retourné HTTP 404 ; le chemin documenté `/domains/siteCompetitors` a ensuite réussi mais sans résultat.
- Les endpoints de découverte peuvent produire du bruit massif : par exemple, les recherches liées à `mode islamique` remontent de grandes marques généralistes et `djellaba homme` élargit vers l'ensemble de la mode homme. Un filtrage par intention et une revue SERP sont indispensables.
- Le endpoint `questions` a produit entre 28 et 87 résultats bruités sur 100 selon la graine examinée. `questions.csv` conserve le classement `DIRECTE`, `CATEGORIE_LIEE` ou `BRUIT_A_EXCLURE`; aucune question écartée ne doit alimenter un segment.
- Les dates de SERP observées varient selon les requêtes. Elles sont conservées ligne par ligne dans `serp-observations.csv`.
- Ce pilote ne suffit pas encore à valider neuf segments ni à décider du nombre final de pages/sites.
