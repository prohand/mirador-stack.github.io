#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Pages d'accueil du site : index.html (anglais) et fr/index.html (français).

Usage : python3 outils/construire-accueil.py

Un seul gabarit, deux tables de textes : les deux langues gardent la même
structure. Modifier les textes ici, puis relancer le script.
"""
import os

from commun import DEPOT, GITHUB_SVG, MOTS, SCRIPT_REDIRECTION, URL, docs, entete, jumelles, partage, pied
from scene import scene

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

T = {
    "en": {
        "titre": "mirador-stack — lightweight, self-hosted monitoring for Linux, Windows and FreeBSD",
        "description": "Metrics, logs, alerts, notifications and dashboards in one small Go server. Agents that open no port. Self-hosted, free software (GPL-3.0).",
        "og_titre": "mirador-stack — monitoring that fits in one small server",
        "saut": "Skip to content", "muette": "silent",
        "h1": 'Monitoring that fits in one small server',
        "sous": "Metrics, logs, alerts, notifications and dashboards for your Linux, Windows and FreeBSD machines, in a single Go binary. Agents push over HTTPS and never open a port.",
        "b_demarrer": "Get started", "b_docs": "Read the docs", "b_nouveautes": "See what's new in the latest version",
        "alt_principale": "mirador overview: machines, alerts and resource usage at a glance",
        "chiffres": [("&lt;&nbsp;256&nbsp;MiB", "server memory, 50 machines"), ("&lt;&nbsp;30&nbsp;MiB", "per agent"), ("0", "ports opened by agents"), ("5&nbsp;→&nbsp;1,500", "machines per server")],
        "pq_h2": "One server instead of five",
        "pq_p": "A classic monitoring stack is five tools to install, secure, upgrade and back up. mirador does the same job in one process, with a memory budget you can hold in your head.",
        "pile_entetes": ("You need", "Usually", "Here"),
        "pile": [("Time-series database", "Prometheus, VictoriaMetrics"), ("Log store", "Loki, Elasticsearch"), ("Dashboards", "Grafana"), ("Alert engine", "vmalert, rules"), ("Alert routing", "Alertmanager")],
        "un_p": "One binary, one configuration, one backup. Metrics are queried in PromQL, updates are signed.",
        "f_h2": "Everything you look at, in one place",
        "f_p": "Built for the people who run the servers: clear pages that update themselves, sensible defaults, and nothing to assemble.",
        "c_machines": ("Everything about a machine on one page", "CPU, memory, disks, network, services, containers, pending updates and logs, live and over months, with the alerts that concern it. When a disk fills up, you see which folder has grown since yesterday.", "Machine page with live CPU, memory, network and disk charts"),
        "c_ombre": ("Shadow mode: check first, notify later", "At the start, alerts are computed and listed but nothing is sent. Turn notifications on once the alerts look right."),
        "c_logs": ("Logs next to the metrics", "journald, Docker and Windows event logs, searched by machine, level or text. New patterns are flagged; secrets are masked before sending. An alert opens the logs that triggered it.", "Log search with histogram and levels"),
        "c_alertes": ("Alerts that do not wake you for nothing", "PromQL rules with silences, maintenance windows, dependencies and grouping. A slow VPS? The alert says when the provider is taking the CPU. Import your Prometheus and vmalert rules.", "Alerts grouped by machine"),
        "c_reseau": ("The network, drawn on its own", "Subnets, hypervisors and their guests, switch ports: the map is built from what the agents and the LAN collector already see. Unknown devices stand out.", "Network map: subnets, machines and unknown devices"),
        "c_canaux": ("Where your team already is", "One rule, the channels of your choice, by severity. Every page is made for the phone too.", "Overview on a phone", "Probes on a phone"),
        "canaux": ["E-mail", "Telegram", "ntfy", "Gotify", "Discord", "Slack", "Microsoft Teams", "Matrix", "Pushover", "Webhooks", "Olvid", "Web push"],
        "c_sondes": ("Services tested as a user would", "HTTP(S), TCP, ping and DNS probes, from the server or from inside your network: response, expected text, delay and certificate expiry. Services found on the LAN become probes in one click.", "Probes page: state, response time and 24 h uptime of each service"),
        "c_statut": ("A status page to share", "The state of the applications you pick, 90 days of availability and recent incidents, at a secret address and with no account. It never shows a machine name, an IP address or a log.", "Public status page: services and 90 days of availability"),
        "c_web": ("What your web servers really receive", "nginx, Apache, Traefik, Caddy, HAProxy and Nginx Proxy Manager access logs read by the agent: requests, errors, response times (p95) and volume per site, live and over 7 days, on interactive charts, with rankings kept for 30 days. Optional module.", "Live web traffic: requests per second by response code, p95 and sent rate"),
        "c_requetes": ("Every request, live", "Filter by machine, site, code, method, path, client, country or slowness. Create an alert from a filter, or block an address with ready-to-copy nft or iptables commands.", "Live list of HTTP requests with filters"),
        "c_cyber": ("What to fix first, for security", "Vulnerabilities already exploited, root SSH access, ports open to the Internet, suspicious logins, forgotten accounts, mailboxes still open after someone leaves: most serious first, with what to do. Each Linux machine gets a score out of 100. Read only: nothing is changed on your machines.", "Cybersecurity page: items to handle, most serious first"),
        "c_mail": ("Your mail server too", "mailcow and Stalwart: messages, queue, mailboxes, SPF, DKIM and DMARC, with charts, and alerts for a possibly stolen password, an attack or a new forward to the outside. Message contents are never stored. Optional module.", "Mail page: messages, queue and filters"),
        "c_attaques": ("Attacks, live on a map", ("Where attacks come from, what your firewalls stopped and what reached a service: SSH, mail, websites. A big-screen view shows them as they arrive, to leave on a wall. One click on a country, and you can block one of its networks. One click on an address, and you see which firewall, port and rule stopped it.", "You are told when a machine is under attack on SSH, or if an intruder leaves a trace on a Linux machine: a program started from a temporary folder, a hidden account with root rights, a sensitive file that changes. Every 15 minutes, and file contents never leave the machine."), "Attacks tab: world map of attacks by country, and number of addresses that got through the firewall"),
        "c_crowdsec": ("CrowdSec, without another interface", ("Who attacks, from which country, and who is banned right now: the alerts and bans of up to ten CrowdSec servers on one page. Ban or unban an address from there, with your 2FA code.", "You are told when CrowdSec stops answering or no longer sees anything. The metrics show the logs it reads without understanding them. Optional module."), "CrowdSec page: banned addresses, map of attacks by country and alerts over 7 days"),
        "c_domaines": ("Your domain names, watched", ("Expiry, registrar, transfer lock, DNS servers, SPF, DKIM, DMARC and website addresses, read once a day. A page per domain keeps it all together, with your own notes.", "You are told when a domain may have been transferred, when its DNS servers change, or when a website points to an unknown address. When mirador knows the fix, the DNS record is ready to copy."), "Domains page: what to do first, with the DNS record to copy, then the list of domains"),
        "c_sauvegardes": ("Every backup, whatever the tool", ("Proxmox VE and Backup Server, systemd timers, containers, Windows Server Backup and Veeam Agent are read by the agent; Veeam and Commvault servers by the LAN collector. Any other tool uses a ping URL compatible with Healthchecks.io.", "You are told about a failure, a delay, an unusual duration or size, and machines with no backup at all. A timeline shows past runs and those of the coming days."), "Backups page: tracked backups, last run, next run and status"),
        "c_outils": ("Backup tools", "Recognised by name, or through a ping URL (/start, /fail, size and file count)."),
        "c_virtu": ("Virtual machines, containers, databases", "Found by the agent, or by the collector for VMware: state, resources and snapshots. PostgreSQL, MySQL and MariaDB: connections, slow queries, replication and size. Redis, Valkey and MongoDB: memory, connections and replication. SQLite and DuckDB: size and growth."),
        "virtu": ["Proxmox VE", "VMware ESXi", "vCenter", "Hyper-V", "KVM (libvirt)", "Incus", "LXD", "systemd-nspawn", "Docker", "Podman"],
        "outils": ["Proxmox VE", "Proxmox Backup Server", "restic", "borg", "borgmatic", "kopia", "rclone", "rsync", "Duplicati", "pg_dump", "Windows Server Backup", "Veeam", "Commvault", "Hyper Backup", "Healthchecks.io"],
        "c_tableaux": ("Dashboards you edit in the browser", "Built-in dashboards for servers, containers and the fleet, your own with PromQL help as you type, wall screen mode.", "Linux servers dashboard"),
        "ap_id": "appearances", "ap_h2": "Pick the look you like",
        "ap_p": "Eight appearances, each with a day and a night version. Everyone picks their own in <em>My account</em>.",
        "ap_choix": "Appearance to show", "ap_jour": "Day", "ap_nuit": "Night", "ap_alt": "mirador overview, {nom} appearance, {mode}",
        "apparences": [("classique", "Classic"), ("ardoise", "Slate"), ("sobre", "Plain"), ("editorial", "Editorial"), ("boreal", "Boreal"), ("terminal", "Terminal"), ("prune", "Plum"), ("encre", "Ink")],
        "a_h2": "One command per machine, or one token for a thousand",
        "a_p": "Each machine enrols with a token and waits for your approval. For large fleets, a deployment token covers up to 10,000 machines through Ansible, a GPO or Intune. Devices without an agent are read by a LAN collector: SNMP (UPSes included), UniFi, syslog, NetFlow, Prometheus exporters and server management cards (iDRAC, iLO, IPMI); it also suggests probes for the services it finds.",
        "linux": ("Linux", "Any distribution with systemd: Debian, Ubuntu, RHEL, Rocky, Alma, Fedora, openSUSE, Arch… Pending updates from apt, dnf or zypper. SELinux handled.", ["amd64", "arm64", "armv7 · Raspberry Pi"]),
        "windows": ("Windows", "Server 2016 to 2025, Windows 10 and 11. A service under a virtual account with no admin rights. PowerShell, or an MSI for GPO and Intune.", ["amd64", "arm64", "MSI"]),
        "exemple": "mirador.example.org:9440",
        "ajout_h3": "The interface writes the commands for you",
        "ajout_p": "Linux, PowerShell, MSI, and the file to drop next to the MSI for a GPO. New machines then wait in <em>To approve</em>: one by one, or all at once. Behind a reverse proxy, the address has no port.",
        "ajout_liste": ["FreeBSD 14 and 15: POSIX sh script, rc.d service", "Outgoing HTTP(S) proxy (<code>--proxy</code>)", "Company certificate authority (<code>--ca</code>)", "Install scripts in English or French", "Signed automatic updates on Linux"],
        "s_h2": "Secure by default, not by option", "s_p": "The safe choice is the default one. Nothing to harden after the install.",
        "securite": [
            ("Mandatory 2FA", "TOTP or passkeys for every account, Argon2id passwords, login lock-out, single sign-on (OpenID Connect), read-only accounts limited to a site or a group."),
            ("Agents that only talk", "No listening port, no remote shell, no script in the configuration. Per-machine tokens, hashed, revocable, renewed on their own every 90 days."),
            ("Signed updates", "Ed25519 signatures for agents and server. Use the project's key, or build and sign with your own."),
            ("Encrypted at rest", "Secrets and backups are encrypted. Backups run on their own. The last one is read back every week, and the remote copies every month; restore is documented step by step."),
            ("Strict web interface", "Strict CSP with no inline script, CSRF protection, an audit log of every change, no external resource."),
            ("Checked in CI", "Race detector, fuzzing, gosec, govulncheck and a licence check, on Linux and on a real Windows. The interface is tried in Firefox and with Safari's engine."),
        ],
        "d_h2": "From a homelab to a company fleet",
        "d_p": "Measured with simulated agents: 600 series every 30 s and log lines from each machine, more than 70 alert rules, no error in any run.",
        "d_entetes": ["Machines", "Memory (max)", "CPU (average)", "Written to disk", "Advised container"],
        "d_lignes": [("50", "157 MB", "~1 % of a core", "~1.6 GB / day", "300 MB, 1 CPU (default)"), ("200", "397 MB", "4 %", "~7 GB / day", "768 MB, 1 CPU"),
                     ("500", "838 MB", "11 %", "~13 GB / day", "1.5 GB, 1 CPU"), ("1,500", "2.2 GB", "32 %", "~39 GB / day", "4 GB, 2 CPUs")],
        "d_note": "One organisation per server (no multi-tenant mode). Agents: under 30 MiB of memory and well under 1 % of a CPU core.",
        "g_h2": "Running in ten minutes",
        "g_p": "A Linux host with Docker, a DNS name pointing to it, ports 443 and 9440 open. mirador gets its own certificate, or sits behind your reverse proxy.",
        "etapes": [("Start the server", "Clone, set your DNS name, create the secret key, <code>docker compose up -d</code>."),
                   ("Create the first account", "Open <code>/first-admin</code> with the one-time token, set a password and 2FA."),
                   ("Follow the assistant", "Language, time zone and the modules you use. Everything else stays hidden."),
                   ("Add your machines", "<em>Machines › Add</em> gives the command to paste. Approve, and the data arrives.")],
        "g_liens": [("demarrage", "Quick start guide"), ("agents", "Installing agents"), ("distribution", "Official build or your own")],
        "code": [("git clone https://github.com/prohand/mirador-stack.git", ""), ("cd mirador-stack/deploy/demarrage-rapide", ""),
                 ("cp .env.exemple .env", ""), ("nano .env", "MIRADOR_IMAGE (version), TZ"), ("nano server.conf", "MIRADOR_TLS_AUTO=your.dns.name"),
                 ("mkdir -p secrets &amp;&amp; openssl rand -base64 32 &gt; secrets/mirador_cle", ""),
                 ("sudo chown 65532:65532 secrets/mirador_cle server.conf", ""), ("sudo chmod 0400 secrets/mirador_cle server.conf", ""),
                 ("docker compose up -d", ""), ("docker logs mirador-server 2&gt;&amp;1 | grep mirador_premier_", "one-time token")],
        "fin_h2": 'Free software, for good',
        "fin_p": "mirador-stack is released under the GNU GPL v3 or later. Run it, study it, change it and share it.",
        "fin_b1": "Source code", "fin_b2": "Releases",
        "pages": {"demarrage": "quickstart", "agents": "agents", "distribution": "distribution"},
    },
    "fr": {
        "titre": "mirador-stack — supervision légère et auto-hébergée pour Linux, Windows et FreeBSD",
        "description": "Métriques, logs, alertes, notifications et tableaux de bord dans un petit serveur Go. Des agents qui n'ouvrent aucun port. Auto-hébergé, logiciel libre (GPL-3.0).",
        "og_titre": "mirador-stack — toute la supervision dans un seul petit serveur",
        "saut": "Aller au contenu", "muette": "muette",
        "h1": 'Toute la supervision dans un seul petit serveur',
        "sous": "Métriques, logs, alertes, notifications et tableaux de bord pour vos machines Linux, Windows et FreeBSD, dans un seul binaire Go. Les agents envoient en HTTPS et n'ouvrent jamais de port.",
        "b_demarrer": "Démarrer", "b_docs": "Lire la documentation", "b_nouveautes": "Voir les nouveautés de la dernière version",
        "alt_principale": "Vue d'ensemble de mirador : machines, alertes et ressources d'un coup d'œil",
        "chiffres": [("&lt;&nbsp;256&nbsp;Mio", "de mémoire serveur, 50 machines"), ("&lt;&nbsp;30&nbsp;Mio", "par agent"), ("0", "port ouvert par les agents"), ("5&nbsp;→&nbsp;1&nbsp;500", "machines par serveur")],
        "pq_h2": "Un serveur au lieu de cinq",
        "pq_p": "Une supervision classique, c'est cinq outils à installer, sécuriser, mettre à jour et sauvegarder. mirador fait le même travail dans un seul processus, avec une consommation mémoire facile à prévoir.",
        "pile_entetes": ("Il faut", "D'habitude", "Ici"),
        "pile": [("Base de séries temporelles", "Prometheus, VictoriaMetrics"), ("Stockage des logs", "Loki, Elasticsearch"), ("Tableaux de bord", "Grafana"), ("Moteur d'alertes", "vmalert, règles"), ("Routage des alertes", "Alertmanager")],
        "un_p": "Un binaire, une configuration, une sauvegarde. Les métriques se lisent en PromQL, les mises à jour sont signées.",
        "f_h2": "Tout ce que vous regardez, au même endroit",
        "f_p": "Pensé pour ceux qui gèrent les serveurs : des pages claires qui se mettent à jour toutes seules, de bons réglages par défaut, rien à assembler.",
        "c_machines": ("Tout sur une machine, sur une seule page", "CPU, mémoire, disques, réseau, services, conteneurs, mises à jour en attente et logs, en direct et sur des mois, avec les alertes qui la concernent. Quand un disque se remplit, vous voyez quel dossier a grossi depuis hier.", "Page d'une machine avec les graphiques CPU, mémoire, réseau et disque en direct"),
        "c_ombre": ("Mode ombre : vérifier avant d'être notifié", "Au départ, les alertes sont calculées et listées, mais rien n'est envoyé. Activez les notifications quand elles vous conviennent."),
        "c_logs": ("Les logs à côté des métriques", "journald, Docker et journaux d'événements Windows, cherchés par machine, niveau ou texte. Nouveaux messages signalés ; secrets masqués avant l'envoi. Une alerte ouvre les logs qui l'ont déclenchée.", "Recherche dans les logs avec histogramme et niveaux"),
        "c_alertes": ("Des alertes qui ne réveillent pas pour rien", "Règles PromQL avec silences, fenêtres de maintenance, dépendances et regroupement. Un VPS lent ? L'alerte dit quand c'est l'hébergeur qui prend le processeur. Import de vos règles Prometheus et vmalert.", "Alertes regroupées par machine"),
        "c_reseau": ("Le réseau, dessiné tout seul", "Sous-réseaux, hyperviseurs et leurs invités, ports des switchs : le schéma vient de ce que les agents et le collecteur voient déjà. Les appareils inconnus ressortent.", "Schéma réseau : sous-réseaux, machines et appareils inconnus"),
        "c_canaux": ("Là où votre équipe se trouve déjà", "Une règle, les canaux de votre choix, selon la gravité. Chaque page est aussi faite pour le téléphone.", "Vue d'ensemble sur téléphone", "Sondes sur téléphone"),
        "canaux": ["E-mail", "Telegram", "ntfy", "Gotify", "Discord", "Slack", "Microsoft Teams", "Matrix", "Pushover", "Webhooks", "Olvid", "Notifications web"],
        "c_sondes": ("Vos services testés comme par un utilisateur", "Sondes HTTP(S), TCP, ping et DNS, depuis le serveur ou depuis votre réseau : réponse, texte attendu, délai et fin du certificat. Les services trouvés sur le réseau local deviennent des sondes en un clic.", "Page Sondes : état, temps de réponse et disponibilité sur 24 h de chaque service"),
        "c_statut": ("Une page de statut à partager", "L'état des applications choisies, leur disponibilité sur 90 jours et les incidents récents, à une adresse secrète et sans compte. Jamais de nom de machine, d'adresse IP ni de log.", "Page de statut publique : services et disponibilité sur 90 jours"),
        "c_web": ("Ce que vos serveurs web reçoivent vraiment", "Journaux d'accès de nginx, Apache, Traefik, Caddy, HAProxy et Nginx Proxy Manager lus par l'agent : requêtes, erreurs, temps de réponse (p95) et volume par site, en direct et sur 7 jours, avec des courbes interactives et des classements gardés 30 jours. Module à activer.", "Trafic web en direct : requêtes par seconde par code de réponse, p95 et débit envoyé"),
        "c_requetes": ("Chaque requête, en direct", "Filtres par machine, site, code, méthode, chemin, client, pays ou lenteur. Une alerte créée depuis un filtre, ou une adresse bloquée avec les commandes nft ou iptables prêtes à copier.", "Liste des requêtes HTTP en direct avec filtres"),
        "c_cyber": ("Quoi corriger d'abord, côté sécurité", "Failles déjà exploitées, SSH ouvert à root, ports visibles d'Internet, connexions suspectes, comptes oubliés, boîtes mail encore ouvertes après un départ : le plus grave d'abord, avec quoi faire. Chaque machine Linux a sa note sur 100. Lecture seule : rien n'est changé sur vos machines.", "Page Cybersécurité : points à traiter, le plus grave d'abord"),
        "c_mail": ("Votre serveur mail aussi", "mailcow et Stalwart : messages, file d'attente, boîtes, SPF, DKIM et DMARC, avec des graphiques, et une alerte si un mot de passe semble volé, en cas d'attaque ou de nouveau transfert vers l'extérieur. Le contenu des messages n'est jamais gardé. Module à activer.", "Page Messagerie : messages, file d'attente et filtres"),
        "c_attaques": ("Les attaques, en direct sur une carte", ("D'où viennent les attaques, ce que vos pare-feu ont arrêté et ce qui est arrivé jusqu'à un service : SSH, mails, sites web. Une vue grand écran les montre au fil de l'eau, à laisser au mur. Un clic sur un pays, et vous pouvez bloquer un de ses réseaux. Un clic sur une adresse, et vous voyez quel pare-feu, quel port et quelle règle l'ont arrêtée.", "Vous êtes prévenu quand une machine est attaquée sur SSH, ou si un pirate laisse une trace sur une machine Linux : programme lancé depuis un dossier temporaire, compte caché avec les droits de root, fichier sensible qui change. Toutes les 15 minutes, et le contenu des fichiers ne quitte jamais la machine."), "Onglet Attaques : carte du monde des attaques par pays, et nombre d'adresses qui ont passé le pare-feu"),
        "c_crowdsec": ("CrowdSec, sans une interface de plus", ("Qui attaque, depuis quel pays, et qui est banni en ce moment : les alertes et les bannissements de dix CrowdSec au plus, sur une seule page. Une adresse se bannit ou se débannit de là, avec votre code 2FA.", "Vous êtes prévenu si CrowdSec ne répond plus ou ne voit plus rien. Les mesures montrent les logs qu'il lit sans les comprendre. Module à activer."), "Page CrowdSec : adresses bannies, carte des attaques par pays et alertes sur 7 jours"),
        "c_domaines": ("Vos noms de domaine, surveillés", ("Expiration, bureau d'enregistrement, verrou de transfert, serveurs DNS, SPF, DKIM, DMARC et adresse des sites, lus une fois par jour. Une fiche par domaine réunit tout, avec vos notes.", "Vous êtes prévenu si un domaine est peut-être transféré, si ses serveurs DNS changent, ou si un site mène à une adresse inconnue. Quand mirador connaît la correction, la ligne DNS est prête à copier."), "Page Domaines : quoi faire d'abord, avec la ligne DNS à copier, puis la liste des domaines"),
        "c_sauvegardes": ("Toutes les sauvegardes, quel que soit l'outil", ("Proxmox VE et Backup Server, timers systemd, conteneurs, Windows Server Backup et Veeam Agent sont lus par l'agent ; les serveurs Veeam et Commvault, par le collecteur. Tout autre outil passe par une adresse de signal compatible Healthchecks.io.", "Vous êtes prévenu d'un échec, d'un retard, d'une durée ou d'une taille inhabituelle, et des machines sans aucune sauvegarde. Une chronologie montre les exécutions passées et celles des prochains jours."), "Page Sauvegardes : sauvegardes suivies, dernière et prochaine exécution, état"),
        "c_outils": ("Outils de sauvegarde", "Reconnus par leur nom, ou par une adresse de signal (/start, /fail, taille et nombre de fichiers)."),
        "c_virtu": ("Machines virtuelles, conteneurs, bases de données", "Trouvés par l'agent, ou par le collecteur pour VMware : état, ressources et instantanés. PostgreSQL, MySQL et MariaDB : connexions, requêtes lentes, copies et taille. Redis, Valkey et MongoDB : mémoire, connexions et copies. SQLite et DuckDB : taille et progression."),
        "virtu": ["Proxmox VE", "VMware ESXi", "vCenter", "Hyper-V", "KVM (libvirt)", "Incus", "LXD", "systemd-nspawn", "Docker", "Podman"],
        "outils": ["Proxmox VE", "Proxmox Backup Server", "restic", "borg", "borgmatic", "kopia", "rclone", "rsync", "Duplicati", "pg_dump", "Windows Server Backup", "Veeam", "Commvault", "Hyper Backup", "Healthchecks.io"],
        "c_tableaux": ("Des tableaux modifiables dans le navigateur", "Tableaux fournis pour les serveurs, les conteneurs et le parc, les vôtres avec une aide PromQL pendant la saisie, mode écran mural.", "Tableau de bord des serveurs Linux"),
        "ap_id": "apparences", "ap_h2": "L'apparence qui vous plaît",
        "ap_p": "Huit apparences, chacune de jour et de nuit. Chacun choisit la sienne dans <em>Mon compte</em>.",
        "ap_choix": "Apparence à montrer", "ap_jour": "Jour", "ap_nuit": "Nuit", "ap_alt": "Vue d'ensemble de mirador, apparence {nom}, {mode}",
        "apparences": [("classique", "Classique"), ("ardoise", "Ardoise"), ("sobre", "Sobre"), ("editorial", "Éditorial"), ("boreal", "Boréal"), ("terminal", "Terminal"), ("prune", "Prune"), ("encre", "Encre")],
        "a_h2": "Une commande par machine, ou un jeton pour mille",
        "a_p": "Chaque machine s'inscrit avec un jeton et attend votre approbation. Pour un grand parc, un jeton de déploiement couvre jusqu'à 10 000 machines, par Ansible, une GPO ou Intune. Les équipements sans agent sont lus par un collecteur du réseau local : SNMP (onduleurs compris), UniFi, syslog, NetFlow, exporteurs Prometheus et cartes de gestion des serveurs (iDRAC, iLO, IPMI) ; il propose aussi des sondes pour les services qu'il trouve.",
        "linux": ("Linux", "Toute distribution avec systemd : Debian, Ubuntu, RHEL, Rocky, Alma, Fedora, openSUSE, Arch… Mises à jour en attente lues avec apt, dnf ou zypper. SELinux pris en charge.", ["amd64", "arm64", "armv7 · Raspberry Pi"]),
        "windows": ("Windows", "Server 2016 à 2025, Windows 10 et 11. Un service sous compte virtuel, sans droits d'administrateur. PowerShell, ou un MSI pour GPO et Intune.", ["amd64", "arm64", "MSI"]),
        "exemple": "mirador.exemple.fr:9440",
        "ajout_h3": "L'interface écrit les commandes pour vous",
        "ajout_p": "Linux, PowerShell, MSI, et le fichier à poser à côté du MSI pour une GPO. Les nouvelles machines attendent ensuite dans <em>À approuver</em> : une par une, ou toutes d'un coup. Derrière un proxy inverse, l'adresse n'a pas de port.",
        "ajout_liste": ["FreeBSD 14 et 15 : script sh POSIX, service rc.d", "Proxy HTTP(S) sortant (<code>--proxy</code>)", "Autorité de certification d'entreprise (<code>--ca</code>)", "Scripts d'installation en français ou en anglais", "Mises à jour automatiques signées sous Linux"],
        "s_h2": "Sûr par défaut, pas en option", "s_p": "Le choix sûr est le choix par défaut. Rien à durcir après l'installation.",
        "securite": [
            ("2FA obligatoire", "TOTP ou clés d'accès (passkeys) pour chaque compte, mots de passe Argon2id, blocage après échecs, connexion unique (OpenID Connect), comptes en lecture limités à un site ou un groupe."),
            ("Des agents qui ne font que parler", "Aucun port en écoute, aucun shell à distance, aucun script dans la configuration. Jetons par machine, hachés, révocables, renouvelés tout seuls tous les 90 jours."),
            ("Mises à jour signées", "Signatures Ed25519 pour les agents et le serveur. La clé du projet, ou votre propre version signée avec la vôtre."),
            ("Chiffré au repos", "Secrets et sauvegardes chiffrés. Les sauvegardes se font seules. La dernière est relue chaque semaine, les copies distantes chaque mois ; la restauration est documentée pas à pas."),
            ("Interface stricte", "CSP stricte sans script en ligne, protection CSRF, journal d'audit de chaque changement, aucune ressource externe."),
            ("Vérifié en CI", "Détection des accès concurrents, fuzzing, gosec, govulncheck et contrôle des licences, sous Linux et sur un vrai Windows. L'interface est essayée dans Firefox et avec le moteur de Safari."),
        ],
        "d_h2": "Du homelab au parc d'entreprise",
        "d_p": "Mesuré avec des agents simulés : 600 séries toutes les 30 s et des lignes de logs par machine, plus de 70 règles d'alerte, aucune erreur.",
        "d_entetes": ["Machines", "Mémoire (max)", "CPU (moyenne)", "Écrit sur disque", "Conteneur conseillé"],
        "d_lignes": [("50", "157 Mo", "~1 % d'un cœur", "~1,6 Go / jour", "300 Mo, 1 CPU (par défaut)"), ("200", "397 Mo", "4 %", "~7 Go / jour", "768 Mo, 1 CPU"),
                     ("500", "838 Mo", "11 %", "~13 Go / jour", "1,5 Go, 1 CPU"), ("1 500", "2,2 Go", "32 %", "~39 Go / jour", "4 Go, 2 CPU")],
        "d_note": "Une organisation par serveur (pas de mode multi-client). Agents : moins de 30 Mio de mémoire et bien moins de 1 % d'un cœur.",
        "g_h2": "En service en dix minutes",
        "g_p": "Un hôte Linux avec Docker, un nom DNS qui pointe dessus, les ports 443 et 9440 ouverts. mirador obtient son propre certificat, ou se place derrière votre proxy inverse.",
        "etapes": [("Lancer le serveur", "Cloner, indiquer votre nom DNS, créer la clé secrète, <code>docker compose up -d</code>."),
                   ("Créer le premier compte", "Ouvrir <code>/first-admin</code> avec le jeton à usage unique, choisir un mot de passe et la 2FA."),
                   ("Suivre l'assistant", "Langue, fuseau horaire et modules utilisés. Le reste est masqué."),
                   ("Ajouter vos machines", "<em>Machines › Ajouter</em> donne la commande à coller. Approuvez, les données arrivent.")],
        "g_liens": [("demarrage", "Guide de démarrage"), ("agents", "Installer les agents"), ("distribution", "Version officielle ou la vôtre")],
        "code": [("git clone https://github.com/prohand/mirador-stack.git", ""), ("cd mirador-stack/deploy/demarrage-rapide", ""),
                 ("cp .env.exemple .env", ""), ("nano .env", "MIRADOR_IMAGE (version), TZ"), ("nano server.conf", "MIRADOR_TLS_AUTO=votre.nom.dns"),
                 ("mkdir -p secrets &amp;&amp; openssl rand -base64 32 &gt; secrets/mirador_cle", ""),
                 ("sudo chown 65532:65532 secrets/mirador_cle server.conf", ""), ("sudo chmod 0400 secrets/mirador_cle server.conf", ""),
                 ("docker compose up -d", ""), ("docker logs mirador-server 2&gt;&amp;1 | grep mirador_premier_", "jeton à usage unique")],
        "fin_h2": 'Un logiciel libre, pour de bon',
        "fin_p": "mirador-stack est publié sous licence GNU GPL v3 ou ultérieure. Utilisez-le, étudiez-le, modifiez-le, partagez-le.",
        "fin_b1": "Code source", "fin_b2": "Versions",
        "pages": {"demarrage": "demarrage-rapide", "agents": "agents", "distribution": "distribution"},
    },
}

def page(langue):
    t, m = T[langue], MOTS[langue]
    racine = "" if langue == "en" else "../"
    img = f"{racine}assets/img/{langue}/"
    an = m["ancres"]
    d = docs(langue, racine)
    lien_en, lien_fr = ("./", "fr/") if langue == "en" else ("../", "./")

    def image(nom, alt, taille, classe=""):
        """Une capture : la version « -nuit » si l'appareil est en mode sombre."""
        return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="{img}{nom}-nuit.webp">'
                f'<img{classe} src="{img}{nom}.webp" alt="{alt}" loading="lazy" width="{taille[0]}" height="{taille[1]}"></picture>')

    def capture(nom, alt, taille):
        return f'<div class="capture">{image(nom, alt, taille)}</div>'

    def telephone(nom, alt):
        return image(f"phone-{nom}", alt, (390, 844), ' class="telephone"')

    def fonction(cle, image, classe=""):
        """Un texte et sa capture. classe « large » : texte à côté de l'image
        (« inverse » : à droite). Sans « large » : capture prise sans le menu."""
        h3, p, alt = t[cle]
        if not isinstance(p, str):
            p = "</p><p>".join(p)
        return f"""      <article class="fonction {classe}">
        <div class="fonction-texte"><h3>{h3}</h3><p>{p}</p></div>
        {capture(image, alt, (1360, 850) if "large" in classe else (1000, 667))}
      </article>"""

    def choix_apparence(cle, nom):
        coche = " checked" if cle == "boreal" else ""
        return (f'<label><input type="radio" name="apparence" id="ap-{cle}"{coche}>'
                f'<span class="teinte t-{cle}"></span>{nom}</label>')

    def apparence(cle, nom):
        vues = ""
        for mode in ("jour", "nuit"):
            legende = t["ap_" + mode]
            alt = t["ap_alt"].format(nom=nom, mode=legende.lower())
            vues += (f'<figure><div class="capture"><img src="{img}theme-{cle}-{mode}.webp" alt="{alt}" loading="lazy" '
                     f'width="1360" height="850"></div><figcaption>{legende}</figcaption></figure>')
        return f'<div class="apparence v-{cle}">{vues}</div>'

    def liste(mots):
        return "".join(f"<li>{x}</li>" for x in mots)

    chiffres = "".join(f"<div><dt>{b}</dt><dd>{a}</dd></div>" for a, b in t["chiffres"])
    pile = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in t["pile"])
    o_h3, o_p = t["c_ombre"]
    n_h3, n_p, n_alt1, n_alt2 = t["c_canaux"]
    s_h3, s_p = t["c_outils"]
    v_h3, v_p = t["c_virtu"]

    def carte_agent(cle, code):
        nom, texte, versions = t[cle]
        return f"""      <article class="agent">
        <h3>{nom}</h3>
        <p>{texte}</p>
        <p class="versions">{" · ".join(versions)}</p>
<pre tabindex="0"><code>{code}</code></pre>
      </article>"""

    ex = t["exemple"]
    code_linux = (f'<span class="p">$</span> curl -fsSLo install.sh \\\n'
                  f'    https://{ex}/api/agent/v1/install\n'
                  f'<span class="p">$</span> MIRADOR_JETON=… bash install.sh \\\n'
                  f'    --serveur https://{ex}')
    code_windows = (f'<span class="p">&gt;</span> msiexec /qn /i ^\n'
                    f'    mirador-agent-windows-amd64.msi ^\n'
                    f'    SERVEUR=https://{ex} JETON=…')
    securite = "".join(f"<div><h3>{h}</h3><p>{p}</p></div>" for h, p in t["securite"])
    entetes = "".join(f'<th scope="col">{x}</th>' for x in t["d_entetes"])
    lignes = "".join(f'<tr><th scope="row" data-nom="{t["d_entetes"][0].lower()}">{l[0]}</th>' + "".join(f'<td data-nom="{n}">{x}</td>' for n, x in zip(t["d_entetes"][1:], l[1:])) + "</tr>" for l in t["d_lignes"])
    etapes = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in t["etapes"])
    liens = "".join(f'<a href="{d}{t["pages"][k]}.html">{x}</a>' for k, x in t["g_liens"])
    code = "\n".join((f'<span class="c"># {n}</span>\n' if n else "") + f'<span class="p">$</span> {c}' for c, n in t["code"])

    return f"""<!DOCTYPE html>
<html lang="{langue}">
<head>
<meta charset="utf-8">
{SCRIPT_REDIRECTION if langue == 'en' else ''}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['titre']}</title>
<meta name="description" content="{t['description']}">
{partage(langue, t['og_titre'], t['description'], "" if langue == "en" else "fr/")}
<meta name="theme-color" content="#A9C4EA" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0E1A33" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{racine}assets/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{racine}assets/icon-192.png">
{jumelles("", "fr/")}
<link rel="preload" href="{racine}assets/fonts/marcellus-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{racine}assets/style.css">
</head>
<body class="page-accueil">
<a class="saut" href="#contenu">{t['saut']}</a>
{entete(langue, racine, lien_en, lien_fr)}

<main id="contenu">
<section class="bandeau">
  {scene(t['muette'])}
  <div class="conteneur">
    <h1>{t['h1']}</h1>
    <p class="sous">{t['sous']}</p>
    <div class="boutons">
      <a class="bouton plein" href="#{an['demarrer']}">{t['b_demarrer']}</a>
      <a class="bouton vide" href="{d}">{t['b_docs']}</a>
    </div>
    <p class="lien-nouveautes"><a href="{d}{m['pages']['nouveautes']}.html">{t['b_nouveautes']}</a></p>
  </div>
</section>

<section class="mesures">
  <div class="conteneur"><dl class="chiffres">{chiffres}</dl></div>
</section>

<section id="pourquoi">
  <div class="conteneur pourquoi">
    <div class="titre-section">
      <h2>{t['pq_h2']}</h2>
      <p>{t['pq_p']}</p>
      <p>{t['un_p']}</p>
    </div>
    <table class="pile"><thead><tr><th scope="col">{t['pile_entetes'][0]}</th><th scope="col">{t['pile_entetes'][1]}</th><th scope="col">{t['pile_entetes'][2]}</th></tr></thead>
    <tbody>{pile.replace('</td></tr>', '</td><td class="un" rowspan="5">mirador</td></tr>', 1)}</tbody></table>
  </div>
  <div class="conteneur vue-large">{capture('overview', t['alt_principale'], (1440, 900))}</div>
</section>

<section id="{an['fonctions']}" class="bande">
  <div class="conteneur">
    <div class="titre-section">
      <h2>{t['f_h2']}</h2>
      <p>{t['f_p']}</p>
    </div>
    <div class="fonctions">
{fonction('c_machines', 'machine', 'large')}
{fonction('c_logs', 'logs')}
{fonction('c_alertes', 'alerts')}
{fonction('c_reseau', 'network-map', 'large inverse')}
{fonction('c_sondes', 'probes')}
{fonction('c_statut', 'status-page')}
{fonction('c_web', 'web-traffic')}
{fonction('c_requetes', 'web-requests')}
{fonction('c_cyber', 'cybersecurity')}
{fonction('c_mail', 'mail')}
{fonction('c_attaques', 'attack-map', 'large')}
{fonction('c_crowdsec', 'crowdsec', 'large inverse')}
{fonction('c_domaines', 'domains', 'large')}
{fonction('c_sauvegardes', 'backups', 'large inverse')}
{fonction('c_tableaux', 'dashboard', 'large')}
    </div>
  </div>
</section>

<section id="{t['ap_id']}">
  <div class="conteneur">
    <div class="titre-section">
      <h2>{t['ap_h2']}</h2>
      <p>{t['ap_p']}</p>
    </div>
    <div class="apparences">
      <fieldset class="teintes"><legend>{t['ap_choix']}</legend>{"".join(choix_apparence(*x) for x in t['apparences'])}</fieldset>
      {"".join(apparence(*x) for x in t['apparences'])}
    </div>
  </div>
</section>

<section class="partout">
  <div class="conteneur">
    <div class="telephones">{telephone('overview', n_alt1)}{telephone('probes', n_alt2)}</div>
    <div>
      <h2>{n_h3}</h2>
      <p>{n_p}</p>
      <ul class="mots">{liste(t['canaux'])}</ul>
      <h3>{o_h3}</h3>
      <p>{o_p}</p>
      <h3>{s_h3}</h3>
      <p>{s_p}</p>
      <ul class="mots">{liste(t['outils'])}</ul>
      <h3>{v_h3}</h3>
      <p>{v_p}</p>
      <ul class="mots">{liste(t['virtu'])}</ul>
    </div>
  </div>
</section>

<section id="{an['agents']}" class="bande">
  <div class="conteneur">
    <div class="titre-section">
      <h2>{t['a_h2']}</h2>
      <p>{t['a_p']}</p>
    </div>
    <div class="agents">
{carte_agent('linux', code_linux)}
{carte_agent('windows', code_windows)}
    </div>
    <div class="ajout">
      <div><h3>{t['ajout_h3']}</h3><p>{t['ajout_p']}</p></div>
      <ul>{liste(t['ajout_liste'])}</ul>
    </div>
  </div>
</section>

<section id="{an['securite']}">
  <div class="conteneur">
    <div class="titre-section">
      <h2>{t['s_h2']}</h2>
      <p>{t['s_p']}</p>
    </div>
    <div class="grille-securite">{securite}</div>
  </div>
</section>

<section id="{an['dimensionnement']}" class="bande">
  <div class="conteneur">
    <div class="titre-section">
      <h2>{t['d_h2']}</h2>
      <p>{t['d_p']}</p>
    </div>
    <div class="defile" tabindex="0" role="region" aria-label="{m['dimensionnement']}"><table class="tableau"><thead><tr>{entetes}</tr></thead><tbody>{lignes}</tbody></table></div>
    <p class="note">{t['d_note']}</p>
  </div>
</section>

<section id="{an['demarrer']}">
  <div class="conteneur demarrage">
    <div>
      <h2>{t['g_h2']}</h2>
      <p>{t['g_p']}</p>
      <ol class="etapes">{etapes}</ol>
    </div>
    <div class="demarrage-code">
<pre tabindex="0"><code>{code}</code></pre>
      <div class="liens-docs">{liens}</div>
    </div>
  </div>
</section>

<section class="final">
  <div class="conteneur">
    <h2>{t['fin_h2']}</h2>
    <p>{t['fin_p']}</p>
    <div class="boutons">
      <a class="bouton plein" href="{DEPOT}">{GITHUB_SVG}{t['fin_b1']}</a>
      <a class="bouton vide" href="{DEPOT}/releases">{t['fin_b2']}</a>
    </div>
  </div>
</section>
</main>

{pied(langue, racine)}
</body>
</html>
"""


