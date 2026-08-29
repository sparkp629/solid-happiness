# Qualification initiale des fichiers `uploads/` — Porte 1

Date d’examen : 2026-08-29 UTC

## Portée

L’inventaire automatique contient 101 fichiers : 100 images JPEG et 1 PDF. Chaque fichier possède un chemin, une taille et un SHA-256 dans `upload-inventory.csv`. Aucun fichier n’est automatiquement accepté comme preuve.

Statuts par défaut :

- droits : `INFORMATION_MANQUANTE` ;
- consentement : `INFORMATION_MANQUANTE` ;
- preuve : `NON_QUALIFIEE` ;
- portée : `A_CONFIRMER`.

## Examen visuel de la planche-contact des 100 JPEG

Les numéros ci-dessous correspondent à `/tmp/uploads-index.txt` et servent uniquement d’index de travail.

- 001–008 : principalement textes/captures longues, avec au moins une photo de vêtement portée. Texte trop petit sur la planche pour être cité.
- 009–020 : captures de publications ou pages sociales mêlant vêtements portés, textes et interfaces sombres. Usage possible : repérer des produits, comptes ou formulations, sous réserve de lecture individuelle et d’identification de la source.
- 021–044 : majorité de photos/vidéos verticales de vêtements et tenues, entrecoupées de captures textuelles. Usage possible : inventaire visuel de produits ou de concurrents ; insuffisant pour prouver matière, qualité, prix, ventes ou propriété.
- 045–060 : captures textuelles et quelques visuels de vêtements/accessoires. La planche ne permet pas d’attribuer de façon fiable les affirmations à Ismcouture.
- 061–075 : nombreuses captures portant visiblement le titre « AVIS », plus quelques visuels. Elles sont des témoignages candidats uniquement : identité de la plateforme, auteur, date, achat vérifié, autorisation et intégrité doivent être contrôlés avant usage.
- 076–085 : captures de conversations ou de formulaires/documents clairs. Elles peuvent contenir des informations commerçant, mais exigent lecture individuelle, minimisation des données personnelles et confirmation par le commerçant.
- 086–100 : captures de pages web, interfaces, produits et conversations. Elles peuvent aider à identifier des URLs, produits ou parcours, mais la planche-contact ne permet pas une transcription fiable.

Aucun nom de marque ou URL n’est retenu à partir de la seule planche-contact : le texte affiché est trop petit pour une attribution sûre.

## PDF

`uploads/bitcoin.pdf` est le livre blanc « Bitcoin: A Peer-to-Peer Electronic Cash System ». Aucun lien avec la vérité commerciale d’Ismcouture n’est établi ; statut recommandé : `HORS_PERIMETRE`, à confirmer avant déplacement ou suppression. Le fichier utilisateur reste intact.

## Conditions minimales pour transformer un upload en preuve

1. identifier la source exacte et la personne ou organisation propriétaire ;
2. dater le contenu et conserver l’original ;
3. vérifier les droits de réutilisation et le consentement lorsque des personnes ou messages privés apparaissent ;
4. préciser le claim exact que le fichier soutient et ses limites ;
5. obtenir la confirmation du commerçant lorsque le contenu concerne son catalogue, ses ventes, ses prix, ses délais ou ses politiques ;
6. ne jamais déduire d’une photo seule la matière, la finition, le niveau de gamme ou la satisfaction client.
