# SPDX-License-Identifier: GPL-3.0-or-later
"""Page « Nouveautés » / « What's new », tirée des versions GitHub.

Appelé par construire-docs.py. Les versions sont lues sur l'API publique de
GitHub (sans compte ; GITHUB_TOKEN facultatif contre la limite de débit),
ou dans un fichier JSON déjà téléchargé (option --versions).

Chaque version liste les pull requests de sa section « What's Changed ».
Le texte affiché vient de nouveautes.json (français et anglais, par numéro
de PR) ; sans entrée, le titre de la PR est repris, nettoyé. Les mises à
jour de dépendances (Dependabot) deviennent une seule ligne.
Une PR absente des notes GitHub d'une version (version ratée entre deux,
comme la 0.7.6) s'ajoute avec « _ajouts » dans nouveautes.json.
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
    },
}

LIGNE_PR = re.compile(r"^\* (.+) by @(\S+) in https://github\.com/\S+/pull/(\d+)\s*$")

# PR à ajouter à une version, par tag (« _ajouts » de nouveautes.json).
AJOUTS = {}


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
        out.append(f'<li{attr}>{html.escape(texte)} '
                   f'<a class="doux" href="{DEPOT}/pull/{pr}">#{pr}</a></li>')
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
        parties.append(f'<h3 id="{html.escape(tag)}">{html.escape(court)} '
                       f'<small class="doux">· {date(v["published_at"], langue)} · '
                       f'<a href="{html.escape(v["html_url"])}">{t["telecharger"]}</a></small></h3>')
        parties.append("<ul>\n" + "\n".join(li) + "\n</ul>")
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
    return d
