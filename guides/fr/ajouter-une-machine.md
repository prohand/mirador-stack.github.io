---
titre: Ajouter une machine
resume: Mirador écrit la commande, vous la collez sur la machine, puis vous donnez votre accord. Les premières mesures arrivent dans la minute.
fiche: Dans Mirador | Machines › Ajouter une machine
fiche: Sur la machine | Un accès root ou administrateur
fiche: Réseau | Une sortie vers le port 9440
suite: recevoir-les-alertes.html | Recevoir les alertes | Choisir où partent les messages
suite: agents.html#installation-en-masse | Installer sur tout un parc | Ansible, GPO, Intune
---
## Créer la commande

Donnez un nom à la machine et créez la commande. Le site et le groupe peuvent attendre.

```capture guide-add-machine | Page Ajouter une machine
Pour un serveur, un VPS ou un Raspberry, gardez ce choix.
Le nom que vous verrez partout dans Mirador.
La commande s'affiche ici, avec un jeton qui ne sert qu'une fois.
```

## La coller sur la machine

L'agent se télécharge depuis votre serveur, et le script vérifie son empreinte avant de l'installer. Il n'ouvre aucun port : c'est toujours lui qui appelle.

```terminal Linux
$ curl -fsSL https://mirador.example.org:9440/api/agent/v1/install -o mirador-agent-install.sh
$ MIRADOR_JETON=mirador_enrol_… bash mirador-agent-install.sh --serveur https://mirador.example.org:9440
==> Téléchargement de mirador-agent (amd64) depuis https://mirador.example.org:9440
==> Unités systemd
==> Attente du démarrage

 mirador-agent {version} installé sur web01 (mode mirador-server)

 L'agent attend son approbation : dans l'interface de Mirador, page Machines, approuver « web01 ».
```

```terminal Windows
# Dans PowerShell, ouvert en administrateur
> $ProgressPreference='SilentlyContinue'; Invoke-WebRequest -UseBasicParsing https://mirador.example.org:9440/api/agent/v1/install/windows -OutFile mirador-agent-install.ps1
> $env:MIRADOR_JETON='mirador_enrol_…'; powershell -ExecutionPolicy Bypass -File .\mirador-agent-install.ps1 -Serveur https://mirador.example.org:9440
```

```terminal FreeBSD
# curl est nécessaire : pkg install curl
$ curl -fsSL https://mirador.example.org:9440/api/agent/v1/install/freebsd -o mirador-agent-install-freebsd.sh
$ env MIRADOR_JETON=mirador_enrol_… sh mirador-agent-install-freebsd.sh --serveur https://mirador.example.org:9440
```

Trois options qui servent souvent sous Linux et FreeBSD :

| Option | Ce qu'elle fait |
|---|---|
| `--sans-logs` | Envoie les mesures, mais pas les logs |
| `--proxy URL` | Passe par votre proxy pour sortir |
| `--ca FICHIER` | Accepte un certificat signé par votre propre autorité |

## Donner votre accord

La machine demande à entrer. Regardez son nom et son adresse, puis approuvez. Tant que vous n'avez rien dit, elle ne peut rien envoyer.

```capture guide-approve | Page Machines, avec une machine qui demande à entrer
Un clic ici pour vérifier la demande et l'accepter.
```

> **La machine n'apparaît pas ?**
>
> Sur la machine, `journalctl -u mirador-agent -n 40` montre ce qui bloque. C'est presque toujours une sortie fermée vers le port 9440, ou un certificat que la machine ne connaît pas.
