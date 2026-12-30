# SPDX-License-Identifier: GPL-3.0-or-later
"""Guides illustrés du site : guides/fr/*.md et guides/en/*.md.

Un guide est un fichier texte : quelques lignes d'en-tête entre deux « --- »,
puis du Markdown. Chaque titre « ## » devient une étape numérotée. Deux blocs
en plus du Markdown habituel, et {version} donne la dernière version publiée :

    ```capture guide-alerts | Ce que montre l'image
    Texte du repère 1.
    Texte du repère 2.
    ```
    (images assets/img/<langue>/guide-alerts.webp et -nuit.webp ; la place des
    repères est dans outils/reperes.json, écrite par captures-guides.js)

    ```terminal Linux
    $ une commande à copier
    # une remarque
    ce que la commande affiche
    ```
    (« $ » ou « > » : commande. Plusieurs terminaux à la suite : des onglets.)
"""
import html
import json
import os
import re

VERSION = ""  # donnée par construire-docs.py
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (français, anglais), dans l'ordre du menu.
PAIRES = [
    ("installer", "install"),
    ("ajouter-une-machine", "add-a-machine"),
    ("recevoir-les-alertes", "get-alerts"),
    ("voir-les-attaques", "see-attacks"),
    ("suivre-les-sauvegardes", "watch-backups"),
    ("surveiller-un-site", "watch-a-site"),
    ("chercher-dans-les-logs", "search-logs"),
    ("tenir-a-jour", "keep-up-to-date"),
    ("brancher-crowdsec", "connect-crowdsec"),
]
MOTS = {"fr": {"copier": "Copier", "copie": "Copié", "suite": "Et après ?"},
        "en": {"copier": "Copy", "copie": "Copied", "suite": "What next?"}}


def lire(langue, nom):
    """En-tête et texte d'un guide."""
    with open(os.path.join(SITE, "guides", langue, nom + ".md"), encoding="utf-8") as f:
        _, tete, texte = f.read().split("---\n", 2)
    g = {"fiche": [], "suite": [], "texte": texte.replace("{version}", VERSION)}
    for ligne in tete.strip().splitlines():
        cle, valeur = ligne.split(":", 1)
        valeur = valeur.strip()
        if cle in ("fiche", "suite"):
            g[cle].append([x.strip() for x in valeur.split("|")])
        else:
            g[cle] = valeur
    g.setdefault("menu", g["titre"])
    return g


def _capture(langue, racine, info, lignes, reperes):
    nom, _, alt = (x.strip() for x in info.partition("|"))
    r = reperes[langue][nom]
    if len(r["points"]) != len(lignes):
        raise SystemExit(f"{langue} {nom} : {len(lignes)} textes pour {len(r['points'])} repères")
    img = f"{racine}assets/img/{langue}/{nom}"
    ronds = "".join(f'<span class="repere" style="left:{x}%;top:{y}%">{i}</span>' for i, (x, y) in enumerate(r["points"], 1))
    textes = "".join(f"<li><span>{en_ligne(x)}</span></li>" for x in lignes)
    etroite = ' class="etroite"' if r["l"] < 800 else ""
    return (f'<figure{etroite}><div class="cadre"><picture><source media="(prefers-color-scheme: dark)" srcset="{img}-nuit.webp">'
            f'<img src="{img}.webp" alt="{html.escape(alt, quote=True)}" width="{r["l"]}" height="{r["h"]}" loading="lazy"></picture>'
            f'<div aria-hidden="true">{ronds}</div></div><figcaption><ol class="legende">{textes}</ol></figcaption></figure>')


def en_ligne(texte):
    """Texte simple, avec `code`."""
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", html.escape(texte, quote=False))


def _terminal(lignes):
    sortie = []
    for x in lignes:
        t = html.escape(x, quote=False)
        if x.startswith(("$ ", "> ")):
            sortie.append(f'<span class="cmd"><span class="p">{html.escape(x[0])}</span> <kbd>{html.escape(x[2:], quote=False)}</kbd></span>')
        elif x.startswith("# "):
            sortie.append(f'<span class="c">{t}</span>')
        else:
            sortie.append(f'<span class="s">{t}</span>' if x else "")
    return '<pre tabindex="0"><code>' + "\n".join(sortie) + "</code></pre>"


def _groupe(langue, blocs, rang):
    m = MOTS[langue]
    bouton = f'<button type="button" class="copier" data-copie="{m["copie"]}" hidden>{m["copier"]}</button>'
    if len(blocs) == 1:
        if not any(x.startswith(("$ ", "> ")) for x in blocs[0][1]):
            bouton = ""  # contenu d'un fichier : rien à taper
        return f'<div class="terminal">{bouton}{_terminal(blocs[0][1])}</div>'
    # Onglets sans script : des boutons radio, et le terminal qui suit celui qui est coché.
    vues = "".join(
        f'<input type="radio" name="term{rang}" id="term{rang}-{i}"{" checked" if not i else ""}>'
        f'<label for="term{rang}-{i}">{html.escape(nom)}</label><div class="vue">{_terminal(lignes)}</div>'
        for i, (nom, lignes) in enumerate(blocs))
    return f'<div class="terminal onglets">{vues}{bouton}</div>'


def corps(langue, nom, racine, md):
    g = lire(langue, nom)
    with open(os.path.join(SITE, "outils", "reperes.json"), encoding="utf-8") as f:
        reperes = json.load(f)
    blocs, groupe = [], []

    def poser(contenu):
        blocs.append(contenu)
        return f"\n\n<!--bloc{len(blocs) - 1}-->\n\n"

    def bloc(m):
        sorte, info, lignes, encore = m.group(1), m.group(2).strip(), m.group(3).split("\n"), m.group(4)
        if sorte == "capture":
            return poser(_capture(langue, racine, info, [x for x in lignes if x], reperes))
        groupe.append((info, lignes))
        if encore:
            return ""
        fini, groupe[:] = list(groupe), []
        return poser(_groupe(langue, fini, len(blocs)))

    # Terminaux qui se suivent : un seul bloc avec des onglets.
    motif = re.compile(r"```(capture|terminal)([^\n]*)\n(.*?)\n```\n+(?=(```terminal)?)", re.S)
    rendu = md.render(motif.sub(bloc, g["texte"] + "\n"))
    for i, b in enumerate(blocs):
        rendu = rendu.replace(f"<!--bloc{i}-->", b)
    # Étapes numérotées.
    n = iter(range(1, 99))
    rendu = re.sub(r'<h2 id="([^"]+)">', lambda m: f'<h2 class="etape" id="{m.group(1)}"><span class="no">{next(n)}</span> ', rendu)
    fiche = "".join(f"<div><dt>{en_ligne(a)}</dt><dd>{en_ligne(b)}</dd></div>" for a, b in g["fiche"])
    liens = "".join(f'<a href="{u}"><strong>{en_ligne(t)}</strong><span>{en_ligne(d)}</span></a>' for u, t, d in g["suite"])
    return (f'<h1>{en_ligne(g["titre"])}</h1>\n<p class="chapeau">{en_ligne(g["resume"])}</p>\n<dl class="fiche">{fiche}</dl>\n'
            f'{rendu}\n<h2 class="et-apres">{MOTS[langue]["suite"]}</h2>\n<div class="suite">{liens}</div>')
