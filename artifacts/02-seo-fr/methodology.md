# Méthodologie — pilote SEO France Haloscan

Run : `fr-pilot-20260829T1637Z`  
Marché : France  
Langue : français  
Spécification : `occirank/Haloscan-openapi@9eb4e380ba0a4861358ee588474b6e10f6670b28`

## Périmètre

Ce pilote valide le protocole, les formats de réponse et un premier ensemble de graines. Il ne constitue pas encore la porte 2 complète.

- 12 graines issues de `Task.md`, du site officiel confirmé et de l'extraction antérieure de sa page d'accueil.
- métriques bulk conservées telles que renvoyées, y compris la chaîne `NA` ;
- SERP et métriques détaillées échantillonnées pour `mode islamique`, `abaya`, `qamis` et `djellaba homme` ;
- découverte exploratoire autour de `mode islamique`, `jilbab`, `khimar`, `qamis` et `djellaba homme` ;
- chaque réponse brute et chaque manifeste sont conservés sous `inputs/haloscan/fr-pilot-20260829T1637Z/`.

## Règles

- aucune valeur `NA`, nulle ou absente n'est complétée ;
- le volume SEO et le volume publicitaire restent des champs distincts ;
- l'intention n'est pas décidée par le mot-clé seul : les pages de SERP sont observées ;
- les domaines du top 10 sont des concurrents de SERP candidats, pas automatiquement des concurrents commerciaux ;
- aucune émotion ou croyance psychologique n'est dite prouvée par ces données.
