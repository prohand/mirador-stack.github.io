# SPDX-License-Identifier: GPL-3.0-or-later
"""Image de l'accueil, dessinée en SVG : un mirador au lever du jour, une
vallée où chaque maison est une machine qui lui envoie ses mesures.

Aucun fichier image : les couleurs viennent des variables --s-* de
assets/style.css (jour et nuit). La lumière vient de la gauche : la face
droite de chaque volume est dans l'ombre.
"""

# Maisons : x, y (pied, au milieu), taille, nom, état.
MAISONS = [
    (150, 668, 1.15, "vps-web", "ok"),
    (330, 634, .92, "pve1", "ok"),
    (470, 690, 1.2, "nas-backup", "muette"),
    (640, 640, .9, "srv-mail", "ok"),
    (770, 676, 1.05, "win-ad", "ok"),
]
CABINE = (1052, 300)  # arrivée des liaisons : la fenêtre du mirador


def maison(x, y, t, etat):
    """Une maison : mur au soleil, pignon à l'ombre, toit, deux fenêtres."""
    f = "s-eteint" if etat != "ok" else "s-fenetre"
    return f"""<g transform="translate({x} {y}) scale({t})">
<path class="s-ombre-sol" d="M-34 0H44L70 9H-14Z"/>
<path class="s-mur" d="M-34-34H12V0H-34Z"/><path class="s-pignon" d="M12-34L27-54L42-34V0H12Z"/>
<path class="s-toit" d="M-40-32L-22-56H27L12-32Z"/><path class="s-toit-ombre" d="M27-56L46-32H40L27-49L15-32H12Z"/>
<path class="{f}" d="M-25-24h9v11h-9zM-7-24h9v11h-9zM22-25h9v11h-9z"/></g>"""


def liaison(x, y, t, i):
    """Trait pointillé, de la maison au mirador (les agents envoient, jamais l'inverse)."""
    a, b = CABINE
    y0 = y - 60 * t
    return f'<path class="s-lien" style="animation-delay:-{i * .7:.1f}s" d="M{x} {y0:.0f}C{x + (a - x) * .3:.0f} {y0 - 150:.0f} {a - 170} {b + 20} {a} {b}"/>'


def etiquette(x, y, t, nom, etat, muette):
    texte = nom if etat == "ok" else f"{nom} · {muette}"
    large = 36 + len(texte) * 7.9
    return (f'<g class="s-nom" transform="translate({x - large / 2:.0f} {y + 16 * t:.0f})"><rect width="{large:.0f}" height="26" rx="13"/>'
            f'<circle class="s-{etat}" cx="14" cy="13" r="4.5"/><text x="25" y="18">{texte}</text></g>')


MIRADOR = """<g>
<path class="s-ombre-sol" d="M1026 590H1168L1330 622H1180Z"/>
<path class="s-pilier-ombre" d="M1080 342h9l8 246h-11zM1118 342h9l22 246h-12z"/>
<path class="s-pilier" d="M1060 342h11l-25 250h-15zM1132 342h11l34 250h-15z"/>
<path class="s-croix" d="M1053 420L1150 498M1146 420L1046 498M1045 498L1166 584M1155 498L1035 584M1054 420H1148M1045 498H1158"/>
<path class="s-echelle" d="M1096 342V592M1110 342V592M1096 362h14M1096 384h14M1096 406h14M1096 428h14M1096 450h14M1096 472h14M1096 494h14M1096 516h14M1096 538h14M1096 560h14"/>
<path class="s-cabine" d="M1048 256H1112V332H1048Z"/><path class="s-cabine-ombre" d="M1112 256H1158V332H1112Z"/>
<path class="s-lanterne" d="M1056 270H1104V306H1056Z"/><path class="s-lanterne-ombre" d="M1120 270H1150V306H1120Z"/>
<path class="s-montant" d="M1072 270v36M1088 270v36M1135 270v36"/>
<path class="s-toit-m" d="M1030 258L1094 204L1112 258Z"/><path class="s-toit-m-ombre" d="M1094 204L1176 258H1112Z"/>
<path class="s-balcon" d="M1028 332H1178V343H1028Z"/>
<path class="s-rambarde" d="M1030 314H1176M1032 314V332M1052 314V332M1072 314V332M1092 314V332M1112 314V332M1132 314V332M1154 314V332M1174 314V332"/>
<path class="s-mat" d="M1094 206V150M1094 160L1122 168L1094 176"/>
</g>"""


def scene(muette, classe="scene"):
    """Le dessin complet. muette : le mot « muette » / « silent ».
    Le ciel et les collines dépassent des deux côtés (x de -1500 à 2940), pour
    remplir les écrans larges sans agrandir ni couper le mirador."""
    fond = [(150, 634, .5), (560, 604, .5), (700, 598, .45), (890, 622, .55)]
    return f"""<svg class="{classe}" viewBox="0 0 1440 760" preserveAspectRatio="xMidYMax meet" aria-hidden="true" focusable="false">
<defs>
<linearGradient id="s-ciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--s-c1)"/><stop offset=".55" stop-color="var(--s-c2)"/><stop offset=".66" stop-color="var(--s-c3)"/><stop offset=".76" stop-color="var(--s-c4)"/></linearGradient>
<linearGradient id="s-monts" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--s-m1)"/><stop offset="1" stop-color="var(--s-m2)"/></linearGradient>
<linearGradient id="s-plaine" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--s-p1)"/><stop offset="1" stop-color="var(--s-p2)"/></linearGradient>
</defs>
<path fill="url(#s-ciel)" d="M-1500 0H2940V760H-1500Z"/>
<circle class="s-soleil" cx="812" cy="520" r="46"/>
<path fill="url(#s-monts)" d="M-1500 470C-1100 380 -600 560 -300 560C-200 560 -80 533 0 508C70 486 120 452 190 460S300 512 370 500S500 438 580 456S700 520 780 520S900 470 970 452S1120 500 1200 474S1360 420 1440 440C1700 505 2300 380 2940 470V760H-1500Z"/>
<path class="s-colline-1" d="M-1500 560C-1100 500 -600 612 -300 612C-200 612 -80 591 0 566C120 528 240 530 360 556S600 590 740 562S980 520 1120 548S1340 560 1440 530C1700 452 2300 600 2940 540V760H-1500Z"/>
<path fill="url(#s-plaine)" d="M-1500 620C-1100 580 -600 632 -300 632C-200 632 -100 624 0 610C160 588 300 590 460 604S760 622 900 596S1240 580 1440 610C1700 650 2300 590 2940 620V760H-1500Z"/>
<path class="s-riviere" d="M900 602C800 622 1000 640 880 664S560 706 700 760H960C900 720 1010 690 1010 660S880 632 930 604Z"/>
{"".join(maison(x, y, t, "ok") for x, y, t in fond)}
<path class="s-crete" d="M820 760C900 684 960 604 1068 588S1300 566 1440 604C1700 675 2300 650 2940 690V760Z"/>
<path class="s-crete-lumiere" d="M820 760C900 684 960 604 1068 588S1300 566 1440 604C1700 675 2300 650 2940 690V698C2300 658 1700 683 1440 612C1300 576 1180 588 1080 600S930 690 850 760Z"/>
{"".join(liaison(x, y, t, i) for i, (x, y, t, _, _) in enumerate(MAISONS) if MAISONS[i][4] == "ok")}
{"".join(maison(x, y, t, e) for x, y, t, _, e in MAISONS)}
{MIRADOR}
{"".join(etiquette(x, y, t, n, e, muette) for x, y, t, n, e in MAISONS)}
</svg>"""
