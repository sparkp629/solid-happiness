# Recap.md — Projet Ismcouture

Statut : `BUILD_APERCU_AUTORISE — PRODUCTION_NON_ORDONNEE`
Marché : France / francophone
Domaine commerçant : `ismcouture.com`
Domaine du site affilié : `A_CHOISIR`
Run SEO : `fr-pilot-20260829T1637Z`

## 1. Décision générale

Le projet doit utiliser **un seul site affilié**, organisé autour de pages distinctes. Son domaine reste à choisir. `ismcouture.com` appartient au commerçant : il peut être la destination des liens affiliés, mais ne doit pas être présenté comme le domaine du prototype. Les différences d'intention et de famille de produits se traitent par les pages et le maillage interne, pas par plusieurs domaines affiliés.

L’analyse a testé neuf segments/secrets candidats. Elle en retient sept, en rejette un et en fusionne un. Les croyances intérieures restent des hypothèses, car le SEO ne prouve pas la psychologie profonde d’un client.

Aucun déploiement, changement du site existant ou mise en production n’est autorisé sans un ordre humain explicite ultérieur.

## 2. Résultats SEO structurants

Mesures principales Haloscan :

| Requête | Volume SEO | CPC | Concurrence |
|---|---:|---:|---:|
| abaya | 27 600 | 0,42 | 1 |
| djellaba homme | 3 500 | 0,35 | 1 |
| jilbab | 2 600 | 0,34 | 0,98 |
| khimar | 1 700 | 0,40 | 1 |
| qamis | 1 000 | 0,79 | 1 |
| mode islamique | 70 | 0,42 | 0,99 |

Les formulations `vêtement musulman`, `vêtement pudique femme`, `cape femme musulmane`, `veste homme musulman` et `mode islamique haut de gamme` ont reçu `NA` dans le bulk. Elles ne deviennent donc pas des axes SEO principaux.

Six clusters sont défendables :

1. mode musulmane/modeste femme ;
2. abaya ;
3. jilbab ;
4. khimar ;
5. qamis homme ;
6. djellaba homme.

Les requêtes `mode islamique`, `tenue musulmane` et `vêtement femme voilée` partagent fortement leurs SERP et doivent alimenter un même pilier. Abaya, jilbab, khimar, qamis et djellaba ont des intentions assez distinctes pour disposer de pages séparées.

## 3. Nombre de sites et de pages

### Recommandation

- **Sites : 1**
- **Pages principales : 8**
- **Piliers d’orientation : 2**
- **Pages catégories : 5**
- **Accueil : 1**

### Arborescence

- `/`
  - `/mode-islamique-femme/`
    - `/abaya/`
    - `/jilbab/`
    - `/khimar/`
  - `/vetement-musulman-homme/`
    - `/qamis-homme/`
    - `/djellaba-homme/`

Les URLs existantes de WooCommerce doivent être cartographiées avant toute implémentation. Il faudra décider, URL par URL, entre enrichissement d’une catégorie existante, landing complémentaire, canonical ou redirection. Aucune URL existante ne doit être supprimée automatiquement.

## 4. Fonction et idée générale de chaque page

Chaque idée ci-dessous est inférieure à 500 caractères.

### HOME — `/`

Orienter immédiatement vers l’univers Femme, Homme ou les guides. La page ne promet ni luxe, ni résultat, ni conformité : elle réduit la friction de navigation et conduit vers une intention unique.

### PILLAR-F — `/mode-islamique-femme/`

Expliquer les différences utiles entre abaya, jilbab et khimar selon le type de pièce, la configuration et l’usage. Le lecteur comprend les catégories avant d’ouvrir une page produit.

### CAT-ABAYA — `/abaya/`

Répondre à l’intention mixte définition et achat autour de l’abaya. Présenter les critères de coupe, mesures, matière, entretien et usage, puis les modèles uniquement quand chaque donnée produit est vérifiée.

### CAT-JILBAB — `/jilbab/`

Comparer les jilbabs par nombre de pièces, coupe, matière, mesures et entretien. Transformer les variantes observées dans la recherche en critères vérifiables avant l’accès aux modèles.

### CAT-KHIMAR — `/khimar/`

Comparer les khimars par nombre de voiles, longueur, maintien, matière et entretien. Écarter les adjectifs vagues et relier chaque différence à une caractéristique produit réelle.

### PILLAR-H — `/vetement-musulman-homme/`

