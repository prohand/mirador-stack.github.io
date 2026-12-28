# SPDX-License-Identifier: GPL-3.0-or-later
"""Page « Nouveautés » / « What's new », tirée des versions GitHub.

Appelé par construire-docs.py. Les versions sont lues sur l'API publique de
GitHub (sans compte ; GITHUB_TOKEN facultatif contre la limite de débit),
ou dans un fichier JSON déjà téléchargé (option --versions).

Chaque version liste les pull requests de sa section « What's Changed ».
Le texte affiché vient de nouveautes.json (français et anglais, par numéro
de PR) : soit une phrase, soit un titre et des points
({"titre": "…", "points": ["…"]}) ; sans entrée, le titre de la PR est
repris, nettoyé. Une longue phrase d'avant est coupée en points à l'affichage. Les mises à
jour de dépendances (Dependabot) deviennent une seule ligne.
Une PR absente des notes GitHub d'une version (version ratée entre deux,
comme la 0.7.6) s'ajoute avec « _ajouts » dans nouveautes.json.
« _versions » y ajoute, par version, un résumé, ce qu'il faut mettre à jour
et des captures. Un point peut mener à la page Aide ({"texte", "aide"}).
"""
import html
import json
import os
import re
import urllib.request
from datetime import datetime

from commun import DEPOT

API = "https://api.github.com/repos/prohand/mirador-stack/releases"

MOIS_FR = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
           "septembre", "octobre", "novembre", "décembre"]
MOIS_EN = ["January", "February", "March", "April", "May", "June", "July", "August",
           "September", "October", "November", "December"]

TEXTES = {
    "fr": {
        "titre": "Nouveautés",
        "intro": "Ce qui change à chaque version publiée, de la plus récente à la plus ancienne. "
                 "Mettre à jour : <em>Réglages › Mise à jour du serveur</em>, puis <em>Mises à jour des agents</em>.",
        "serie": "Versions {}", "dependances": "Mises à jour des dépendances",
        "rien": "Corrections internes", "telecharger": "Fichiers et notes",
        "anciennes": "Versions {} à {} ({} – {}) : premières versions, avant la publication des notes. "
                     "Le détail est dans <a href=\"{}/commits/main\">l'historique du dépôt</a>.",
        "toutes": "Toutes les versions sur GitHub",
        "aide": "Aide", "page_aide": "aide", "agrandir": "voir en grand",
    },
    "en": {
        "titre": "What's new",
        "intro": "What changes in each published release, newest first. "
                 "To update: <em>Settings › Server update</em>, then <em>Agent updates</em>.",
        "serie": "{} releases", "dependances": "Dependency updates",
        "rien": "Internal fixes", "telecharger": "Files and notes",
        "anciennes": "Releases {} to {} ({} – {}): early releases, before release notes were published. "
                     "Details are in the <a href=\"{}/commits/main\">repository history</a>.",
        "toutes": "All releases on GitHub",
        "aide": "Help", "page_aide": "help", "agrandir": "enlarge",
    },
}

LIGNE_PR = re.compile(r"^\* (.+) by @(\S+) in https://github\.com/\S+/pull/(\d+)\s*$")

# PR à ajouter à une version, par tag (« _ajouts » de nouveautes.json).
AJOUTS = {}

# Résumé, mise à jour à faire et captures, par tag (« _versions »).
VERSIONS = {}

# Point qui dit seulement quoi mettre à jour : mis à part, sous les autres.
MISE_A_JOUR = re.compile(r"^(Mettre à jour|Seul le serveur|Le serveur est à|Serveur, agents|Update |Only the server|The server|Server, agents|Just the server)")


