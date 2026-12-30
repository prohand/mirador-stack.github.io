---
titre: Brancher CrowdSec
resume: Vous avez déjà CrowdSec ? Mirador montre ses alertes et ses bannissements, et vous laisse bannir ou débannir sans ouvrir un terminal.
fiche: Dans Mirador | Réglages › Fonctions › CrowdSec
fiche: Il vous faut | Un CrowdSec qui tourne, et un accès à sa machine
suite: voir-les-attaques.html | Voir qui vous attaque | La carte, toutes sources réunies
suite: aide-cybersecurite.html#crowdsec | L'aide de CrowdSec | La recherche, les mesures, plusieurs serveurs
---
## Créer un compte pour Mirador

Mirador se connecte à CrowdSec avec un compte à lui. Sur la machine où tourne CrowdSec, choisissez un long mot de passe et lancez l'une de ces commandes.

```terminal Sur la machine
sudo cscli machines add mirador --password 'VOTRE-MOT-DE-PASSE' -f /dev/null
```
```terminal Dans Docker
docker exec crowdsec cscli machines add mirador --password 'VOTRE-MOT-DE-PASSE' -f /dev/null
```

> **Gardez la fin de la commande**
>
> Sans `-f /dev/null`, la commande écrase les identifiants que CrowdSec utilise pour lui-même.

## Donner l'adresse à Mirador

Ouvrez Réglages › Fonctions et cliquez sur CrowdSec. Si vous en avez plusieurs, ajoutez-les un par un, dix au plus.

```capture guide-crowdsec-setup | Page CrowdSec, onglet Réglages
L'adresse de l'API de CrowdSec, sur le port 8080 en général. Cochez « Réseau privé » si elle est sur votre réseau ou dans Docker.
Le mot de passe choisi à l'étape d'avant. Il est gardé chiffré et n'est plus jamais affiché.
Mirador essaie la connexion avant d'enregistrer.
```

Si les deux tournent dans Docker sur la même machine, mettez-les sur le même réseau Docker et écrivez `http://crowdsec:8080`. Sinon, passez par votre réseau local ou un VPN. N'ouvrez pas cette API sur Internet.

## Regarder ce qui se passe

La page CrowdSec est maintenant dans le menu, sous Réseau.

```capture guide-crowdsec | CrowdSec, vue d'ensemble
Le chiffre du jour, comparé à la veille.
Ce qui mérite un coup d'œil : une adresse qui revient après chaque bannissement, ou une attaque nouvelle chez vous.
```

## Bannir une adresse

Dans l'onglet Bannissements, donnez l'adresse et la durée. Un /24 ou un /64 marche aussi.

```capture guide-crowdsec-ban | Onglet Bannissements
L'adresse à bannir. La même case existe sur la fiche de chaque adresse.
CrowdSec reçoit l'ordre tout de suite, et vos bouncers l'appliquent.
```

Vous ne pouvez pas vous enfermer dehors : Mirador refuse de bannir vos machines, votre propre adresse et ce qui est en liste blanche.

Pour débannir, cochez l'adresse dans la liste. Si elle recommence, CrowdSec la bannira de nouveau. Quand c'est une adresse de confiance, ajoutez-la plutôt à une liste blanche.