Distinguer qamis et djellaba homme par famille, coupe, usage et saison. La page oriente vers deux catégories séparées sans mélanger leurs intentions ni présenter une conformité religieuse non validée.

### CAT-QAMIS — `/qamis-homme/`

Répondre à l’intention mixte définition et achat du qamis. Expliquer brièvement la catégorie, puis comparer coupe, longueur, mesures, matière et usages documentés.

### CAT-DJELLABA — `/djellaba-homme/`

Répondre à l’intention transactionnelle djellaba homme. Permettre le filtrage par coupe, matière, épaisseur, détails et usage, sans vocabulaire luxe ni rareté non prouvés.

## 5. Segments et secrets candidats

| ID | État | Problème | Croyance intérieure — hypothèse | Contexte extérieur | Véhicule |
|---|---|---|---|---|---|
| PA-1 | Retenu | Catégories féminines difficiles à distinguer | « Je dois peut-être choisir entre couverture et allure actuelle. » | SERP mêlant inspiration, boutiques et catégories | Guide de choix par usage et type de pièce |
| PA-2 | Retenu | Variantes de pièces, voiles et coupes difficiles à traduire en usage | « Je ne sais pas reconnaître la configuration adaptée. » | Variantes mesurées : 1/2 pièces, 2/3 voiles, court, matière, couleur | Comparateur pédagogique de caractéristiques |
| PA-3 | Rejeté | Discrimination ou visibilité supposée dominante | « Ma tenue détermine la réaction d’autrui. » | Aucun cluster SEO ne prouve cet angle | Aucun véhicule commercial admis |
| SA-1 | Retenu | Comparer abaya, jilbab et khimar | « Les catégories se ressemblent trop pour choisir. » | SERP distinctes avec chevauchement partiel | Comparatif factuel des trois familles |
| SA-2 | Retenu | Comparer qamis et djellaba | « Une même tenue ne convient pas à tous mes contextes. » | SERP masculines distinctes | Guide par usage, coupe et saison |
| SA-3 | Fusionné | Vérifier si premium/luxe correspond à des différences réelles | « Le mot premium ne garantit pas la qualité. » | Axe générique haut de gamme non soutenu | Preuves intégrées dans chaque catégorie |
| PR-1 | Retenu | Choisir une abaya précise | « Une photo ne suffit pas à sécuriser mon choix. » | SERP mixte définition et boutiques | Page abaya avec critères et catalogue documenté |
| PR-2 | Retenu | Choisir un jilbab ou khimar précis | « La configuration change l’usage réel. » | Nombreuses variantes de pièces, voiles, longueurs et matières | Deux catégories et comparateurs séparés |
| PR-3 | Retenu | Choisir un qamis ou une djellaba | « Je dois voir les détails de coupe avant de décider. » | SERP transactionnelles spécialisées | Deux pages homme reliées par un guide |

Résultat : **sept candidats exploitables**, dont trois Product Aware définis mais commercialement bloqués tant que les données produit manquent.

## 6. Micro-parties retenues

Les trames utilisent uniquement les micro-parties suivantes selon la page :

- `1.3` : connexion et orientation ;
- `2.2` : question de diagnostic non culpabilisante ;
- `5.1` : promesse pédagogique proportionnée ;
- `9.1` : problème concret ;
- `10.1` : prise de conscience sur les critères ;
- `11.1` : chemin de choix ;
- `18.1` : bénéfices pratiques ;
- `24.1` : transition transparente vers la catégorie ;
- `25.1` : valeur factuelle ;
- `32.1` : CTA et prochaine étape explicites.

### Micro-parties supprimées

- `5.2` : fausse urgence ;
- `13`, `14`, `15` : conspiration, mensonge et ennemi commun ;
- `16`, `17` : croissance rapide et études de cas non vérifiées ;
- `23` : preuve sociale non qualifiée ;
- `26`, `27`, `28` : faux prix, comparaison de valeur et vrai prix sans données ;
- `29` : garantie inconnue ;
- `30` : rareté sans stock ni date ;
- `33` : ABL trop pressant ;
- `34` : rappel d’une offre non validée.

### Micro-parties conditionnelles écartées

- `4` : déculpabilisation sans mécanisme démontré ;
- `6–8` : histoire ou drame non vérifié ;
- `12` : premier signe sans démonstration produit ;
- `19` : introduction d’offre sans offre documentée ;
- `31` : projection remplacée par une formulation permissive et factuelle.

