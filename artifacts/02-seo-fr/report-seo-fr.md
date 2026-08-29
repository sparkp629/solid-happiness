# Rapport SEO France — Porte 2

Run Haloscan : `fr-pilot-20260829T1637Z`  
Marché : France  
Langue : français  
Statut : `READY_FOR_HUMAN_VALIDATION`

## 1. Périmètre et traçabilité

L’analyse couvre 12 graines initiales, 675 observations issues des correspondances lexicales, 700 questions brutes, 8 SERP détaillées et 336 résultats de SERP. Les 38 réponses brutes et leurs 38 manifestes sont conservés dans `inputs/haloscan/fr-pilot-20260829T1637Z/`.

La porte 1 est différée pour le SEO uniquement. Cette analyse ne prouve donc aucune matière, qualité, marge, disponibilité, capacité, garantie, urgence ou promesse produit.

## 2. Demande observée

Les principales graines mesurées dans le bulk sont :

| Requête | Volume SEO | CPC | Concurrence |
|---|---:|---:|---:|
| abaya | 27 600 | 0,42 | 1 |
| djellaba homme | 3 500 | 0,35 | 1 |
| jilbab | 2 600 | 0,34 | 0,98 |
| khimar | 1 700 | 0,40 | 1 |
| qamis | 1 000 | 0,79 | 1 |
| mode islamique | 70 | 0,42 | 0,99 |

Source : `inputs/haloscan/fr-pilot-20260829T1637Z/raw/keywords-bulk-a20b8232c806.json`.

Les formulations `vêtement musulman`, `vêtement pudique femme`, `cape femme musulmane`, `veste homme musulman` et `mode islamique haut de gamme` ont reçu `NA` dans ce bulk. Cela ne signifie pas nécessairement zéro recherche ; aucune valeur exploitable n’a été fournie par Haloscan pour ces formulations exactes.

## 3. Clusters défendables à ce stade

Six clusters d’intention/produit sont soutenus :

1. **Mode musulmane/modeste femme** : `mode islamique`, `tenue musulmane`, `vêtement femme voilée`. Les chevauchements Jaccard du top 10 atteignent 0,462 à 0,500 entre ces requêtes.
2. **Abaya** : intention mixte entre définition, information et catégorie e-commerce.
3. **Jilbab** : recherche produit/catégorie, avec variantes de nombre de pièces, matière, couleur et prix.
4. **Khimar** : recherche produit/catégorie, avec variantes de nombre de voiles, longueur, couleur et prix.
5. **Qamis homme** : intention mixte entre définition et achat ; Wikipédia puis de nombreuses boutiques apparaissent dans la SERP.
6. **Djellaba homme** : intention principalement transactionnelle, dominée par catégories commerciales et marketplaces.

Le détail figure dans `clusters.csv`, `intentions.md` et `serp-overlap.csv`.

## 4. Séparation homme/femme et pages

Les univers qamis/djellaba et mode femme/abaya/jilbab/khimar ne doivent pas partager un message dominant. Les produits, formulations et SERP sont distincts.

Les SERP spécialisées d’abaya, jilbab, khimar, qamis et djellaba ne soutiennent pas l’idée d’une page générique unique couvrant toute la demande. Elles justifient des pages ou catégories séparées à évaluer à la porte 4. Cette conclusion ne fixe pas encore le nombre définitif de pages : l’offre réellement disponible demeure inconnue.

## 5. Concurrents SERP observés

Les SERP confirment plusieurs acteurs cités dans `Task.md` :

- My Qamis apparaît sur `qamis` et `djellaba homme` ;
- Mayssa et Anika apparaissent sur `mode islamique` ;
- d’autres domaines récurrents incluent Neyssa Shop, Jennah Boutique, Nabira, Oummi Muslim et Almoultazimoun.

Ces domaines sont des concurrents de SERP candidats. Leur présence ne prouve pas qu’ils ciblent la même clientèle, le même niveau de prix ou la même proposition commerciale qu’Ismcouture.

## 6. Questions et parcours pédagogique

Le endpoint `questions` a fortement élargi les voisinages et généré du bruit. Chaque ligne est conservée dans `questions.csv` avec l’un des statuts :

- `DIRECTE` ;
- `CATEGORIE_LIEE` ;
- `BRUIT_A_EXCLURE`.

Les questions de définition soutiennent une couche TOFU pour certaines catégories, notamment abaya et qamis. Les recherches de variantes, matières, coupes, prix et usages soutiennent davantage des contenus MOFU/BOFU. Aucune question religieuse ne peut être traitée comme une validation religieuse.

## 7. Hypothèses du brief

- **Neuf segments déjà présents dans la demande : non établi.** Les données distinguent six clusters, pas neuf personas.
- **Identité intégrée comme besoin profond : hypothèse.** Le SEO observe surtout produits, catégories, styles, coupes, matières, prix et définitions.
- **Pudeur + style/modernité comme langage de catégorie : partiellement soutenu**, mais non différenciant à lui seul.
- **Haut de gamme comme axe SEO central : non soutenu.** Le modificateur existe ponctuellement dans des sous-requêtes, mais `mode islamique haut de gamme` est `NA` dans le bulk.
- **Discrimination ou visibilité sociale comme angle SEO prouvé : non établi.** Une convergence avec avis, entretiens ou comportements serait nécessaire.

Le registre complet figure dans `hypothesis-tests.md`.

## 8. Ismcouture dans Haloscan

L’overview du domaine n’a renvoyé ni meilleur mot-clé, ni meilleure page, ni concurrent. Cela signifie uniquement qu’aucun résultat domaine n’a été observé dans Haloscan pendant ce run. Cela ne prouve ni absence d’indexation Google, ni absence de trafic, ni dysfonctionnement du site.

## 9. Conclusion de porte 2

La demande française permet de défendre six clusters d’intention/produit. Elle ne permet pas encore de défendre neuf segments psychologiques uniques. La porte 3 devra tester jusqu’à neuf combinaisons de situation et niveau de conscience, mais fusionner ou rejeter tout candidat sans différence observable.

La recommandation actuelle est de passer à la matrice des segments candidats en utilisant les six clusters comme base, tout en maintenant les croyances intérieures/extérieures au statut `HYPOTHESE` tant qu’elles ne sont pas corroborées par une voix client.

## 10. Décision demandée

- `APPROUVER` la porte 2 et ouvrir la construction des segments/secrets candidats ;
- `MODIFIER` les graines, clusters ou limites avant la porte 3 ;
- `REJETER` cette analyse et demander une nouvelle collecte.
