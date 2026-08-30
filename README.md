# Ismcouture — prototype affilié

Ce dépôt contient le prototype du **futur site affilié**. `ismcouture.com` est le site du commerçant et demeure une destination externe : ce n'est pas le domaine à attribuer au prototype. Le domaine public affilié reste à choisir.

## Ouvrir les aperçus en local

### Dans GitHub Codespaces

Après fusion de la pull request dans `main`, synchroniser le Codespace avec **Source Control → … → Pull** ou exécuter :

```bash
git pull
```

Le Codespace doit alors contenir `package.json`. Au prochain redémarrage/rebuild du conteneur, l'aperçu démarre automatiquement et le port 4173 s'ouvre dans le navigateur.

Sans redémarrer le conteneur, utiliser **Terminal → Run Task… → Ouvrir l’aperçu Ismcouture**. La commande manuelle reste également disponible :

```bash
npm run preview
```

Le serveur écoute sur `0.0.0.0:4173`, ce qui le rend également transférable depuis l'onglet **Ports** d'un Codespace. Sur la machine qui exécute la commande, ouvrir :

- <http://localhost:4173/> — accueil ;
- <http://localhost:4173/mode-islamique-femme/> — univers femme ;
- <http://localhost:4173/abaya/> — abaya ;
- <http://localhost:4173/jilbab/> — jilbab ;
- <http://localhost:4173/khimar/> — khimar ;
- <http://localhost:4173/vetement-musulman-homme/> — univers homme ;
- <http://localhost:4173/qamis-homme/> — qamis ;
- <http://localhost:4173/djellaba-homme/> — djellaba.

Arrêter le serveur avec `Ctrl+C`.

> `localhost` désigne toujours la machine où le serveur tourne. Si le dépôt est ouvert dans GitHub Codespaces, rendre le port 4173 visible puis utiliser l'URL transférée proposée par Codespaces.

### Erreur `ENOENT package.json`

Cette erreur signifie que le Codespace se trouve sur une branche qui ne contient pas encore le prototype. Elle ne vient pas de `npm`. Vérifier :

```bash
git branch --show-current
test -f package.json && echo "prototype présent" || echo "prototype absent"
```

Si la branche affichée est `main` et que le fichier est absent, fusionner d'abord la pull request du prototype, puis lancer `git pull`. Réexécuter ensuite la tâche d'aperçu.

## Commandes

```bash
npm run build   # génère dist/
npm test        # exécute les tests
npm run preview # construit puis sert le prototype
```

Le déploiement Vercel configuré dans ce dépôt reste un aperçu de pull request. Il ne publie pas le prototype en production.
