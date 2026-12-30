# SPDX-License-Identifier: GPL-3.0-or-later
"""En-tête et pied de page communs à l'accueil et à la documentation."""
import html

DEPOT = "https://github.com/prohand/mirador-stack"
URL = "https://prohand.github.io/mirador-stack.github.io/"  # adresse publique du site


def partage(langue, titre, description, chemin):
    """Aperçu du lien (messageries, réseaux sociaux) et adresse officielle de
    la page. chemin : depuis la racine du site."""
    ti, de = html.escape(titre, quote=True), html.escape(description, quote=True)
    image = "og.png" if langue == "en" else "og-fr.png"
    return f"""<link rel="canonical" href="{URL}{chemin}">
<meta property="og:title" content="{ti}">
<meta property="og:description" content="{de}">
<meta property="og:type" content="website">
<meta property="og:url" content="{URL}{chemin}">
<meta property="og:locale" content="{'en_US' if langue == 'en' else 'fr_FR'}">
<meta property="og:image" content="{URL}assets/img/{image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">"""


def jumelles(en, fr):
    """La même page dans chaque langue, pour les moteurs de recherche."""
    return (f'<link rel="alternate" hreflang="en" href="{URL}{en}">\n'
            f'<link rel="alternate" hreflang="fr" href="{URL}{fr}">')

GITHUB_SVG = ('<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 '
              '2.29 6.53 5.47 7.59.4.07.55-.17.55-.38v-1.33c-2.23.48-2.7-1.07-2.7-1.07-.36-.92-.89-1.17-.89-1.17-.73-.5'
              '.05-.49.05-.49.81.06 1.23.83 1.23.83.72 1.23 1.88.87 2.34.67.07-.52.28-.87.51-1.07-1.78-.2-3.65-.89-3.65-'
              '3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.6 7.6 0 0 1 4 0c1.53-1.04 2.2-.82 '
              '2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48v2.2c0 '
              '.21.15.46.55.38A8 8 0 0 0 16 8c0-4.42-3.58-8-8-8z"/></svg>')

MOTS = {
    "en": {
        "fonctions": "Features", "installer": "Install", "docs": "Documentation", "menu": "Main", "menu_court": "Menu",
        "chercher": "Search the documentation", "rien": "Nothing found. Try a shorter word.",
        "slogan": "Monitoring for your Linux, Windows and FreeBSD machines, on your own server. Free software.",
        "produit": "Mirador", "documentation": "Documentation", "projet": "Project",
        "p_source": "Source code", "p_versions": "Releases", "p_nouveautes": "What's new", "p_licence": "Licence (GPL-3.0)", "p_tickets": "Report a problem",
        "mentions": "Free software under the GNU GPL v3 or later.",
        "sections": [("features", "Features"), ("agents", "Agents"), ("security", "Security"), ("sizing", "Sizing"), ("appearances", "Looks")],
        "guides": [("install", "Install the server"), ("add-a-machine", "Add a machine"), ("get-alerts", "Get the alerts"), ("web-interface", "Web interface")],
        "p_installer": "install", "nouveautes": "whats-new",
    },
    "fr": {
        "fonctions": "Fonctions", "installer": "Installer", "docs": "Documentation", "menu": "Menu principal", "menu_court": "Menu",
        "chercher": "Chercher dans la documentation", "rien": "Rien trouvé. Essayez un mot plus court.",
        "slogan": "La supervision de vos machines Linux, Windows et FreeBSD, sur votre propre serveur. Logiciel libre.",
        "produit": "Mirador", "documentation": "Documentation", "projet": "Projet",
        "p_source": "Code source", "p_versions": "Versions", "p_nouveautes": "Nouveautés", "p_licence": "Licence (GPL-3.0)", "p_tickets": "Signaler un problème",
        "mentions": "Logiciel libre sous licence GNU GPL v3 ou ultérieure.",
        "sections": [("fonctions", "Fonctions"), ("agents", "Agents"), ("securite", "Sécurité"), ("dimensionnement", "Dimensionnement"), ("apparences", "Apparences")],
        "guides": [("installer", "Installer le serveur"), ("ajouter-une-machine", "Ajouter une machine"), ("recevoir-les-alertes", "Recevoir les alertes"), ("interface-web", "Interface web")],
        "p_installer": "installer", "nouveautes": "nouveautes",
    },
}


def accueil(langue, racine):
    """Chemin de la page d'accueil dans la langue voulue."""
    return racine + ("" if langue == "en" else "fr/") or "./"


def docs(langue, racine):
    return racine + ("docs/" if langue == "en" else "fr/docs/")


def marque(langue, racine):
    return f'<a class="marque" href="{accueil(langue, racine)}"><img src="{racine}assets/icon.svg" alt="" width="28" height="28"><span>Mirador</span></a>'


