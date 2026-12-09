# Site de présentation de mirador-stack

Site statique (HTML + CSS, aucun script, aucune ressource externe) publié par
GitHub Pages.

- `index.html` : page en anglais ;
- `fr/index.html` : page en français ;
- `assets/style.css` : styles (thème clair et sombre selon l'appareil) ;
- `assets/fonts/` : police Inter (licence SIL OFL, voir `LICENCE-Inter-OFL.txt`) ;
- `assets/img/en/`, `assets/img/fr/` : captures de l'interface (WebP),
  prises sur une démo locale (4 conteneurs, données factices, jeton masqué) ;
- `assets/img/og.png` : image d'aperçu pour les réseaux sociaux ;
- `docs/` (anglais) et `fr/docs/` (français) : la documentation, **générée**
  depuis `docs/` du dépôt mirador-stack (ne pas modifier à la main).

## Mettre à jour la documentation

Après un changement dans `docs/` de mirador-stack :

```bash
pip install markdown-it-py mdit-py-plugins
python3 outils/construire-docs.py ../mirador-stack
```

Pages publiées et ordre du menu : liste `PAGES` en tête du script. Les
guides propres à une installation (migration, Olvid, Pangolin) et le cahier
des charges restent seulement dans le dépôt : leurs liens mènent à GitHub.

## Publier

Settings › Pages › Source : *Deploy from a branch*, branche `main`, dossier `/`.
Adresse : `https://prohand.github.io/mirador-stack.github.io/`.

## Voir en local

```bash
python3 -m http.server 8000   # puis http://localhost:8000
```

## Mettre à jour les captures

Mêmes pages, en 1440 × 900, langue de l'interface en anglais puis en français :
vue d'ensemble, page d'une machine, logs, alertes, tableau « Serveurs Linux »,
Machines › Ajouter (jeton de déploiement, bloc MSI ouvert). Masquer tout jeton
avant la capture.

Licence : GPL-3.0-or-later, comme mirador-stack.
