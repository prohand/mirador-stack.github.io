---
titre: Surveiller un site, un port ou un appareil
menu: Surveiller un site
resume: Un site qui affiche une erreur, un port fermé, une imprimante éteinte : une sonde essaie à votre place, toute la journée.
fiche: Dans Mirador | Sondes
fiche: Il vous faut | Un compte administrateur
suite: recevoir-les-alertes.html | Recevoir les alertes | Pour être prévenu quand une sonde échoue
suite: aide-reseau-sondes.html | Tout sur les sondes | Fréquence, lenteur, ping, chemin réseau
---
## Créer la sonde

Dans Sondes, cliquez sur « + Ajouter une sonde ». Pour un site, choisissez « Page web » et donnez l'adresse que vos visiteurs utilisent.

```capture guide-probe-add | Ajouter une sonde, type « Page web »
Le type de sonde. « Depuis une machine » propose les ports déjà trouvés par l'agent, il n'y a plus qu'à cocher.
L'adresse de la page.
Un mot qui se trouve toujours dans la page. Un site en panne répond parfois quand même, avec une page d'erreur.
Mirador fait un premier essai tout de suite et vous montre le résultat.
```

> **D'où part l'essai ?**
>
> Par défaut, du serveur Mirador : c'est ce qu'il faut pour un site public. Pour un NAS ou une box sur votre réseau, ouvrez « Options » et choisissez votre collecteur. Le serveur refuse les adresses privées.

## Lire la page Sondes

Au-delà de trente sondes, elles sont rangées par machine, avec celles qui échouent en premier.

```capture guide-probes | Page Sondes, une sonde en échec
Les dernières 24 heures. Chaque trait rouge est un moment où la sonde a échoué.
Vous venez de réparer ? Relancez l'essai sans attendre le suivant.
Pour ajouter une autre sonde.
```

Cliquez sur le nom d'une sonde pour voir la courbe de ses temps de réponse et la raison du dernier échec.

## Savoir quand vous serez prévenu

Vous n'avez pas de règle à créer. Une alerte part après deux essais ratés de suite, le second environ 20 secondes après le premier. Une autre part quand la réponse reste trop lente pendant cinq minutes.

Pendant des travaux, mettez la sonde en pause depuis sa fiche. Elle garde ses réglages et son historique.