def recherche(langue, racine, grande=False):
    """Champ de recherche de la documentation (assets/site.js). Caché sans script."""
    m = MOTS[langue]
    sorte = "grande" if grande else "entete"
    return (f'<div class="recherche{" grande" if grande else ""}" data-index="{racine}assets/recherche-{langue}.json" data-base="{docs(langue, racine)}" data-rien="{m["rien"]}" hidden>'
            f'<input type="search" id="q-{sorte}" role="combobox" aria-expanded="false" aria-controls="r-{sorte}" aria-autocomplete="list" autocomplete="off" '
            f'aria-label="{m["chercher"]}" placeholder="{m["chercher"]}"><kbd aria-hidden="true">/</kbd>'
            f'<div class="resultats" id="r-{sorte}" role="listbox" aria-label="{m["chercher"]}" hidden></div></div>')


def entete(langue, racine, lien_en, lien_fr, doc=False, nouveautes=False, chercher=False):
    """racine : chemin vers la racine du site (« », « ../ »…).
    lien_en / lien_fr : la même page dans chaque langue."""
    m = MOTS[langue]
    d = docs(langue, racine)
    ici = ' aria-current="page"'
    a = accueil(langue, racine) if doc else ""
    liens = (f'<a href="{a}#{m["sections"][0][0]}">{m["fonctions"]}</a>'
             f'<a href="{d}{m["p_installer"]}.html">{m["installer"]}</a>'
             f'<a href="{d}"{ici if doc and not nouveautes else ""}>{m["docs"]}</a>'
             f'<a href="{d}{m["nouveautes"]}.html"{ici if nouveautes else ""}>{m["p_nouveautes"]}</a>')
    return f"""<header class="entete">
  <div class="conteneur">
    {marque(langue, racine)}
    {recherche(langue, racine) if chercher else ""}
    <nav aria-label="{m['menu']}">{liens}</nav>
    <div class="droite">
      <div class="langues" role="group" aria-label="Language / Langue">
        <a href="{lien_en}" hreflang="en" lang="en"{' aria-current="true"' if langue == 'en' else ''}>EN</a>
        <a href="{lien_fr}" hreflang="fr" lang="fr"{' aria-current="true"' if langue == 'fr' else ''}>FR</a>
      </div>
      <a class="bouton-gh" href="{DEPOT}" aria-label="GitHub">{GITHUB_SVG}<span>GitHub</span></a>
      <details class="menu-tel"><summary>{m['menu_court']}</summary><nav aria-label="{m['menu']}">{liens}</nav></details>
    </div>
  </div>
</header>"""


# Langue selon le navigateur (quelques lignes de script, sans cookie).
# - Accueil anglais (racine du site) : on passe sur /fr/ si le visiteur a
#   choisi FR, ou, sans choix, si son navigateur préfère le français.
# - Un clic sur EN ou FR (assets/site.js) mémorise le choix (localStorage), qui l'emporte
#   ensuite sur la langue du navigateur.
CLE_LANGUE = "mirador-langue"
SCRIPT_REDIRECTION = ("<script>try{var c=localStorage.getItem('" + CLE_LANGUE + "'),"
                      "l=(navigator.languages&&navigator.languages[0])||navigator.language||'';"
                      "if(c?c==='fr':/^fr\\b/i.test(l))location.replace('fr/'+location.hash)}catch(e){}</script>")


def pied(langue, racine):
    m = MOTS[langue]
    d = docs(langue, racine)
    a = accueil(langue, racine)
    sections = "".join(f'<li><a href="{a}#{i}">{x}</a></li>' for i, x in m["sections"])
    guides = "".join(f'<li><a href="{d}{i}.html">{x}</a></li>' for i, x in m["guides"])
    return f"""<footer>
  <div class="conteneur">
    <div class="pied">
      <div>
        {marque(langue, racine)}
        <p>{m['slogan']}</p>
      </div>
      <div><h2>{m['produit']}</h2><ul>{sections}</ul></div>
      <div><h2>{m['documentation']}</h2><ul>{guides}</ul></div>
      <div>
        <h2>{m['projet']}</h2>
        <ul>
          <li><a href="{d}{m['nouveautes']}.html">{m['p_nouveautes']}</a></li>
          <li><a href="{DEPOT}">{m['p_source']}</a></li>
          <li><a href="{DEPOT}/releases">{m['p_versions']}</a></li>
          <li><a href="{DEPOT}/issues">{m['p_tickets']}</a></li>
          <li><a href="{DEPOT}/blob/main/LICENSE">{m['p_licence']}</a></li>
        </ul>
      </div>
    </div>
    <p class="mentions">{m['mentions']}</p>
  </div>
</footer>
<script src="{racine}assets/site.js" defer></script>"""
