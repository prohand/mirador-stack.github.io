---
titre: Install the server
resume: Allow about ten minutes. You end up with a web page over HTTPS, a protected account, and a server ready for your machines.
fiche: You need | Linux with Docker
fiche: A DNS name | that points to the machine
fiche: Open ports | 443 and 9440
suite: add-a-machine.html | Add a machine | The next step, and the quickest one
suite: quickstart.html | Installation in detail | Local network without a public name, company certificate
---
## Prepare the files

Get the repository and move to the right folder.

```terminal
$ git clone https://github.com/prohand/mirador-stack.git
$ cd mirador-stack/deploy/demarrage-rapide
$ cp .env.exemple .env
```

Then open two files in your editor. In `.env`, set the version to run and your time zone:

```terminal
MIRADOR_IMAGE=ghcr.io/prohand/mirador-server:{version}
TZ=Europe/London
```

In `server.conf`, change a single line, the one with your DNS name:

```terminal
MIRADOR_TLS_AUTO=mirador.example.org
```

Port 443 is for the web interface and the certificate. Port 9440 is for the agents.

## Create the secret key

This key encrypts the stored passwords and the backups. The permissions are strict because the server does not run as root.

```terminal
$ mkdir -p secrets && openssl rand -base64 32 > secrets/mirador_cle
$ sudo chown 65532:65532 secrets/mirador_cle server.conf
$ sudo chmod 0400 secrets/mirador_cle server.conf
```

> **Keep a copy of this key somewhere else**
>
> Put it in your password manager right away. If you lose it, no backup can be restored.

## Start it

The first start fetches the certificate, which takes a few seconds.

```terminal
$ docker compose up -d
$ docker compose ps
```

You should read `healthy` in the status column. If not, `docker compose logs --tail 30 mirador-server` tells you why. Most of the time the DNS name points elsewhere, or port 443 is closed.

## Create your account

The server wrote a token in its log. It works only once.

```terminal
$ docker logs mirador-server 2>&1 | grep mirador_premier_
```

Open `https://mirador.example.org/first-admin` and fill in the form.

```capture guide-first-account | First account form
Paste the token from the log here.
Pick your name. The password needs at least 12 characters.
Once the account exists, you set up 2FA with your phone.
```

## Answer the assistant

It asks a few questions, then leaves you alone. You can change everything later in the settings.

```capture guide-setup | First start assistant
Your language, and your time zone so that the times are right.
The address you open in your browser, and the one the agents use, with port 9440.
```

Then tick what you really have: Docker, UPS units, web traffic… The rest disappears from the menus.
