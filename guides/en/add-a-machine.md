---
titre: Add a machine
resume: Mirador writes the command, you paste it on the machine, then you give your approval. The first metrics arrive within a minute.
fiche: In Mirador | Machines › Add a machine
fiche: On the machine | Root or administrator access
fiche: Network | A way out to port 9440
suite: get-alerts.html | Get the alerts | Choose where the messages go
suite: agents.html#mass-installation | Install on a whole fleet | Ansible, GPO, Intune
---
## Create the command

Give the machine a name and create the command. The site and the group can wait.

```capture guide-add-machine | Add a machine page
Keep this choice for a server, a VPS or a Raspberry Pi.
The name you will see everywhere in Mirador.
The command shows up here, with a token that works only once.
```

## Paste it on the machine

The agent is downloaded from your own server, and the script checks its fingerprint before installing it. It opens no port: the agent always makes the call.

```terminal Linux
$ curl -fsSL https://mirador.example.org:9440/api/agent/v1/install -o mirador-agent-install.sh
$ MIRADOR_JETON=mirador_enrol_… bash mirador-agent-install.sh --serveur https://mirador.example.org:9440
==> Downloading mirador-agent (amd64) from https://mirador.example.org:9440
==> systemd units
==> Waiting for startup

 mirador-agent {version} installed on web01 (mirador-server mode)

 The agent is waiting for approval: in the Mirador web interface, Machines page, approve 'web01'.
```

```terminal Windows
# In PowerShell, opened as administrator
> $ProgressPreference='SilentlyContinue'; Invoke-WebRequest -UseBasicParsing https://mirador.example.org:9440/api/agent/v1/install/windows -OutFile mirador-agent-install.ps1
> $env:MIRADOR_JETON='mirador_enrol_…'; powershell -ExecutionPolicy Bypass -File .\mirador-agent-install.ps1 -Serveur https://mirador.example.org:9440
```

```terminal FreeBSD
# curl is required: pkg install curl
$ curl -fsSL https://mirador.example.org:9440/api/agent/v1/install/freebsd -o mirador-agent-install-freebsd.sh
$ env MIRADOR_JETON=mirador_enrol_… sh mirador-agent-install-freebsd.sh --serveur https://mirador.example.org:9440
```

Three options that often help on Linux and FreeBSD:

| Option | What it does |
|---|---|
| `--sans-logs` | Sends the metrics but not the logs |
| `--proxy URL` | Goes out through your proxy |
| `--ca FILE` | Accepts a certificate signed by your own authority |

## Give your approval

The machine asks to join. Check its name and address, then approve. Until you say so, it cannot send anything.

```capture guide-approve | Machines page, with a machine asking to join
Click here to check the request and accept it.
```

> **The machine does not show up?**
>
> On the machine, `journalctl -u mirador-agent -n 40` shows what is stuck. It is almost always a closed way out to port 9440, or a certificate the machine does not know.
