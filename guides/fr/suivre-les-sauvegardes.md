---
titre: Suivre ses sauvegardes
resume: Une sauvegarde qui rate ne fait pas de bruit. Mirador regarde à votre place, et vous prévient en cas d'échec, de retard ou de taille bizarre.
fiche: Dans Mirador | Infrastructure › Sauvegardes
fiche: Déjà reconnus | Proxmox, restic, borg, Veeam…
suite: sauvegarde-restauration.html | Sauvegarder Mirador lui-même | Copies chiffrées et restauration
suite: recevoir-les-alertes.html | Recevoir les alertes | Pour être prévenu le matin même
---
## Voir ce qui a raté

Les problèmes sont en haut. Une ligne par sauvegarde, quel que soit l'outil.

```capture guide-backups | Page Sauvegardes
Le nombre à regarder ce matin. S'il est à zéro, vous pouvez passer à autre chose.
Le message d'erreur de l'outil, sans aller fouiller dans ses logs.
La sauvegarde aurait dû tourner, et elle n'a pas donné de nouvelles.
```

Mirador regarde aussi la durée et la taille. Une sauvegarde de 2 Go au lieu de 6 a peut-être « réussi », mais elle mérite un coup d'œil.

Cliquez sur les petits carrés d'une sauvegarde : vous voyez ses dernières exécutions, et pourquoi l'une d'elles est orange.

## Suivre ce que Mirador a trouvé

En bas de la page, Mirador propose les sauvegardes qu'il a reconnues. Tant que vous ne les suivez pas, elles ne préviennent de rien.

```capture guide-backups-detected | Sauvegardes détectées
Cochez celles qui comptent pour vous.
« Suivre la sélection » : Mirador les attend alors chaque jour, avec 2 heures de marge.
Une sauvegarde à part, une fois par semaine par exemple ? « Suivre » règle sa fréquence.
```

Une sauvegarde Proxmox envoyée à votre Proxmox Backup Server est vue des deux côtés. Mirador range alors la deuxième dans « Déjà couvertes ».

## Trouver ce qui n'est pas sauvegardé

C'est souvent là que se cachent les mauvaises surprises : la VM ajoutée en vitesse un vendredi, et jamais mise dans un travail de sauvegarde.

```capture guide-coverage | Onglet Couverture
L'onglet Couverture liste les VM et les machines sans aucune sauvegarde connue.
Cette machine n'en a pas besoin ? Dites-le ici, avec la raison, et elle sort de la liste.
```

## Ajouter un outil que Mirador ne connaît pas

Cliquez sur « Ajouter une sauvegarde ». Mirador vous donne une adresse secrète, que votre script appelle quand il a fini. C'est le même principe que Healthchecks.io.

```terminal
$ if ./ma-sauvegarde.sh; then curl -fsS "$ADRESSE"; else curl -fsS "$ADRESSE/fail"; fi
```

Pas d'appel à l'heure prévue ? Mirador considère que la sauvegarde est en retard, et vous le dit.

> **Mirador regarde, il ne touche à rien**
>
> Il ne lance pas les sauvegardes et ne restaure rien. Pensez à faire un vrai essai de restauration de temps en temps : l'onglet Essais garde la date et vous la rappelle.
