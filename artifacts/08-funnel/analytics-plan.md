# Plan analytics

Événements minimaux :

- `view_page` : page_id, template, referrer_group ;
- `select_universe` : femme/homme/guide ;
- `open_comparison` : comparison_id ;
- `select_category` : category_id, source_page ;
- `view_product` : uniquement quand un produit réel existe ;
- `add_to_cart` et `purchase` : événements e-commerce existants, jamais simulés ;
- `form_start`, `form_submit`, `form_error` : uniquement si un formulaire autorisé est activé.

Ne pas envoyer de réponse libre, donnée religieuse, message privé ou information sensible dans les événements. Définir consentement, durée de conservation et outil avant implémentation.
