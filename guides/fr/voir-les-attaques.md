---
titre: Voir qui vous attaque, et le bloquer
menu: Voir qui vous attaque
resume: La carte montre d'où viennent les attaques. En deux clics, vous savez ce qui était visé et vous pouvez bloquer le réseau.
fiche: Dans Mirador | Cybersécurité › Attaques
fiche: Il vous faut | Un compte administrateur
fiche: Pour bloquer | La liste de blocage active
suite: suivre-les-sauvegardes.html | Suivre ses sauvegardes | Au cas où quelqu'un finirait par entrer
suite: aide.html#cybersécurité | Tout sur la cybersécurité | Machines à corriger, accès, départs
---
## Lire la carte

Un rond par pays, plus grand quand il y a plus d'adresses. L'Europe a son propre zoom, car les pays y sont serrés.

```capture guide-attack-map | Carte des attaques
Ces adresses ont atteint un service, comme SSH ou un site web. Ce sont elles qu'il faut regarder.
Celles-ci sont restées dehors, votre pare-feu a fait son travail.
Depuis hier, ou sur les 7 derniers jours.
```

## Ouvrir un pays, puis bloquer un réseau

Cliquez sur un rond. Le détail du pays s'affiche sous la carte.

```capture guide-attack-country | Détail d'un pays
Le réseau d'où viennent les attaques, souvent un hébergeur.
« Bloquer » vous montre les adresses à cocher. Rien ne part tant que vous n'avez pas confirmé.
La machine qu'ils essaient d'atteindre.
```

> **Seules les adresses déjà vues sont bloquées**
>
> Le reste du réseau peut encore essayer. Dès le lendemain, le bloc « Réseaux bloqués : la suite » vous dit s'il est revenu.

Une adresse bloquée n'a plus besoin de vous : ses alertes « Attaques web » se ferment. Si elle passe encore 20 minutes plus tard, l'alerte « Adresse bloquée qui passe encore » vous dit sur quelle machine, et quoi vérifier.

## Vérifier ce qui a été arrêté

Cliquez sur une adresse pour ouvrir sa fiche. Vous y voyez quel pare-feu l'a arrêtée, et pourquoi.

```capture guide-address | Fiche d'une adresse
Le port qu'elle cherchait, ou le protocole quand il n'y a pas de port.
La règle du pare-feu qui l'a bloquée.
Combien de fois elle a essayé.
```
