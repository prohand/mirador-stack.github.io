---
titre: Chercher dans les logs
resume: Les logs de toutes vos machines et de vos conteneurs sont au même endroit. Retrouvez une erreur sans ouvrir dix terminaux.
fiche: Dans Mirador | Logs
fiche: Il vous faut | Au moins un agent installé
suite: recevoir-les-alertes.html | Recevoir les alertes | Choisir où elles arrivent
suite: aide-alertes.html | L'aide des alertes | Les réglages en détail
---
## Trouver les bonnes lignes

Ouvrez Logs et tapez un mot. Mirador cherche des mots entiers. Pour une phrase exacte, mettez-la entre guillemets : `"connection refused"`.

```capture guide-logs | Page Logs, recherche du mot « error » sur 6 heures
Un ou plusieurs mots. Le champ à côté retire ce qui vous gêne.
Garder seulement les erreurs, ou les avertissements avec.
Les messages presque identiques, comptés ensemble. Très utile quand un programme répète la même erreur mille fois.
Être prévenu la prochaine fois que ces lignes arrivent.
```

Sur le graphique, glissez la souris pour zoomer sur le moment qui vous intéresse. La liste suit.

## Partir d'une alerte

Vous avez reçu une alerte et vous voulez savoir ce qui se passait à ce moment-là ? Ouvrez la fiche de l'alerte ou celle de la machine : les logs de la même période y sont déjà, à côté des courbes.

## Être prévenu la prochaine fois

Quand une recherche vous montre un vrai problème, transformez-la en alerte. Cliquez sur « Alerter », puis « Alerter sur cette recherche ».

```capture guide-log-alert | Une alerte à partir de la recherche
Combien de lignes il faut pour déclencher l'alerte, et en combien de temps. Chaque machine a son propre compte.
La gravité. Elle décide aussi de la façon dont vous êtes prévenu.
```

L'alerte compte les lignes qui arrivent à partir de maintenant. Les anciennes ne la déclenchent pas.

> **Une recherche que vous refaites souvent ?**
>
> Enregistrez-la avec « ★ Recherches ». Vous y trouverez aussi quelques recherches toutes prêtes, comme les erreurs système des dernières 24 heures.
