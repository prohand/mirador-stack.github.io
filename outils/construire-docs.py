#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Pages de documentation du site, tirées de docs/ du dépôt mirador-stack.

Usage : python3 outils/construire-docs.py CHEMIN/VERS/mirador-stack [--versions FICHIER.json]

Écrit aussi la page « Nouveautés » (fr/docs/nouveautes.html, docs/whats-new.html)
d'après les versions GitHub (outils/nouveautes.py) : lues sur l'API publique,
ou dans FICHIER.json (réponse de l'API déjà téléchargée). GitHub injoignable :
la page existante est gardée.

Écrit aussi les guides illustrés (guides/, outils/guides.py), l'entrée de la
documentation et l'index de la recherche (assets/recherche-<langue>.json).

Écrit docs/*.html (anglais) et fr/docs/*.html (français). Seules les pages
pour les utilisateurs sont publiées (pas le cahier des charges, ni les guides
de migration propres à une installation). Les liens vers une page publiée
restent sur le site ; les autres liens relatifs vont au dépôt sur GitHub.

Dépendances : markdown-it-py et mdit-py-plugins (rendu CommonMark, comme
GitHub) : pip install markdown-it-py mdit-py-plugins
"""
import argparse
import html
import json
import os
import posixpath
import re

from markdown_it import MarkdownIt
from mdit_py_plugins.anchors import anchors_plugin

import guides
import nouveautes
from commun import DEPOT, URL, entete, jumelles, partage, pied, recherche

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

# Le menu, rangé par besoin : (titre français, titre anglais, lignes). Une ligne
# est un guide (son nom français), ou une page de PAGES avec son titre de menu.
MENU = [
    ("Démarrer", "Getting started", ["installer", "ajouter-une-machine", "recevoir-les-alertes"]),
    ("Au quotidien", "Day to day", ["voir-les-attaques", "suivre-les-sauvegardes", "surveiller-un-site", "chercher-dans-les-logs",
                                    "tenir-a-jour", "brancher-crowdsec"]),
    ("L'aide par sujet", "Help by subject", [("interface-web.md", "Le tour de l'interface", "Tour of the interface"), "SUJETS"]),
    ("Les agents", "Agents", [("agents.md", "Tous les cas d'installation", "Every way to install"),
                              ("windows.md", "Sous Windows", "On Windows"),
                              ("freebsd.md", "Sous FreeBSD", "On FreeBSD")]),
    ("Administrer Mirador", "Running Mirador", [("demarrage-rapide.md", "L'installation en détail", "Installation in detail"),
                                                ("administration-serveur.md", "Les commandes du serveur", "Server commands"),
                                                ("sauvegarde-restauration.md", "Sauvegarder et restaurer", "Back up and restore"),
                                                ("proxy-inverse.md", "Derrière un proxy inverse", "Behind a reverse proxy")]),
    ("Le projet", "The project", [("distribution.md", "Version officielle ou la vôtre", "Official build or your own"),
                                  ("traduction.md", "Traduire l'interface", "Translating the interface")]),
]

# L'aide (aide.md) est une très longue page dans le dépôt : le site en fait une
# page par chapitre (titre « ## »), dans l'ordre du fichier. Pour chacun : la fin
# du nom de fichier et le titre de menu, en français puis en anglais. aide.html
# reste, comme index : les anciens liens « aide.html#… » y retrouvent leur sujet.
SUJETS = [
    (("interface", "L'interface et les réglages"), ("interface", "Interface and settings")),
    (("machines", "Les machines"), ("machines", "Machines")),
    (("alertes", "Les alertes"), ("alerts", "Alerts")),
    (("cybersecurite", "La cybersécurité"), ("cybersecurity", "Cybersecurity")),
    (("messagerie-domaines", "Messagerie et domaines"), ("mail-domains", "Mail and domains")),
    (("vm-conteneurs-bases", "VM, conteneurs, bases"), ("vms-containers-databases", "VMs, containers, databases")),
    (("sauvegardes", "Les sauvegardes"), ("backups", "Backups")),
    (("reseau-sondes", "Réseau et sondes"), ("network-probes", "Network and probes")),
    (("equipements", "Équipements et courant"), ("devices-power", "Devices and power")),
    (("trafic-web", "Le trafic web"), ("web-traffic", "Web traffic")),
]

# Les trois guides montrés en image à l'entrée de la documentation.
VITRINE = [("ajouter-une-machine", "guide-add-machine"), ("voir-les-attaques", "guide-attack-map"), ("suivre-les-sauvegardes", "guide-backups")]

# Page « Nouveautés » (hors docs/ du dépôt) : nom du fichier et description.
NOUVEAUTES = {
    "fr": ("nouveautes.html", "Ce qui change à chaque version publiée."),
    "en": ("whats-new.html", "What changes in each published release."),
}

DEPOT_SITE = "https://github.com/prohand/mirador-stack.github.io"

TEXTES = {
    "fr": {
        "titre": "Documentation", "accueil": "Accueil", "autre": "English", "autre_code": "en",
        "intro": "Installer Mirador, s'en servir tous les jours et l'administrer : les guides illustrés et toute la documentation.",
        "question": "Que voulez-vous faire ?", "utiles": "Trois guides en images", "guide": "Modifier ce guide sur GitHub",
        "source": "Source de cette page sur GitHub", "menu": "Pages de la documentation",
        "saut": "Aller au contenu", "fonctions": "Présentation", "depot": "Ces pages dans le dépôt GitHub",
        "sommaire": "Sur cette page", "sujets": "L'aide par sujet",
        "sujets_intro": "Tout ce que l'interface explique en une ligne est détaillé ici, rangé par sujet.",
    },
    "en": {
        "titre": "Documentation", "accueil": "Home", "autre": "Français", "autre_code": "fr",
        "intro": "Install Mirador, use it every day and run it: the illustrated guides and the whole documentation.",
        "question": "What do you want to do?", "utiles": "Three illustrated guides", "guide": "Edit this guide on GitHub",
        "source": "Source of this page on GitHub", "menu": "Documentation pages",
        "saut": "Skip to content", "fonctions": "Overview", "depot": "These pages in the GitHub repository",
        "sommaire": "On this page", "sujets": "Help by subject",
        "sujets_intro": "Everything the interface explains in one line is detailed here, arranged by subject.",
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


def finir(corps):
    """Dernières retouches, dans le texte seulement (jamais dans le code ni dans
    les adresses) : « Mirador » prend sa majuscule, les renvois au cahier des
    charges (« SPEC § 12 ») disparaissent, ils ne servent qu'au projet."""
    dans_code, sortie = 0, []
    for m in re.split(r"(<[^>]+>)", corps):
        if m.startswith("<"):
            balise = re.match(r"<(/?)(code|pre|script|style)\b", m)
            if balise:
                dans_code += -1 if balise.group(1) else 1
        elif not dans_code and m:
            m = re.sub(r"(?<![\w./@:_-])mirador(?![\w_/@-]|\.\w)", "Mirador", m)
            un = r"SPEC(?:\.md)? § ?[\d.]*\d(?:(?:, | et | and | à | to |/)(?:§ ?)?[\d.]*\d)*"
            # Espaces insécables : un guillemet ou un « : » ne part pas seul à la ligne.
            m = re.sub(r"« ", "«\u00a0", re.sub(r" (?=[»:;?!](?:\W|$))", "\u00a0", m))
            m = re.sub(rf"\s*\((?:voir |see )?{un}\)", "", m)
            m = re.sub(rf"\((?:voir |see )?{un}\s*[,;:]\s*", "(", m)
            m = re.sub(rf"\s*[,;:.]?\s*(?:voir |see )?{un}(?=\))", "", m)
        sortie.append(m)
    return "".join(sortie)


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


SOUS = ' class="sous"'


def sommaire(corps, langue):
    """Liens vers les titres h2 de la page (à partir de quatre) : à droite sur
    grand écran, dans un bloc replié sinon. Peu de h2 : les h3 aussi, en retrait."""
    titres = [(i, x, n) for n, i, x in re.findall(r'<h([23])(?: class="etape")? id="([^"]+)">(.*?)</h\1>', corps, re.S)]
    if sum(n == "2" for _, _, n in titres) > 8 or 'class="etape"' in corps:
        titres = [t for t in titres if t[2] == "2"]
    if len(titres) < (2 if 'class="etape"' in corps else 4):
        return "", ""
    nom = TEXTES[langue]["sommaire"]
    liens = "\n    ".join(f'<a href="#{i}"{SOUS if n == "3" else ""}>{re.sub("<[^>]+>", "", re.sub('<span class="no">.*?</span> ', "", x))}</a>' for i, x, n in titres)
    return (f'<nav class="sommaire" aria-label="{nom}">\n    <p class="doc-titre-page">{nom}</p>\n    {liens}\n  </nav>',
            f'<details class="sommaire-repli"><summary>{nom}</summary><nav aria-label="{nom}">{liens}</nav></details>')


def gabarit(langue, titre, description, menu, corps, autre_lien, racine, source, ici="./", nouveautes=False, entree=False):
    t = TEXTES[langue]
    corps = finir(corps)
    a_droite, replie = sommaire(corps, langue)
    chemin = posixpath.normpath(posixpath.join(dossier_sortie(langue), ici)) + ("/" if ici == "./" else "")
    autre = posixpath.normpath(posixpath.join(dossier_sortie(langue), autre_lien)) + ("/" if autre_lien.endswith("/") else "")
    lien_en, lien_fr = (ici, autre_lien) if langue == "en" else (autre_lien, ici)
    if entree:
        milieu = f'<main id="contenu">\n{corps}\n</main>'
    else:
        milieu = f"""<div class="conteneur doc">
  <nav class="doc-menu" aria-label="{t['menu']}">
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
</div>"""
    return f"""<!DOCTYPE html>
<html lang="{langue}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titre)} — Mirador</title>
<meta name="description" content="{html.escape(description, quote=True)}">
{partage(langue, titre + " — Mirador", description, chemin)}
<meta name="theme-color" content="#F6F8FA" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#1B1F26" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{racine}assets/icon.svg" type="image/svg+xml">
{jumelles(chemin, autre) if langue == "en" else jumelles(autre, chemin)}
<link rel="stylesheet" href="{racine}assets/style.css">
</head>
<body class="page-doc{' page-entree' if entree else ''}">
<a class="saut" href="#contenu">{t['saut']}</a>
{entete(langue, racine, lien_en, lien_fr, doc=True, nouveautes=nouveautes, chercher=not entree)}
{milieu}
{pied(langue, racine)}
</body>
</html>
"""


def chapitres(texte, langue):
    """aide.md découpée : [(fichier html, titre de menu, titre, Markdown du chapitre)].
    Les titres remontent d'un cran : « ## » devient le titre de la page."""
    rang = 0 if langue == "fr" else 1
    morceaux, bloc = [], False
    for ligne in texte.split("\n"):
        if ligne.startswith("```"):
            bloc = not bloc
        if not bloc and ligne.startswith("## "):
            morceaux.append([])
        if morceaux:
            morceaux[-1].append(ligne[1:] if not bloc and re.match(r"#{2,6} ", ligne) else ligne)
    if len(morceaux) != len(SUJETS):
        raise SystemExit(f"aide ({langue}) : {len(morceaux)} chapitres dans le fichier, {len(SUJETS)} dans SUJETS")
    base = "aide" if langue == "fr" else "help"
    return [(f"{base}-{SUJETS[i][rang][0]}.html", SUJETS[i][rang][1], m[0][2:].strip(), "\n".join(m)) for i, m in enumerate(morceaux)]


def ancres_doubles(corps):
    """Une ancre posée à la main devant un titre qui porte déjà le même
    identifiant est retirée : deux fois le même id sur une page est une erreur."""
    ids = set(re.findall(r'<h\d[^>]* id="([^"]+)"', corps))
    return re.sub(r'<a id="([^"]+)"></a>', lambda m: "" if m.group(1) in ids else m.group(0), corps)


def texte_nu(corps):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", corps))).strip()


def fiches(titre, fichier, corps, poids, seulement=("2", "3")):
    """Index de la recherche : [page, titre, adresse, début du texte, poids] pour la
    page et pour chacun de ses titres. Poids : les guides passent devant."""
    corps = re.sub(r'<div class="terminal.*?</div>\s*</div>|<button.*?</button>|<span class="no">.*?</span>|<a class="numero-pr".*?</a>|<br><a href="[^"]*/releases/.*?</a>', " ", finir(corps), flags=re.S)
    morceaux = re.split(rf'<h([{"".join(seulement)}])[^>]*? id="([^"]+)"[^>]*>(.*?)</h\1>', corps, flags=re.S)
    debut = re.sub(r"<h1.*?</h1>", "", morceaux[0], flags=re.S)
    sortie = [[titre, titre, fichier, texte_nu(debut)[:700], poids]]
    for i in range(1, len(morceaux), 4):
        sortie.append([titre, texte_nu(morceaux[i + 2]), f"{fichier}#{morceaux[i + 1]}", texte_nu(morceaux[i + 3])[:700], poids])
    return sortie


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
    # Dernière version publiée, écrite dans les guides à la place de {version}.
    # GitHub injoignable : la dernière connue de nouveautes.json.
    textes_pr = nouveautes.textes_pr()
    connues = [v["tag_name"] for v in versions or [] if not v.get("draft") and not v.get("prerelease")] or list(nouveautes.VERSIONS)
    guides.VERSION = max(connues, key=nouveautes.numero).lstrip("v")
    site = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    md = moteur()

    # Chemin dans le dépôt → (langue, fichier html), et page jumelle.
    publiees, jumelle = {}, {}
    for fr, en, _, _ in PAGES:
        publiees["docs/" + fr] = ("fr", nom_html(fr))
        publiees["docs/" + en] = ("en", nom_html(en))
        jumelle[fr], jumelle[en] = en, fr

    # L'aide, un fichier par sujet, et où se trouve maintenant chaque ancre.
    aide, ou_est = {}, {}
    aides = {"fr": "aide.md", "en": "en/help.md"}

    textes = {}
    for fr, en, _, _ in PAGES:
        for p in (fr, en):
            with open(os.path.join(depot, "docs", p), encoding="utf-8") as f:
                textes[p] = f.read()

    for langue, p in aides.items():
        aide[langue], ou_est[p] = chapitres(textes[p], langue), {}
        for fichier, _, _, texte in aide[langue]:
            for x in re.findall(r'(?<![\w-])id="([^"]+)"', md.render(texte)):
                ou_est[p].setdefault(x, fichier)

    def vers_sujet(corps):
        """aide.html#sondes → aide-reseau-sondes.html#sondes, dans les deux langues."""
        def remplacer(m):
            p = aides["fr" if m.group(2) == "aide" else "en"]
            fichier = ou_est[p].get(html.unescape(m.group(3)))
            return f'href="{m.group(1)}{fichier}#{m.group(3)}"' if fichier else m.group(0)
        return re.sub(r'href="([^"]*?)(aide|help)\.html#([^"]+)"', remplacer, corps)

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
        index = []

        # Le menu : une liste de groupes (titre, [(fichier, titre court)]).
        nom_guide = {f: g[rang] for g in guides.PAIRES for f in (g[0],)}
        en_de = {p[0]: p[rang] for p in PAGES}
        groupes = []
        for g in MENU:
            lignes = []
            for x in g[2]:
                if x == "SUJETS":
                    lignes += [(f, court) for f, court, _, _ in aide[langue]]
                elif isinstance(x, str):
                    lignes.append((nom_guide[x] + ".html", guides.lire(langue, nom_guide[x])["menu"]))
                else:
                    lignes.append((nom_html(en_de[x[0]]), x[1 + rang]))
            groupes.append((g[rang], lignes))
        groupes[-1][1].append((fichier_nouv, titre_nouv))

        def menu(courante):
            sortie = []
            for nom, lignes in groupes:
                liens = "".join(f'<a href="{f}"{" aria-current=" + chr(34) + "page" + chr(34) if f == courante else ""}>{html.escape(x)}</a>' for f, x in lignes)
                sortie.append(f'<div class="doc-groupe"><h2>{nom}</h2>{liens}</div>')
            return "\n    ".join(sortie)

        # Guides illustrés.
        for paire in guides.PAIRES:
            nom, autre_nom = paire[rang], paire[1 - rang]
            g = guides.lire(langue, nom)
            corps = vers_sujet(guides.corps(langue, nom, racine, md))
            source = f'<a href="{DEPOT_SITE}/blob/main/guides/{langue}/{nom}.md">{TEXTES[langue]["guide"]}</a>'
            page = gabarit(langue, g["titre"], g["resume"], menu(nom + ".html"), corps, f"{autre_dossier}/{autre_nom}.html", racine, source, nom + ".html")
            with open(os.path.join(sortie, nom + ".html"), "w", encoding="utf-8") as f:
                f.write(page)
            index += fiches(g["titre"], nom + ".html", corps, 2)

        # L'aide : une page par sujet.
        source = f'<a href="{DEPOT}/blob/main/docs/{aides[langue]}">{TEXTES[langue]["source"]}</a>'
        jumeaux = aide[TEXTES[langue]["autre_code"]]
        for (fichier, _, titre, texte), autre_page in zip(aide[langue], jumeaux):
            corps = ancres_doubles(vers_sujet(titres_des_liens(reecrire_liens(md.render(texte), aides[langue], publiees, langue), titres_html, dossier_sortie(langue))))
            corps = re.sub(r'href="#([^"]+)"(?! class="header-anchor")', lambda m: f'href="{ou_est[aides[langue]].get(html.unescape(m.group(1)), fichier)}#{m.group(1)}"', corps)
            resume = texte_nu(finir(re.search(r"<p>(.*?)</p>", corps, re.S).group(1)))
            page = gabarit(langue, titre, resume, menu(fichier), corps, f"{autre_dossier}/{autre_page[0]}", racine, source, fichier)
            index += fiches(titre, fichier, corps, 1)
            with open(os.path.join(sortie, fichier), "w", encoding="utf-8") as f:
                f.write(page)
        # Son index, à l'ancienne adresse. Chaque ligne porte les anciennes ancres.
        lignes, deja = "", set()

        def nouvelles(ancres):
            """Celles qu'aucun sujet d'avant n'a prises : un id par page."""
            sortie = [x for x in dict.fromkeys(ancres) if x not in deja]
            deja.update(sortie)
            return sortie

        for fichier, _, titre, texte in aide[langue]:
            tete = ""
            corps, ancres, liens = md.render(texte), [], ""
            for m in re.finditer(r'<a id="([^"]+)"></a>|<h([1-4])[^>]*? id="([^"]+)"[^>]*>(.*?)</h\2>', corps, re.S):
                ancres.append(m.group(1) or m.group(3))
                if m.group(2) == "2":
                    reperes = "".join(f'<span id="{x}"></span>' for x in nouvelles(ancres))
                    liens += f'<li>{reperes}<a href="{fichier}#{ancres[0]}">{texte_nu(m.group(4)).rstrip("#").strip()}</a></li>'
                    ancres = []
                elif m.group(2) == "1":
                    tete, ancres = "".join(f'<span id="{x}"></span>' for x in nouvelles(ancres)), []
                elif m.group(2) in ("3", "4"):
                    liens = liens[:-5] + "".join(f'<span id="{x}"></span>' for x in nouvelles(ancres)) + "</li>"
                    ancres = []
            lignes += f'<h2 class="sujet">{tete}<a href="{fichier}">{html.escape(titre)}</a></h2>\n<ul class="sujets">{liens}</ul>\n'
        t = TEXTES[langue]
        page = gabarit(langue, t["sujets"], t["sujets_intro"], menu(nom_html(aides[langue])), f'<h1>{t["sujets"]}</h1>\n<p>{t["sujets_intro"]}</p>\n{lignes}',
                       f"{autre_dossier}/{nom_html(jumelle[aides[langue]])}", racine, source, nom_html(aides[langue]))
        with open(os.path.join(sortie, nom_html(aides[langue])), "w", encoding="utf-8") as f:
            f.write(page)

        for p in pages:
            if p in aides.values():
                continue
            corps = md.render(textes[p])
            corps = reecrire_liens(corps, p, publiees, langue)
            corps = ancres_doubles(vers_sujet(titres_des_liens(corps, titres_html, dossier_sortie(langue))))
            autre = f"{autre_dossier}/{nom_html(jumelle[p])}"
            source = f'<a href="{DEPOT}/blob/main/docs/{p}">{TEXTES[langue]["source"]}</a>'
            page = gabarit(langue, premier_titre(textes[p]), description[p], menu(nom_html(p)), corps, autre, racine, source, nom_html(p))
            index += fiches(premier_titre(textes[p]), nom_html(p), corps, 1)
            with open(os.path.join(sortie, nom_html(p)), "w", encoding="utf-8") as f:
                f.write(page)

        # Entrée de la documentation : la recherche, trois guides en image, puis tout le menu.
        t = TEXTES[langue]
        cartes = ""
        for nom, image in VITRINE:
            g = guides.lire(langue, nom_guide[nom])
            img = f"{racine}assets/img/{langue}/{image}"
            cartes += (f'<a class="vitrine" href="{nom_guide[nom]}.html"><span class="vitrine-image"><picture><source media="(prefers-color-scheme: dark)" srcset="{img}-nuit.webp">'
                       f'<img src="{img}.webp" alt="" loading="lazy"></picture></span><strong>{html.escape(g["titre"])}</strong><span>{html.escape(g["resume"])}</span></a>')
        corps = (f'<div class="entree-tete"><div class="conteneur"><h1>{t["question"]}</h1>{recherche(langue, racine, grande=True)}</div></div>\n'
                 f'<div class="conteneur"><h2>{t["utiles"]}</h2>\n<div class="vitrines">{cartes}</div>\n<div class="doc-groupes">{menu(None)}</div></div>')
        page = gabarit(langue, t["titre"], t["intro"], "", corps, f"{autre_dossier}/", racine, "", entree=True)
        with open(os.path.join(sortie, "index.html"), "w", encoding="utf-8") as f:
            f.write(page)
        print(f"{langue} : {len(guides.PAIRES)} guides, {len(pages)} pages, entrée → {dossier_sortie(langue)}/")

        # Nouveautés (versions GitHub).
        if versions is not None:
            autre = f"{autre_dossier}/{NOUVEAUTES[TEXTES[langue]['autre_code']][0]}"
            source = f'<a href="{DEPOT}/releases">{nouveautes.TEXTES[langue]["toutes"]}</a>'
            corps = vers_sujet(nouveautes.corps(versions, langue, textes_pr))
            index += fiches(titre_nouv, fichier_nouv, corps, 0.3, seulement=("3",))
            page = gabarit(langue, titre_nouv, description_nouv, menu(fichier_nouv), corps,
                           autre, racine, source, fichier_nouv, nouveautes=True)
            with open(os.path.join(sortie, fichier_nouv), "w", encoding="utf-8") as f:
                f.write(page)
            print(f"{langue} : {fichier_nouv} ({len(versions)} versions)")
        with open(os.path.join(site, "assets", f"recherche-{langue}.json"), "w", encoding="utf-8") as f:
            f.write("[\n" + ",\n".join(json.dumps(x, ensure_ascii=False) for x in index) + "\n]\n")
        print(f"{langue} : recherche ({len(index)} titres)")
    plan_du_site(site)


if __name__ == "__main__":
    main()
