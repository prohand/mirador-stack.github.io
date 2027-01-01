---
titre: Tenir vos machines et Mirador à jour
menu: Tenir tout à jour
resume: Les paquets de vos machines, le serveur Mirador, les agents : trois endroits à regarder, quelques minutes par semaine.
fiche: Dans Mirador | Machines › Mises à jour système
fiche: Il vous faut | Un compte administrateur et votre code 2FA
suite: suivre-les-sauvegardes.html | Suivre ses sauvegardes | À vérifier avant une grosse mise à jour
suite: administration-serveur.html | Les commandes du serveur | Installer le service de mise à jour, revenir en arrière
---
## Les paquets de vos machines

Chaque agent regarde les paquets en attente sur sa machine, toutes les six heures au plus tard. Les mises à jour de sécurité sont comptées à part, et les machines qui en ont passent en premier.

```capture guide-packages | Page Mises à jour système
« Par machine » pour travailler serveur par serveur. « Par paquet » pour corriger une faille partout.
Une machine en échec garde ses anciens chiffres. La raison est écrite à côté.
La liste des paquets, avec la commande à copier.
```

Mirador ne lance rien sur vos machines. Vous copiez la commande et vous l'exécutez quand cela vous arrange. La colonne « Redémarrage » vous dit ensuite s'il faut redémarrer.

## Le serveur Mirador

Commencez toujours par le serveur, les agents passent après. Dans Réglages › Mise à jour du serveur, la nouvelle version est proposée dès qu'elle est publiée.

```capture guide-server-update | Page Mise à jour du serveur
Le code est demandé à chaque fois, même en mode administration.
L'interface se coupe une à deux minutes, puis la page revient seule.
L'étape suivante, une fois le serveur à jour.
```

Avant de changer de version, le service vérifie la signature et copie la base. Si la nouvelle version ne démarre pas en trois minutes, il remet l'ancienne.

> **Le bouton n'est pas là ?**
>
> Il faut installer une fois le service `mirador-maj-serveur` sur la machine qui héberge Mirador. La page vous le dit et donne le lien vers la marche à suivre. Sans lui, téléchargez la nouvelle image et redémarrez le conteneur.

## Les agents

Allez dans Machines › Agents. Essayez d'abord sur une seule machine, de préférence une qui ne gênera personne.

```capture guide-agents-update | Page Mises à jour des agents
Le serveur télécharge la version et vérifie sa signature.
Une seule machine l'installe. Si elle ne répond plus au bout de dix minutes, elle revient seule à l'ancienne version.
Quand l'essai est bon, toutes les autres suivent.
```

Seuls les agents installés avec la mise à jour automatique se mettent à jour ainsi. Pour les autres, relancez la commande d'installation.
