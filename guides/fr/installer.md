---
titre: Installer le serveur
resume: Comptez une dizaine de minutes. À la fin, vous avez une page web en HTTPS, un compte protégé, et un serveur prêt à recevoir vos machines.
fiche: Il vous faut | Linux avec Docker
fiche: Un nom DNS | qui pointe sur la machine
fiche: Ports ouverts | 443 et 9440
suite: ajouter-une-machine.html | Ajouter une machine | L'étape d'après, et la plus rapide
suite: demarrage-rapide.html | L'installation en détail | Réseau local sans nom public, certificat d'entreprise
---
## Préparer les fichiers

Récupérez le dépôt et placez-vous dans le bon dossier.

```terminal
$ git clone https://github.com/prohand/mirador-stack.git
$ cd mirador-stack/deploy/demarrage-rapide
$ cp .env.exemple .env
```

Ouvrez ensuite deux fichiers avec votre éditeur. Dans `.env`, indiquez la version à lancer et votre fuseau horaire :

```terminal
MIRADOR_IMAGE=ghcr.io/prohand/mirador-server:{version}
TZ=Europe/Paris
```

Dans `server.conf`, une seule ligne à changer, celle de votre nom DNS :

```terminal
MIRADOR_TLS_AUTO=mirador.example.org
```

Le port 443 sert à l'interface et au certificat. Le port 9440 sert aux agents.

## Créer la clé secrète

Cette clé chiffre les mots de passe enregistrés et les sauvegardes. Les droits sont stricts, car le serveur ne tourne pas en root.

```terminal
$ mkdir -p secrets && openssl rand -base64 32 > secrets/mirador_cle
$ sudo chown 65532:65532 secrets/mirador_cle server.conf
$ sudo chmod 0400 secrets/mirador_cle server.conf
```

> **Gardez une copie de cette clé ailleurs**
>
> Mettez-la tout de suite dans votre gestionnaire de mots de passe. Si vous la perdez, aucune sauvegarde ne pourra être restaurée.

## Démarrer

Le premier démarrage va chercher le certificat, cela prend quelques secondes.

```terminal
$ docker compose up -d
$ docker compose ps
```

Vous devez lire `healthy` dans la colonne d'état. Sinon, `docker compose logs --tail 30 mirador-server` vous dit pourquoi. Le plus souvent, le nom DNS pointe ailleurs ou le port 443 est fermé.

## Créer votre compte

Le serveur a écrit un jeton dans son journal. Il ne sert qu'une fois.

```terminal
$ docker logs mirador-server 2>&1 | grep mirador_premier_
```

Ouvrez `https://mirador.example.org/first-admin` et remplissez le formulaire.

```capture guide-first-account | Formulaire du premier compte
Collez ici le jeton du journal.
Choisissez votre nom. Le mot de passe fait 12 caractères au moins.
Une fois le compte créé, vous réglez la 2FA avec votre téléphone.
```

## Répondre à l'assistant

Il pose quelques questions, puis vous laisse tranquille. Tout peut se changer plus tard dans les réglages.

```capture guide-setup | Assistant de premier démarrage
Votre langue, et votre fuseau horaire pour que les heures soient justes.
L'adresse que vous ouvrez dans votre navigateur, et celle que les agents utilisent, avec le port 9440.
```

Cochez ensuite ce que vous avez vraiment : Docker, onduleurs, trafic web… Le reste disparaît des menus.
