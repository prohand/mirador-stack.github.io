---
titre: Keep your machines and Mirador up to date
menu: Keep everything up to date
resume: Your machines' packages, the Mirador server, the agents: three places to look at, a few minutes a week.
fiche: In Mirador | Machines › System updates
fiche: You need | An administrator account and your 2FA code
suite: watch-backups.html | Watch your backups | Worth checking before a big update
suite: server-administration.html | Server commands | Install the update service, roll back
---
## Your machines' packages

Each agent checks the pending packages on its machine, every six hours at the latest. Security updates are counted separately, and the machines that have some come first.

```capture guide-packages | System updates page
“Per machine” to work server by server. “By package” to fix one flaw everywhere.
A machine that failed keeps its previous figures. The reason is written next to it.
The list of packages, with the command to copy.
```

Mirador doesn't run anything on your machines. You copy the command and run it when it suits you. The “Reboot” column then tells you whether a restart is needed.

## The Mirador server

Always start with the server, the agents come after. In Settings › Server update, a new version is offered as soon as it is published.

```capture guide-server-update | Server update page
The code is asked for every time, even in admin mode.
The interface goes away for a minute or two, then the page comes back by itself.
The next step, once the server is up to date.
```

Before changing version, the service checks the signature and copies the database. If the new version doesn't start within three minutes, it puts the old one back.

> **No button?**
>
> The `mirador-maj-serveur` service has to be installed once on the machine that hosts Mirador. The page tells you so and links to the steps. Without it, pull the new image and restart the container.

## The agents

Go to Machines › Agents. Try one machine first, ideally one that nobody will miss.

```capture guide-agents-update | Agent updates page
The server downloads the version and checks its signature.
A single machine installs it. If it stops responding within ten minutes, it goes back to the old version by itself.
When the test is good, all the others follow.
```

Only agents installed with automatic updates are updated this way. For the others, run the install command again.
