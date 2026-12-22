#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Pages de documentation du site, tirées de docs/ du dépôt mirador-stack.

Usage : python3 outils/construire-docs.py CHEMIN/VERS/mirador-stack [--versions FICHIER.json]

Écrit aussi la page « Nouveautés » (fr/docs/nouveautes.html, docs/whats-new.html)
d'après les versions GitHub (outils/nouveautes.py) : lues sur l'API publique,
ou dans FICHIER.json (réponse de l'API déjà téléchargée). GitHub injoignable :
la page existante est gardée.

Écrit docs/*.html (anglais) et fr/docs/*.html (français). Seules les pages
pour les utilisateurs sont publiées (pas le cahier des charges, ni les guides
de migration propres à une installation). Les liens vers une page publiée
restent sur le site ; les autres liens relatifs vont au dépôt sur GitHub.

Dépendances : markdown-it-py et mdit-py-plugins (rendu CommonMark, comme
GitHub) : pip install markdown-it-py mdit-py-plugins
"""
import argparse
import html
import os
import posixpath
import re

from markdown_it import MarkdownIt
from mdit_py_plugins.anchors import anchors_plugin

import nouveautes
from commun import DEPOT, URL, entete, jumelles, partage, pied

# Pages publiées, dans l'ordre du menu : (français, anglais), chemins dans
# docs/, puis la description de l'index dans chaque langue.
PAGES = [
    ("demarrage-rapide.md", "en/quickstart.md",
     "Installer mirador-server avec Docker et HTTPS intégré, en dix minutes environ.",
     "Install mirador-server with Docker and built-in HTTPS, in about ten minutes."),
    ("agents.md", "en/agents.md",
     "Installer l'agent sous Linux, Windows et FreeBSD, une machine ou un parc entier (Ansible, GPO, Intune).",
     "Install the agent on Linux, Windows and FreeBSD, one machine or a whole fleet (Ansible, GPO, Intune)."),
    ("windows.md", "en/windows.md",
     "L'agent Windows : service, compte virtuel, paquet MSI, ce qui est mesuré.",
     "The Windows agent: service, virtual account, MSI package, what is measured."),
    ("freebsd.md", "en/freebsd.md",
     "L'agent FreeBSD : installation, service rc.d, ce qui est mesuré.",
     "The FreeBSD agent: installation, rc.d service, what is measured."),
    ("interface-web.md", "en/web-interface.md",
     "Tour de l'interface : vue d'ensemble, machines, alertes, logs, tableaux de bord, réglages.",
     "Tour of the interface: overview, machines, alerts, logs, dashboards, settings."),
    ("aide.md", "en/help.md",
     "L'aide détaillée derrière chaque lien « En savoir plus » de l'interface.",
     "The detailed help behind each \u201cLearn more\u201d link of the interface."),
    ("administration-serveur.md", "en/server-administration.md",
     "Commandes d'administration du serveur : comptes, jetons, clés, maintenance.",
     "Server administration commands: accounts, tokens, keys, maintenance."),
    ("sauvegarde-restauration.md", "en/backup-restore.md",
     "Sauvegardes automatiques chiffrées et restauration pas à pas.",
     "Automatic encrypted backups and step-by-step restore."),
    ("proxy-inverse.md", "en/reverse-proxy.md",
     "Placer mirador derrière Caddy, Traefik, nginx ou un autre proxy inverse.",
     "Put mirador behind Caddy, Traefik, nginx or another reverse proxy."),
    ("distribution.md", "en/distribution.md",
     "Version officielle signée par le projet, ou votre propre version signée avec votre clé.",
     "Official build signed by the project, or your own build signed with your key."),
    ("traduction.md", "en/translation.md",
     "Interface en français et en anglais : comment les textes sont traduits.",
     "French and English interface: how the texts are translated."),
]

# Page « Nouveautés » (hors docs/ du dépôt) : nom du fichier et description.
NOUVEAUTES = {
    "fr": ("nouveautes.html", "Ce qui change à chaque version publiée."),
    "en": ("whats-new.html", "What changes in each published release."),
}

TEXTES = {
    "fr": {
        "titre": "Documentation", "accueil": "Accueil", "autre": "English", "autre_code": "en",
        "intro": "Installer, utiliser et administrer mirador-stack. Ces pages sont aussi dans le dépôt, dossier docs/.",
        "source": "Source de cette page sur GitHub", "menu": "Pages de la documentation",
        "saut": "Aller au contenu", "fonctions": "Présentation", "depot": "Ces pages dans le dépôt GitHub",
        "sommaire": "Sur cette page",
    },
    "en": {
        "titre": "Documentation", "accueil": "Home", "autre": "Français", "autre_code": "fr",
        "intro": "Install, use and run mirador-stack. These pages are also in the repository, under docs/.",
        "source": "Source of this page on GitHub", "menu": "Documentation pages",
        "saut": "Skip to content", "fonctions": "Overview", "depot": "These pages in the GitHub repository",
        "sommaire": "On this page",
    },
}


def ancre(texte):
    """Ancre à la manière de GitHub : minuscules, ponctuation retirée,
    chaque espace devient un tiret (les accents restent)."""
    texte = texte.strip().lower()
    texte = re.sub(r"[^\w\- ]", "", texte)
    return texte.replace(" ", "-")


def moteur():
    md = MarkdownIt("commonmark", {"html": True, "linkify": False, "typographer": False})
    md.enable(["table", "strikethrough"])
    md.use(anchors_plugin, min_level=1, max_level=4, slug_func=ancre, permalinkSymbol="#")
    return md


def nom_html(chemin_doc):
    """docs/en/help.md → help.html ; docs/aide.md → aide.html."""
    return posixpath.splitext(posixpath.basename(chemin_doc))[0] + ".html"


def dossier_sortie(langue):
    return "docs" if langue == "en" else "fr/docs"


def premier_titre(texte):
    m = re.search(r"^# (.+)$", texte, re.M)
    return m.group(1).strip() if m else ""


def reecrire_liens(corps, chemin_doc, publiees, langue):
    """Liens relatifs : page publiée → page du site ; sinon → GitHub."""
    ici = posixpath.dirname("docs/" + chemin_doc)
    sortie = dossier_sortie(langue)

    def remplacer(m):
        attr, valeur = m.group(1), html.unescape(m.group(2))
        if re.match(r"^([a-z]+:|#|//)", valeur):
            return m.group(0)
        cible, _, frag = valeur.partition("#")
        chemin = posixpath.normpath(posixpath.join(ici, cible)) if cible else "docs/" + chemin_doc
        if chemin in publiees:
            l2, fichier = publiees[chemin]
            dest = posixpath.relpath(posixpath.join(dossier_sortie(l2), fichier), sortie)
        else:
            sorte = "tree" if not posixpath.splitext(chemin)[1] else "blob"
            if attr == "src":
                sorte = "raw"
            dest = f"{DEPOT}/{sorte}/main/{chemin}"
        if frag:
            dest += "#" + frag
        return f'{attr}="{html.escape(dest, quote=True)}"'

    return re.sub(r'\b(href|src)="([^"]*)"', remplacer, corps)


def titres_des_liens(corps, titres, sortie):
    """<a href="agents.html">../agents.md</a> → titre de la page visée."""
    def remplacer(m):
        fichier = posixpath.normpath(posixpath.join(sortie, m.group(1).split("#")[0]))
        return m.group(0).replace(">" + m.group(2) + "<", ">" + html.escape(titres.get(fichier, m.group(2))) + "<") if m.group(2).endswith(".md") else m.group(0)
    return re.sub(r'<a href="([^"]+)">([^<]+)</a>', remplacer, corps)


def sommaire(corps, langue):
    """Liens vers les titres h2 de la page (à partir de quatre) : à droite sur
    grand écran, dans un bloc replié sinon."""
    titres = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', corps, re.S)
    if len(titres) < 4:
        return "", ""
    nom = TEXTES[langue]["sommaire"]
    liens = "\n    ".join(f'<a href="#{i}">{re.sub("<[^>]+>", "", x)}</a>' for i, x in titres)
    return (f'<nav class="sommaire" aria-label="{nom}">\n    <p class="doc-titre-page">{nom}</p>\n    {liens}\n  </nav>',
            f'<details class="sommaire-repli"><summary>{nom}</summary><nav aria-label="{nom}">{liens}</nav></details>')


def gabarit(langue, titre, description, menu, corps, autre_lien, racine, source, ici="./", nouveautes=False):
    t = TEXTES[langue]
    a_droite, replie = sommaire(corps, langue)
    chemin = posixpath.normpath(posixpath.join(dossier_sortie(langue), ici)) + ("/" if ici == "./" else "")
    autre = posixpath.normpath(posixpath.join(dossier_sortie(langue), autre_lien)) + ("/" if autre_lien.endswith("/") else "")
    lien_en, lien_fr = (ici, autre_lien) if langue == "en" else (autre_lien, ici)
    return f"""<!DOCTYPE html>
<html lang="{langue}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titre)} — mirador-stack</title>
<meta name="description" content="{html.escape(description, quote=True)}">
{partage(langue, titre + " — mirador-stack", description, chemin)}
<meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#111827" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{racine}assets/icon.svg" type="image/svg+xml">
{jumelles(chemin, autre) if langue == "en" else jumelles(autre, chemin)}
<link rel="stylesheet" href="{racine}assets/style.css">
</head>
<body class="page-doc">
<a class="saut" href="#contenu">{t['saut']}</a>
{entete(langue, racine, lien_en, lien_fr, doc=True, nouveautes=nouveautes)}
<div class="conteneur doc">
  <nav class="doc-menu" aria-label="{t['menu']}">
    <a class="doc-menu-titre" href="./">{t['titre']}</a>
    {menu}
  </nav>
  <details class="doc-menu-tel"><summary>{t['menu']}</summary><nav aria-label="{t['menu']}">{menu}</nav></details>
  <div class="doc-centre">
  {replie}
  <main id="contenu" class="prose">
{corps}
    <p class="doc-source">{source}</p>
  </main>
  </div>
  {a_droite}
</div>
{pied(langue, racine)}
</body>
</html>
"""


def plan_du_site(site):
    """sitemap.xml : toutes les pages, sauf la page 404."""
    pages = []
    for dossier in ("", "docs", "fr", "fr/docs"):
        for nom in sorted(os.listdir(os.path.join(site, dossier))):
            if nom.endswith(".html") and nom != "404.html":
                pages.append(posixpath.join(dossier, "" if nom == "index.html" else nom))
    lignes = "\n".join(f"  <url><loc>{URL}{p}</loc></url>" for p in pages)
    with open(os.path.join(site, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                + lignes + "\n</urlset>\n")
    print(f"sitemap.xml ({len(pages)} pages)")


def main():
    arguments = argparse.ArgumentParser(usage=__doc__)
    arguments.add_argument("depot")
    arguments.add_argument("--versions", help="réponse de l'API GitHub des versions, déjà téléchargée")
    a = arguments.parse_args()
    depot = a.depot
    versions = nouveautes.lire(a.versions)
    textes_pr = nouveautes.textes_pr()
    site = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    md = moteur()

    # Chemin dans le dépôt → (langue, fichier html), et page jumelle.
    publiees, jumelle = {}, {}
    for fr, en, _, _ in PAGES:
        publiees["docs/" + fr] = ("fr", nom_html(fr))
        publiees["docs/" + en] = ("en", nom_html(en))
        jumelle[fr], jumelle[en] = en, fr

    textes = {}
    for fr, en, _, _ in PAGES:
        for p in (fr, en):
            with open(os.path.join(depot, "docs", p), encoding="utf-8") as f:
                textes[p] = f.read()

    # Fichier html → titre, pour les liens dont le texte est un nom de fichier.
    titres_html = {posixpath.join(dossier_sortie(publiees["docs/" + p][0]), nom_html(p)): premier_titre(t)
                   for p, t in textes.items()}
    for langue, rang in (("fr", 0), ("en", 1)):
        sortie = os.path.join(site, dossier_sortie(langue))
        os.makedirs(sortie, exist_ok=True)
        racine = "../" if langue == "en" else "../../"
        autre_dossier = posixpath.relpath(dossier_sortie(TEXTES[langue]["autre_code"]), dossier_sortie(langue))
        pages = [p[rang] for p in PAGES]
        description = {p[rang]: p[2 + rang] for p in PAGES}

        fichier_nouv, description_nouv = NOUVEAUTES[langue]
        titre_nouv = nouveautes.TEXTES[langue]["titre"]

        def menu(courante):
            lignes = []
            for p in pages:
                classe = ' aria-current="page"' if p == courante else ""
                lignes.append(f'<a href="{nom_html(p)}"{classe}>{html.escape(premier_titre(textes[p]))}</a>')
            classe = ' aria-current="page"' if courante == fichier_nouv else ""
            lignes.append(f'<a href="{fichier_nouv}"{classe}>{titre_nouv}</a>')
            return "\n    ".join(lignes)

        for p in pages:
            corps = md.render(textes[p])
            corps = reecrire_liens(corps, p, publiees, langue)
            corps = titres_des_liens(corps, titres_html, dossier_sortie(langue))
            autre = f"{autre_dossier}/{nom_html(jumelle[p])}"
            source = f'<a href="{DEPOT}/blob/main/docs/{p}">{TEXTES[langue]["source"]}</a>'
            page = gabarit(langue, premier_titre(textes[p]), description[p], menu(p), corps, autre, racine, source, nom_html(p))
            with open(os.path.join(sortie, nom_html(p)), "w", encoding="utf-8") as f:
                f.write(page)

        # Index : titre et premier paragraphe de chaque page.
        cartes = "\n".join(
            f'<a class="doc-carte" href="{nom_html(p)}"><strong>{html.escape(premier_titre(textes[p]))}</strong>'
            f'<span>{html.escape(description[p])}</span></a>'
            for p in pages
        ) + (f'\n<a class="doc-carte" href="{fichier_nouv}"><strong>{titre_nouv}</strong>'
             f'<span>{description_nouv}</span></a>')
        corps = (f'<h1>{TEXTES[langue]["titre"]}</h1>\n<p class="doux">{TEXTES[langue]["intro"]}</p>\n'
                 f'<div class="doc-cartes">\n{cartes}\n</div>')
        source = f'<a href="{DEPOT}/tree/main/docs{"/en" if langue == "en" else ""}">{TEXTES[langue]["depot"]}</a>'
        page = gabarit(langue, TEXTES[langue]["titre"], TEXTES[langue]["intro"], menu(None), corps, f"{autre_dossier}/", racine, source)
        with open(os.path.join(sortie, "index.html"), "w", encoding="utf-8") as f:
            f.write(page)
        print(f"{langue} : {len(pages)} pages + index → {dossier_sortie(langue)}/")

        # Nouveautés (versions GitHub).
        if versions is not None:
            autre = f"{autre_dossier}/{NOUVEAUTES[TEXTES[langue]['autre_code']][0]}"
            source = f'<a href="{DEPOT}/releases">{nouveautes.TEXTES[langue]["toutes"]}</a>'
            page = gabarit(langue, titre_nouv, description_nouv, menu(fichier_nouv), nouveautes.corps(versions, langue, textes_pr),
                           autre, racine, source, fichier_nouv, nouveautes=True)
            with open(os.path.join(sortie, fichier_nouv), "w", encoding="utf-8") as f:
                f.write(page)
            print(f"{langue} : {fichier_nouv} ({len(versions)} versions)")
    plan_du_site(site)


if __name__ == "__main__":
    main()