def page_404():
    """Page introuvable, dans les deux langues. GitHub la sert à n'importe quelle
    profondeur : toutes ses adresses sont complètes."""
    def bloc(langue, titre, texte, accueil, doc):
        a = URL + ("" if langue == "en" else "fr/")
        return (f'<section lang="{langue}"><h2>{titre}</h2><p>{texte}</p><div class="boutons">'
                f'<a class="bouton plein" href="{a}">{accueil}</a><a class="bouton vide" href="{a}docs/">{doc}</a></div></section>')
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>404 — mirador-stack</title>
<meta name="robots" content="noindex">
<link rel="icon" href="{URL}assets/icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{URL}assets/style.css">
</head>
<body class="page-404">
<main class="conteneur">
<a class="marque" href="{URL}"><img src="{URL}assets/icon.svg" alt="" width="28" height="28"><span>mirador</span></a>
<h1>404</h1>
<div class="deux">
{bloc("fr", "Cette page n'existe pas", "Elle a peut-être changé de nom. Repartez de l'accueil ou de la documentation.", "Accueil", "Documentation")}
{bloc("en", "This page does not exist", "It may have been renamed. Start again from the home page or the documentation.", "Home", "Documentation")}
</div>
</main>
</body>
</html>
"""


def main():
    for langue, chemin in (("en", "index.html"), ("fr", "fr/index.html")):
        with open(os.path.join(SITE, chemin), "w", encoding="utf-8") as f:
            f.write(page(langue))
        print(f"{langue} → {chemin}")
    with open(os.path.join(SITE, "404.html"), "w", encoding="utf-8") as f:
        f.write(page_404())
    print("404.html")


if __name__ == "__main__":
    main()
