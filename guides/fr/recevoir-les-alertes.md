---
titre: Recevoir les alertes
resume: Au début, Mirador calcule les alertes mais n'envoie rien. Vous avez le temps de voir si elles vous conviennent, puis vous ouvrez les vannes.
fiche: Dans Mirador | Réglages › Notifications
fiche: Il vous faut | Un compte administrateur
suite: voir-les-attaques.html | Voir qui vous attaque | La carte, et le bouton pour bloquer
suite: administration-serveur.html | Les silences en ligne de commande | Pour vos scripts de maintenance
---
## Regarder ce qui sortirait

Ouvrez la page Alertes. Tout ce qui est là vous aurait été envoyé. Si une alerte ne vous sert à rien, c'est le bon moment pour la régler.

```capture guide-alerts | Page Alertes, rangée par machine
Vous vous en occupez ? Ouvrez ce menu et choisissez une durée en face d'« Acquitter » : Mirador arrête de vous la rappeler.
Vous intervenez sur la machine ? Une heure de silence pour toutes ses alertes.
Ce qui est déjà passé, avec les heures.
```

Une alerte sonne trop tôt ? Ouvrez-la et cliquez sur « Régler ». Vous changez son seuil pour cette machine, pour son groupe ou pour tout le parc.

## Choisir où partent les messages

Un seul canal suffit pour commencer. Telegram est le plus rapide à régler, et vous pouvez en ajouter un second qui prend le relais si le premier tombe.

```capture guide-channels | Page Notifications
Cliquez sur le canal de votre choix : Telegram, l'application, un mail…
Quand le message de test est arrivé chez vous, activez l'envoi.
```

## Tester avant de compter dessus

Chaque canal a son bouton « Tester ». Attendez de voir le message sur votre téléphone, puis cliquez sur « Activer l'envoi ». Le mode ombre s'arrête, et les prochaines alertes partent pour de bon.

> **Prévoyez une panne de Mirador lui-même**
>
> Si le serveur s'arrête, il ne peut plus vous prévenir. Le heartbeat, plus bas sur la même page, envoie un signe de vie à un service extérieur qui sonne à sa place.
