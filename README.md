# Site de présentation de mirador-stack

Site statique (HTML + CSS, aucune ressource externe) publié par
GitHub Pages. Un seul petit script (`outils/commun.py`) : l'accueil anglais
renvoie vers `/fr/` si le navigateur préfère le français ; un clic sur EN ou
FR mémorise le choix (localStorage, aucun cookie).

- `index.html` (anglais) et `fr/index.html` (français) : page d'accueil,
  **générée** par `outils/construire-accueil.py` (textes dans `T["en"]` et `T["fr"]`) ;
- `outils/commun.py` : en-tête, pied de page et libellés partagés par les deux scripts ;
- `outils/scene.py` : l'image de l'accueil (le mirador et sa vallée), dessinée en
  SVG dans la page ; ses couleurs, jour et nuit, sont les variables `--s-*` de
  `assets/style.css` ;
- `assets/style.css` : styles (clair ou sombre selon l'appareil) ;
- `assets/fonts/` : Marcellus pour les titres, Inter pour le texte (licences SIL
  OFL, voir `LICENCE-*.txt`) ;
- `assets/img/en/`, `assets/img/fr/` : captures de l'interface (WebP),
  prises sur une démo locale (4 conteneurs, données factices, jeton masqué) ;
  `nom.webp` le jour, `nom-nuit.webp` en mode sombre ; `theme-…-jour` et
  `theme-…-nuit` pour les huit apparences ;
- `assets/img/og.png`, `og-fr.png` : image d'aperçu des liens partagés ;
- `404.html` (page introuvable) et `sitemap.xml` (plan du site) : générés eux aussi ;
- `docs/` (anglais) et `fr/docs/` (français) : la documentation, **générée**
  depuis `docs/` du dépôt mirador-stack (ne pas modifier à la main).

## Modifier l'accueil

Changer les textes dans `outils/construire-accueil.py` (anglais et français
côte à côte), puis :

```bash
cd outils && python3 construire-accueil.py
```

## Mettre à jour la documentation

Après un changement dans `docs/` de mirador-stack :

```bash
pip install markdown-it-py mdit-py-plugins
python3 outils/construire-docs.py ../mirador-stack
```

Le même script refait la page **Nouveautés** (`fr/docs/nouveautes.html`,
`docs/whats-new.html`) d'après les versions publiées sur GitHub (API
publique, sans compte ; `GITHUB_TOKEN` facultatif ; `--versions fichier.json`
pour une réponse déjà téléchargée). GitHub injoignable : la page existante
est gardée. Les textes de chaque pull request, en français et en anglais,
sont dans `outils/nouveautes.json` : une phrase, ou un titre et des points
(`{"titre": "…", "points": ["…"]}`) (sans entrée : titre de la PR, en
français ; `null` : ligne cachée). Après une nouvelle version : ajouter sa
PR dans ce fichier, puis relancer le script. Une PR absente des notes
GitHub d'une version (version ratée entre deux, comme la 0.7.6) s'ajoute
dans `_ajouts` (`{"v0.7.7": ["154"]}`).

Un point peut mener à la page Aide : `{"texte": "…", "aide": "disques"}` (ancre
de la page). `_versions` ajoute à une version un résumé, ce qu'il faut mettre
à jour (`maj`) et des captures (`assets/img/<langue>/<image>.webp` et
`-nuit.webp`, 1000 × 667, prises sans le menu).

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

Mêmes pages, en 1440 × 900 (image × 1,5), langue de l'interface en anglais puis
en français : vue d'ensemble, page d'une machine, logs, alertes, tableau
« Serveurs Linux », Schéma réseau, Trafic web (onglet Trafic en direct,
graphique plein après 60 s ; onglet Requêtes HTTP), Cybersécurité (À traiter,
Attaques, Attaques en direct avec les adresses masquées, Machines, bilan d'une
machine, Chronologie), Messagerie,
CrowdSec (vue d'ensemble sur 7 jours, Bannissements, Alertes, Mesures), Domaines,
Sauvegardes, Conteneurs, Flux bloqués, fiche d'une alerte,
fiche d'une adresse IP, Machines (filtre Problèmes). Attendre 15 minutes après le
lancement de la démo : avant, presque aucune alerte n'a sonné. Sur téléphone
(390 × 844, image × 2, fichiers `phone-*.webp`) : vue d'ensemble et Sondes.
Barre « Mode administration » et « Mode ombre » masquée, aucun jeton visible.

La démo se lance depuis mirador-stack (`TestDemoInterface`, variable
`DEMO_INTERFACE`) ; `DEMO_TRAFIC_WEB=1` ajoute trois serveurs web et des
requêtes inventées, pour les deux captures du trafic web.