## 7. Techniques persuasives

### Retenues

1. **Segment-Specific Copy** : langage distinct selon l’intention et le niveau de conscience.
2. **Reframing** : transformer la difficulté en manque de critères comparables, sans accuser le lecteur.
3. **Micro-Commitments** : choisir un univers, comparer, puis ouvrir une catégorie.
4. **Future Pacing permissif** : décrire ce que le lecteur pourra comparer, sans garantir un résultat ni un ressenti.

### Écartées

- porte-au-nez ;
- preuve sociale non qualifiée ;
- autorité non vérifiée ;
- transformation identitaire ;
- agitation forte ;
- commandes implicites ;
- risk reversal ;
- rareté ;
- effet de possession commercial.

Risques principaux : inventer une croyance intime, transformer une hypothèse en fait, employer un adjectif produit non prouvé ou faire croire qu’un vêtement garantit la réaction d’autrui.

## 8. Offre, CTA et urgence

### Offre actuelle utilisable

Aucune offre commerciale nouvelle n’est validée. Le seul véhicule immédiatement admissible est un **guide d’orientation gratuit intégré aux pages**, sans formulaire obligatoire. Les captures WhatsApp ajoutent des déclarations commerçant sur le haut de gamme et une fourchette exploratoire de 100 à 500 € ; elles justifient une recherche de disposition à payer, pas un changement de prix public.

### CTA

- Accueil : choisir Femme, Homme ou Guides.
- Pilier Femme : comparer abaya, jilbab et khimar.
- Pilier Homme : comparer qamis et djellaba.
- Catégories : voir les modèles documentés, uniquement lorsque les données réelles sont disponibles.

### Formulaires

- Navigation par choix : autorisée, sans données personnelles.
- Newsletter : deux CTA sont prévus à l'A/B test (« recevoir le guide de choix » / « être informé de la prochaine collection »), mais restent désactivés jusqu’à définition de la finalité, du double opt-in, de la fréquence et du consentement.
- Réservation saisonnière : test d'intérêt uniquement après confirmation du calendrier et de la capacité ; aucune réservation implicite.
- Quiz de qualification : désactivé.
- Chronomètre : interdit.

### Urgence

Aucune urgence n’est autorisée. Aucun compte à rebours, stock limité, date de livraison, fenêtre saisonnière ou capacité ne doit être affiché sans source opérationnelle vérifiable.

## 9. Analytics recommandé

Événements minimaux :

- `view_page` ;
- `select_universe` ;
- `open_comparison` ;
- `select_category` ;
- `view_product`, seulement pour un produit réel ;
- `add_to_cart` et `purchase`, via les événements e-commerce réels ;
- événements formulaire uniquement si un formulaire conforme est activé.

Ne jamais envoyer de réponse libre, donnée religieuse, origine, opinion, santé ou difficulté intime dans les événements analytics.

## 10. Textes de travail

Huit corps de pages et huit jeux de titres ont été produits dans `artifacts/07-working-copy/`. Ils sont tous marqués `TEXTE DE TRAVAIL NON PUBLIABLE`.

Les titres ont été écrits après les corps et n’utilisent ni danger artificiel, ni chiffre non prouvé, ni délai, ni antagoniste humain.

Les pages catégories comportent des placeholders bloquants explicites pour : catalogue, prix, stocks, matières, mesures, photos, livraison, retours et garanties.

## 11. Bloqueurs avant production

| ID | Bloqueur | Conséquence |
|---|---|---|
| B-FACT-001 | Catalogue, matières, tailles, prix, stocks et preuves absents | Interdit les pages produit finales et les claims |
| B-REL-001 | Sources religieuses autorisées et validation indépendante absentes | Interdit les claims de conformité religieuse |
| B-OPS-001 | Capacité, délais, livraison, SAV et garantie inconnus | Interdit urgence, promesse de livraison et garantie |
| B-TECH-001 | Mapping URL, implémentation, preview et tests absents | Interdit la mise en production |
| B-RIGHTS-001 | Droits et consentements des uploads non qualifiés | Interdit avis, captures et preuve sociale |

Aucun risque n’est accepté silencieusement.

## 12. Hypothèses faibles ou rejetées

