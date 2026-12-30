---
titre: Connect CrowdSec
resume: Already running CrowdSec? Mirador shows its alerts and bans, and lets you ban or unban without opening a terminal.
fiche: In Mirador | Settings › Features › CrowdSec
fiche: You need | A running CrowdSec, and access to its machine
suite: see-attacks.html | See who is attacking you | The map, all sources together
suite: help-cybersecurity.html#crowdsec | Help on CrowdSec | Search, metrics, several servers
---
## Create an account for Mirador

Mirador connects to CrowdSec with its own account. On the machine running CrowdSec, pick a long password and run one of these commands.

```terminal On the machine
sudo cscli machines add mirador --password 'YOUR-PASSWORD' -f /dev/null
```
```terminal In Docker
docker exec crowdsec cscli machines add mirador --password 'YOUR-PASSWORD' -f /dev/null
```

> **Keep the end of the command**
>
> Without `-f /dev/null`, the command overwrites the credentials CrowdSec uses for itself.

## Give Mirador the address

Open Settings › Features and click CrowdSec. If you have several, add them one by one, ten at most.

```capture guide-crowdsec-setup | CrowdSec page, Settings tab
The address of CrowdSec's API, usually on port 8080. Tick “Private network” if it is on your network or in Docker.
The password you chose in the previous step. It is stored encrypted and never shown again.
Mirador tries the connection before saving.
```

If both run in Docker on the same machine, put them on the same Docker network and write `http://crowdsec:8080`. Otherwise, go through your local network or a VPN. Don't open this API to the Internet.

## See what is going on

The CrowdSec page is now in the menu, under Network.

```capture guide-crowdsec | CrowdSec overview
Today's figure, compared with the day before.
What deserves a look: an address that comes back after every ban, or an attack that is new to you.
```

## Ban an address

In the Bans tab, enter the address and the duration. A /24 or a /64 works too.

```capture guide-crowdsec-ban | Bans tab
The address to ban. The same box is on every address's own page.
CrowdSec gets the order right away, and your bouncers apply it.
```

You can't lock yourself out: Mirador refuses to ban your machines, your own address and anything on an allowlist.

To unban, tick the address in the list. If it starts again, CrowdSec will ban it again. When it is an address you trust, add it to an allowlist instead.