def telecharger():
    """Toutes les versions publiées (pages de 100), ou None si GitHub ne répond pas."""
    versions, page = [], 1
    entetes = {"Accept": "application/vnd.github+json", "User-Agent": "mirador-site"}
    if os.environ.get("GITHUB_TOKEN"):
        entetes["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    while True:
        req = urllib.request.Request(f"{API}?per_page=100&page={page}", headers=entetes)
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                lot = json.load(r)
        except OSError as e:
            print(f"Nouveautés : GitHub injoignable ({e}), page non régénérée")
            return None
        versions += lot
        if len(lot) < 100:
            return versions
        page += 1


def lire(fichier=None):
    if fichier:
        with open(fichier, encoding="utf-8") as f:
            return json.load(f)
    return telecharger()


def nettoyer(titre):
    """Titre de PR sans « 0.6.13 : » en tête ni « (0.6.13) » / « (SPEC § …) »."""
    titre = re.sub(r"^\d+\.\d+\.\d+\s*:\s*", "", titre)
    titre = re.sub(r"\s*\((?:\d+\.\d+\.\d+|SPEC §[^)]*)\)", "", titre)
    return titre.strip()


def date(iso, langue):
    d = datetime.strptime(iso[:10], "%Y-%m-%d")
    if langue == "fr":
        return f"{d.day} {MOIS_FR[d.month - 1]} {d.year}"
    return f"{MOIS_EN[d.month - 1]} {d.day}, {d.year}"


def numero(tag):
    return tuple(int(x) for x in re.findall(r"\d+", tag)[:3])


def points_virgules(texte):
    return [x[:1].upper() + x[1:].rstrip(".") + "." for x in re.split(r"\s?; ", texte) if x.strip()]


def decouper(texte):
    """Titre et points d'un texte. Un long texte d'un seul bloc est coupé à la
    fin de ses phrases, puis son début au premier « : » et aux points-virgules."""
    if isinstance(texte, dict):
        return texte["titre"], texte.get("points", [])
    if len(texte) < 170:
        return texte, []
    phrases = re.split(r"(?<=[a-zà-ÿ0-9)»”])\. (?=[A-ZÀ-Ý«“])", texte)
    titre, points = phrases[0], [x.rstrip(".") + "." for x in phrases[1:]]
    if len(titre) > 110:
        m = re.match(r"(.{8,90}?)\s?: (.+)", titre)
        if m:
            titre, debut = m.group(1), points_virgules(m.group(2))
        else:
            morceaux = re.split(r"\s?; ", titre, maxsplit=1)
            titre, debut = morceaux[0], points_virgules(morceaux[1]) if len(morceaux) > 1 else []
        points = debut + points
    return titre, points


def point(x, t, langue):
    """Un point en HTML : texte, et lien vers l'aide s'il y en a un."""
    texte, aide = (x["texte"], x.get("aide")) if isinstance(x, dict) else (x, None)
    lien = ""
    if aide:
        lien = (f' <a class="lien-aide" href="{t["page_aide"]}.html#{html.escape(aide)}"'
                f' aria-label="{t["aide"]} : {html.escape(texte.split(" : ")[0].split(": ")[0][:60])}">{t["aide"]}&nbsp;›</a>')
    classe = ' class="maj"' if MISE_A_JOUR.match(texte) else ""
    return f"<li{classe}>{html.escape(texte)}{lien}</li>"


def tete(tag, langue):
    """Résumé d'une version et mise à jour à faire (ou rien)."""
    x = VERSIONS.get(tag, {}).get(langue)
    if not x:
        return ""
    out = f'<p class="resume">{html.escape(x["resume"])}</p>\n'
    if x.get("maj"):
        out += f'<p class="maj">{html.escape(x["maj"])}</p>\n'
    return out


def captures(tag, t, langue):
    """Vignettes d'une version ; un clic ouvre l'image en grand."""
    img = ("../" if langue == "en" else "../../") + f"assets/img/{langue}/"
    figures = ""
    for c in VERSIONS.get(tag, {}).get("captures", []):
        nom, texte = c["image"], html.escape(c[langue])
        figures += (f'<figure><a href="{img}{nom}.webp" title="{t["agrandir"]}"><picture>'
                    f'<source media="(prefers-color-scheme: dark)" srcset="{img}{nom}-nuit.webp">'
                    f'<img src="{img}{nom}.webp" alt="{texte}" loading="lazy" width="1000" height="667"></picture></a>'
                    f"<figcaption>{texte}</figcaption></figure>\n")
    return f'\n<div class="captures">\n{figures}</div>' if figures else ""


def lignes(version, langue, textes_pr):
    """Lignes HTML d'une version (liste vide : rien à montrer)."""
    t = TEXTES[langue]
    out, dependances, cachees = [], False, False
    # PR ajoutées à la main d'abord (plus anciennes que celles des notes).
    ajoutees = [f"* PR {pr} by @prohand in {DEPOT}/pull/{pr}"
                for pr in AJOUTS.get(version.get("tag_name"), [])]
    for brut in ajoutees + (version.get("body") or "").splitlines():
        m = LIGNE_PR.match(brut.strip())
        if not m:
            continue
        titre, auteur, pr = m.groups()
        if auteur.startswith("dependabot"):
            dependances = True
            continue
        texte = textes_pr.get(pr, "absent")
        if texte is None:
            cachees = True
            continue
        if texte == "absent":
            texte, lang = nettoyer(titre), "fr"
        else:
            lang = langue if texte.get(langue) else "fr"
            texte = texte.get(langue) or texte["fr"]
        attr = f' lang="{lang}"' if lang != langue else ""
        titre, points = decouper(texte)
        suite = "<ul>" + "".join(point(x, t, langue) for x in points) + "</ul>" if points else ""
        classe = ' class="avec-points"' if points and len(titre) <= 130 else ""
        out.append(f'<li{attr}{classe}><span>{html.escape(titre)}</span> '
                   f'<a class="numero-pr" href="{DEPOT}/pull/{pr}">#{pr}</a>{suite}</li>')
    if dependances:
        out.append(f"<li>{t['dependances']}</li>")
    if not out and cachees:
        out.append(f"<li>{t['rien']}</li>")
    return out


def corps(versions, langue, textes_pr):
    """Contenu HTML de la page (titre compris)."""
    t = TEXTES[langue]
    publiees = sorted((v for v in versions if not v.get("draft") and not v.get("prerelease")),
                      key=lambda v: numero(v["tag_name"]), reverse=True)
    parties = [f"<h1>{t['titre']}</h1>", f'<p class="doux">{t["intro"]}</p>']
    serie, anciennes = None, []
    for v in publiees:
        li = lignes(v, langue, textes_pr)
        if not li:
            anciennes.append(v)
            continue
        tag = v["tag_name"]
        n = numero(tag)
        if n[:2] != serie:
            serie = n[:2]
            nom = f"{n[0]}.{n[1]}"
            parties.append(f'<h2 id="v{nom}">{t["serie"].format(nom)}</h2>')
        court = tag.lstrip("v")
        parties.append(f'<section class="version"><h3 id="{html.escape(tag)}">{html.escape(court)} '
                       f'<small>{date(v["published_at"], langue)}<br>'
                       f'<a href="{html.escape(v["html_url"])}">{t["telecharger"]}</a></small></h3>')
        parties.append('<div class="version-corps">\n' + tete(tag, langue) + '<ul class="changements">\n'
                       + "\n".join(li) + "\n</ul>" + captures(tag, t, langue) + "</div></section>")
    if anciennes:
        premiere, derniere = anciennes[-1], anciennes[0]
        parties.append("<p class=\"doux\">" + t["anciennes"].format(
            html.escape(premiere["tag_name"].lstrip("v")), html.escape(derniere["tag_name"].lstrip("v")),
            date(premiere["published_at"], langue), date(derniere["published_at"], langue), DEPOT) + "</p>")
    parties.append(f'<p><a href="{DEPOT}/releases">{t["toutes"]} ›</a></p>')
    return "\n".join(parties)


def textes_pr():
    ici = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(ici, "nouveautes.json"), encoding="utf-8") as f:
        d = json.load(f)
    d.pop("_lisez-moi", None)
    AJOUTS.clear()
    AJOUTS.update(d.pop("_ajouts", {}))
    VERSIONS.clear()
    VERSIONS.update(d.pop("_versions", {}))
    return d