- L’identité intégrée comme besoin profond : hypothèse non prouvée par le SEO.
- La visibilité maîtrisée comme promesse : hypothèse à corroborer par voix client.
- Les discriminations comme angle commercial : non établi et écarté.
- Le haut de gamme comme positionnement central : non soutenu par la requête générique et impossible à publier sans preuve.
- Neuf segments uniques : non établi ; sept candidats seulement sont exploitables.
- Témoignages privés : non utilisables tant que provenance, intégrité, consentement et portée ne sont pas qualifiés.

## 13. Livrables produits

- Porte 0 : inventaire, alias, conflits, risques et numérotation.
- Porte 1 : modèles commerçant, registre de claims et inventaire des uploads.
- Porte 2 : rapport SEO, mots-clés, questions, SERP, chevauchements et clusters.
- Porte 3 : matrice des neuf candidats et décisions de rejet/fusion.
- Porte 4 : décision d’un site, huit pages, arborescence et maillage.
- Porte 5 : huit briefs éditoriaux et matrice de cohérence.
- Porte 6 : sélections de micro-parties, trames, transitions et exclusions.
- Porte 7 : huit textes de travail, titres, claims et techniques.
- Porte 8 : funnel, formulaires, branches, analytics, confidentialité et urgence.
- Porte 9 : sept revues et cinq bloqueurs remontés.

## 14. État final

Le travail d’analyse, de segmentation, d’architecture, de brief, de sélection persuasive, de rédaction de travail, de funnel et de revue est terminé dans le périmètre permis par les données disponibles.

**Production : `NON_AUTORISEE`**

## 15. Complément — positionnement, prix et A/B tests

### Qualification des nouvelles captures

Les captures `IMG_20260828_202643.jpg`, `IMG_20260828_202729.jpg` et `IMG_20260828_202956.jpg` documentent des **déclarations du commerçant** : importance perçue du standing, valeur supposée supérieure, fourchette exploratoire de 100 à 500 € pour certaines pièces et hausse distincte de 3 à 4 % encore travaillée. Elles ne prouvent ni les ventes, ni la disposition à payer, ni une préférence générale des clients aisés. Leur contenu privé ne peut pas servir de témoignage public sans droits et consentement.

### Décision de test

Neuf expériences sont définies dans `artifacts/08-funnel/experimentation-plan.csv` : angle prestige, orientation budget, deux CTA newsletter, intérêt pour la réservation saisonnière, disposition à payer, paiement fractionné, récit fondateur, DA et niveau de langage. Le protocole complet figure dans `artifacts/08-funnel/experimentation-strategy.md`.

Les variantes restent sur **un seul futur domaine affilié**, encore à choisir. Elles peuvent utiliser des landings et des DA différentes, mais pas des sites autonomes à ce stade. Chaque test change une variable principale, fixe à l'avance métrique et garde-fou, et segmente selon une intention ou un budget volontairement déclaré — jamais selon une classe sociale inférée. Le mot « prolétaire » n'est pas utilisé dans les contenus clients.

### Blocages spécifiques

- aucun prix de 100 à 500 € ne peut être affiché avant validation catalogue, marge et commerçant ;
- aucune newsletter sans consentement traçable et désinscription ;
- aucune « prochaine collection » sans plan de collection réel ;
- aucun paiement fractionné sans prestataire et conditions ;
- aucun claim luxe, premium, qualité constante ou conformité religieuse sans preuve correspondante.

La production ne pourra commencer qu’après un ordre humain explicite ultérieur. Cet ordre devra désigner le périmètre concerné et ne supprimera pas automatiquement les bloqueurs factuels, religieux, opérationnels, juridiques ou techniques listés ci-dessus.

## 16. Build d'aperçu autorisé

Le commanditaire a autorisé le 2026-08-29 la construction du site et son exposition en **preview Vercel avant production**. Le prototype statique couvre les huit routes décidées, signale son état de préproduction et n'active ni catalogue, ni commande, ni collecte newsletter.

Le workflow `.github/workflows/vercel-preview.yml` construit, teste et déploie exclusivement vers l'environnement Vercel `preview`, puis publie l'URL dans la pull request. Il n'emploie jamais l'option `--prod`. Les secrets restent lus par GitHub Actions et ne sont ni affichés ni enregistrés dans le dépôt.

Avant l'URL Vercel, les huit aperçus sont consultables avec `npm run preview` sur `http://localhost:4173`. Ces URLs locales sont des aperçus techniques, pas le domaine public final.

**Build : `AUTORISE` — Preview : `AUTORISEE` — Production : `NON_AUTORISEE`**
