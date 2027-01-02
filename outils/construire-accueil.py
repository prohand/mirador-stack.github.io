#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Pages d'accueil du site : index.html (anglais) et fr/index.html (français).

Usage : python3 outils/construire-accueil.py

Un seul gabarit, deux tables de textes : les deux langues gardent la même
structure. Modifier les textes ici, puis relancer le script.
"""
import os

from commun import DEPOT, MOTS, SCRIPT_REDIRECTION, URL, docs, entete, jumelles, partage, pied

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Les écrans de la console : (image, taille, guide ou page de la documentation).
# Les textes sont dans T[langue]["ecrans"], dans le même ordre.
ECRANS = [
    ("machine", (1600, 1000), ("ajouter-une-machine", "add-a-machine")),
    ("alerts", (1320, 881), ("recevoir-les-alertes", "get-alerts")),
    ("logs", (1320, 881), None),
    ("probes", (1320, 881), None),
    ("network-map", (1600, 1000), None),
    ("backups", (1600, 1000), ("suivre-les-sauvegardes", "watch-backups")),
    ("cybersecurity", (1500, 1001), None),
    ("attack-map", (1600, 1000), ("voir-les-attaques", "see-attacks")),
    ("crowdsec", (1600, 1000), None),
    ("domains", (1600, 1000), None),
    ("mail", (1320, 881), None),
    ("web-traffic", (1320, 881), None),
    ("status-page", (1320, 881), None),
    ("dashboard", (1600, 1000), None),
]

T = {
    "en": {
        "titre": "Mirador: monitoring for your Linux, Windows and FreeBSD machines, on your own server",
        "description": "Metrics, logs, alerts, backups and attacks for all your machines, on one small server you host yourself. The agents open no port. Free software (GPL-3.0).",
        "og_titre": "Mirador: your whole rack on one screen",
        "saut": "Skip to content",
        "h1": "Your whole rack on one screen",
        "sous": "Mirador keeps an eye on your Linux, Windows and FreeBSD machines: metrics, logs, alerts, backups and attacks. You install one server at your place, then a small agent on each machine.",
        "b_installer": "Install the server", "b_docs": "Read the documentation", "b_nouveautes": "See what changed in the latest version",
        "baie": "A rack of equipment. Mirador, in the middle, shows the state of all the others.",
        "vue": "Mirador overview: machines, alerts and resources at a glance",
        "u": {"fw": ("Firewall", "All good"), "sw": ("Switch", "22 ports out of 24"), "mi": ("Mirador", "2 machines are not answering"),
              "pve": ("Proxmox", "Update failed"), "nas": ("NAS", "One disk to replace"), "nasb": ("Backup NAS", "Silent for 2 days"),
              "mail": ("Mail server", "One mailbox may be hacked"), "vps": ("Web server", "1 security package")},
        "pq_h2": "One server instead of five",
        "pq_p": "The usual way is to install Prometheus, Loki, Grafana, vmalert and Alertmanager, wire them together, then update and back up each one. Mirador does all of it in a single program.",
        "pq_p2": "You keep PromQL, and you can import your Prometheus rules.",
        "libre": "Free, used to be {}", "port": "Port 9440",
        "chiffres": [("Server memory, for 50 machines", "Under 256 MiB"), ("Memory of an agent", "Under 30 MiB"), ("Ports opened by an agent", "None"), ("Machines per server", "5 to 1,500")],
        "f_h2": "Everything on one console",
        "f_p": "Pick what you want to look at. These are real screenshots, taken on a demo installation.",
        "ecran": "See the guide",
        "ecrans": [
            ("Machines", "Everything about a machine in one place", ["CPU, memory, disks, network, services, containers, updates and logs, live and over several months. When a disk fills up, you see which folder has grown since yesterday."],
             "Page of a machine with live CPU, memory, network and disk charts"),
            ("Alerts", "Alerts worth waking up for", ["Silence a machine while you work on it. When a switch goes down, you do not get twenty more alerts for everything behind it. A slow VPS? The alert tells you if the hosting company is taking the CPU.", "At first, nothing is sent. You check that the alerts suit you, then you turn them on."],
             "Alerts grouped by machine"),
            ("Logs", "The logs right next to the charts", ["Logs from journald, Docker and Windows are searched in the same place, by machine, level or word. Messages never seen before are flagged, and secrets are masked before they leave the machine. One click on an alert opens the logs from that moment."],
             "Log search with histogram and levels"),
            ("Probes", "Your services, tested like a visitor would", ["Mirador opens your pages, your ports and your DNS names, from the server or from inside your network. It checks the answer, the delay, the expected text and the certificate date.", "Services it finds on the local network become probes in one click."],
             "Probes page: state, response time and 24-hour uptime of each service"),
            ("Network map", "The map draws itself", ["Subnets, hypervisors and their VMs, switch ports: Mirador puts together what the agents and the collector see. An unknown device stands out right away."],
             "Network map: subnets, machines and unknown devices"),
            ("Backups", "Know this morning if last night's backup failed", ["Proxmox, restic, borg, Windows Server Backup, Veeam, Commvault… Every backup gets its line, whatever the tool. Yours is not in the list? Mirador gives you an address your script calls when it is done, like Healthchecks.io.", "You hear about a failure, a delay, an odd size, and above all about the machines nobody backs up."],
             "Backups page: tracked backups, last run, next run and status"),
            ("Cybersecurity", "What to fix first", ["Flaws already used by attackers, SSH open to root, ports visible from the Internet, forgotten accounts, mailboxes still open after someone left. The most serious comes first, with what to do.", "Each Linux machine gets a score out of 100. Mirador reads, and changes nothing on your machines."],
             "Cybersecurity page: items to handle, most serious first"),
            ("Attacks", "See who is attacking you, and block them", ["The map shows where the attacks come from, what your firewalls stopped and what reached a service. Click a country to block one of its networks. Click an address to see which rule stopped it.", "Mirador also warns you if an intruder leaves traces on a Linux machine: a program started from a temporary folder, a hidden account with root rights, a sensitive file that changes."],
             "Attacks tab: world map by country, and number of addresses that got through the firewall"),
            ("CrowdSec", "CrowdSec without another interface to open", ["Alerts and bans from up to ten CrowdSec servers, on one page. You ban or unban an address from there, with your 2FA code.", "If CrowdSec stops answering or no longer sees anything, you know about it."],
             "CrowdSec page: banned addresses, map of attacks by country and alerts over 7 days"),
            ("Domains", "Your domain names, checked every day", ["Expiry, registrar, transfer lock, DNS servers, SPF, DKIM and DMARC. When Mirador knows the fix, the DNS record is ready to copy.", "You are warned if a domain may have been transferred, or if a website points to an unknown address."],
             "Domains page: what to do first, with the DNS record to copy, then the list of domains"),
            ("Mail", "Your mail server too", ["For mailcow and Stalwart: messages, queue, mailboxes and filters. You are warned if a password looks stolen or if a new forward to the outside appears. The content of the messages is never kept."],
             "Mail page: messages, queue and filters"),
            ("Web traffic", "What your websites really receive", ["The agent reads the logs of nginx, Apache, Traefik, Caddy, HAProxy and Nginx Proxy Manager. You see the requests, the errors and the response times per site, live and over 30 days. When the log allows it, Mirador tells whether a slow answer comes from the application or the proxy. You can follow requests one by one, filter them, and turn a filter into an alert."],
             "Live web traffic: requests per second by response code, response time and sent rate"),
            ("Status page", "A page to share with your users", ["You choose the applications to show. The page gives their state, their availability over 90 days and recent incidents, at a secret address and without an account. It never shows a machine name, an IP address or a log."],
             "Public status page: services and 90 days of availability"),
            ("Dashboards", "Dashboards you edit in the browser", ["Dashboards for servers, containers and the whole fleet are included. To build your own, PromQL suggestions appear as you type. There is also a mode for the screen on the wall."],
             "Linux servers dashboard"),
        ],
        "n_h2": "Mirador reaches you where you already are",
        "n_p": "Choose your channels by severity. If the main one goes down, a backup channel takes over. And every page works on a phone.",
        "n_alt": ("Overview on a phone", "Probes on a phone"),
        "canaux": ["Email", "Telegram", "ntfy", "Gotify", "Discord", "Slack", "Microsoft Teams", "Matrix", "Pushover", "Webhooks", "Olvid", "Web push"],
        "r_h2": "What Mirador already knows",
        "reconnus": [
            ("Backup tools", "Found by their name, or through an address to call.", ["Proxmox VE", "Proxmox Backup Server", "restic", "borg", "borgmatic", "kopia", "rclone", "rsync", "Duplicati", "pg_dump", "Windows Server Backup", "Veeam", "Commvault", "Hyper Backup", "Healthchecks.io"]),
            ("Virtual machines and containers", "State, resources and snapshots.", ["Proxmox VE", "VMware ESXi", "vCenter", "Hyper-V", "KVM (libvirt)", "Incus", "LXD", "systemd-nspawn", "Docker", "Podman"]),
            ("Databases", "Size and connections, and depending on the database, replication and slow queries.", ["PostgreSQL", "MySQL", "MariaDB", "Redis", "Valkey", "MongoDB", "SQLite", "DuckDB"]),
            ("Devices without an agent", "A small collector on your network reads them.", ["SNMP", "UPS units", "UniFi", "Syslog", "NetFlow", "Prometheus exporters", "iDRAC", "iLO", "IPMI"]),
            ("Home automation", "They read Mirador's status, and can change nothing. The examples are ready to paste.", ["Home Assistant", "Gladys", "Scripts (curl)"]),
        ],
        "ap_id": "appearances", "ap_h2": "Pick the look you like",
        "ap_p": "Nine looks, each with a day and a night version. Everyone picks their own in <em>My account</em>.",
        "ap_choix": "Look to show", "ap_jour": "Day", "ap_nuit": "Night", "ap_alt": "Mirador overview, {nom} look, {mode}",
        "apparences": [("classique", "Classic"), ("ardoise", "Slate"), ("sobre", "Plain"), ("editorial", "Editorial"), ("boreal", "Boreal"), ("terminal", "Terminal"), ("prune", "Plum"), ("encre", "Ink"), ("leazone", "Leazone")],
        "a_h2": "One command per machine, or one token for a thousand",
        "a_p": "Mirador writes the command, you paste it, and the machine waits for your approval. For a large fleet, one deployment token covers up to 10,000 machines, with Ansible, a GPO or Intune.",
        "linux": ("Linux", "Any distribution with systemd: Debian, Ubuntu, RHEL, Rocky, Alma, Fedora, openSUSE, Arch… On amd64, arm64 and armv7, Raspberry Pi included."),
        "windows": ("Windows", "Server 2016 to 2025, Windows 10 and 11. The service runs without administrator rights. A PowerShell script, or an MSI for GPO and Intune."),
        "freebsd": ("FreeBSD", "Versions 14 and 15, on amd64 and arm64. A plain sh script and an rc.d service."),
        "exemple": "mirador.example.org:9440",
        "a_lien": "Follow the illustrated guide", "a_tous": "Proxy, company certificate, bulk installation",
        "s_h2": "Closed by default",
        "s_p": "There is nothing to harden after the installation.",
        "securite": [
            ("2FA for everyone", "Every account uses a code app or a passkey. Sign-in locks after several failures, single sign-on is supported, and an account can be limited to one site or one group."),
            ("The agent opens no port", "It calls the server, never the other way round. No remote shell, no script in its configuration. Its token is renewed every 90 days and you can revoke it at any time."),
            ("Signed updates", "Each version of the agent and the server is signed. Use the project's key, or build Mirador and sign it with your own."),
            ("Encrypted backups", "Mirador backs itself up. The last copy is read back every week, the remote ones every month, and the restore is explained step by step."),
            ("A journal of changes", "Every change is written down with its author. The pages load nothing from the outside."),
            ("Tested at every change", "Automatic checks look for flaws and bad licences, on Linux and on a real Windows. The interface is tried in Firefox and with Safari's engine."),
        ],
        "d_h2": "From the home lab to the company fleet",
        "d_p": "We measured it with simulated agents. Each one sent 600 metrics every 30 seconds, plus its logs, with more than 70 alert rules running.",
        "d_entetes": ["Machines", "Memory at most", "CPU on average", "Written to disk", "Advised container"],
        "d_lignes": [("50", "157 MB", "About 1% of a core", "1.6 GB a day", "300 MB, 1 CPU (default)"), ("200", "397 MB", "4%", "7 GB a day", "768 MB, 1 CPU"),
                     ("500", "838 MB", "11%", "13 GB a day", "1.5 GB, 1 CPU"), ("1,500", "2.2 GB", "32%", "39 GB a day", "4 GB, 2 CPUs")],
        "d_note": "One server is for one organisation: there is no mode to separate several customers.",
        "g_h2": "Running in ten minutes",
        "g_p": "You need a Linux machine with Docker, a DNS name that points to it, and ports 443 and 9440 open. Mirador gets its own certificate, and it also works behind your reverse proxy.",
        "etapes": [("install", "Start the server", "Two files to fill in, a secret key to create, then <code>docker compose up -d</code>."),
                   ("install", "Create your account", "With the token written in the log, a password and 2FA."),
                   ("add-a-machine", "Add your machines", "Paste the command, approve, and the data arrives."),
                   ("get-alerts", "Turn on the alerts", "Once you have seen what they look like.")],
        "fin_h2": "Free software",
        "fin_p": "Mirador is under the GNU GPL v3 or later. You can use it, read the code, change it and share it.",
        "fin_b1": "Source code", "fin_b2": "Releases", "start": "start",
    },
    "fr": {
        "titre": "Mirador : la supervision de vos machines Linux, Windows et FreeBSD, sur votre serveur",
        "description": "Métriques, logs, alertes, sauvegardes et attaques de toutes vos machines, sur un seul petit serveur installé chez vous. Les agents n'ouvrent aucun port. Logiciel libre (GPL-3.0).",
        "og_titre": "Mirador : toute votre baie sur un écran",
        "saut": "Aller au contenu",
        "h1": "Toute votre baie sur un écran",
        "sous": "Mirador garde un œil sur vos machines Linux, Windows et FreeBSD : métriques, logs, alertes, sauvegardes et attaques. Vous installez un serveur chez vous, puis un petit agent sur chaque machine.",
        "b_installer": "Installer le serveur", "b_docs": "Lire la documentation", "b_nouveautes": "Voir ce qui change dans la dernière version",
        "baie": "Une baie d'équipements. Mirador, au milieu, montre l'état de tous les autres.",
        "vue": "Vue d'ensemble de Mirador : machines, alertes et ressources d'un coup d'œil",
        "u": {"fw": ("Pare-feu", "Tout va bien"), "sw": ("Switch", "22 ports sur 24"), "mi": ("Mirador", "2 machines ne répondent plus"),
              "pve": ("Proxmox", "Mise à jour en échec"), "nas": ("NAS", "Un disque à remplacer"), "nasb": ("NAS de secours", "Muet depuis 2 jours"),
              "mail": ("Serveur mail", "Une boîte peut-être piratée"), "vps": ("Serveur web", "1 paquet de sécurité")},
        "pq_h2": "Un serveur à la place de cinq",
        "pq_p": "D'habitude, on installe Prometheus, Loki, Grafana, vmalert et Alertmanager, on les relie, puis il faut mettre à jour et sauvegarder chacun d'eux. Mirador fait tout ça dans un seul programme.",
        "pq_p2": "Vous gardez PromQL, et vous pouvez importer vos règles Prometheus.",
        "libre": "Libre, avant : {}", "port": "Port 9440",
        "chiffres": [("Mémoire du serveur, pour 50 machines", "Moins de 256 Mio"), ("Mémoire d'un agent", "Moins de 30 Mio"), ("Ports ouverts par un agent", "Aucun"), ("Machines par serveur", "De 5 à 1 500")],
        "f_h2": "Tout sur une seule console",
        "f_p": "Choisissez ce que vous voulez regarder. Ce sont de vraies captures, prises sur une installation de démonstration.",
        "ecran": "Voir le guide",
        "ecrans": [
            ("Machines", "Tout sur une machine, au même endroit", ["Processeur, mémoire, disques, réseau, services, conteneurs, mises à jour et logs, en direct et sur plusieurs mois. Quand un disque se remplit, vous voyez quel dossier a grossi depuis hier."],
             "Page d'une machine avec les graphiques du processeur, de la mémoire, du réseau et du disque"),
            ("Alertes", "Des alertes qui valent le réveil", ["Vous intervenez sur une machine ? Faites-la taire une heure. Un switch tombe ? Vous n'en recevez pas vingt de plus pour tout ce qui est derrière. Un VPS rame ? L'alerte dit si c'est l'hébergeur qui prend le processeur.", "Au début, rien n'est envoyé. Vous regardez si les alertes vous conviennent, puis vous les activez."],
             "Alertes regroupées par machine"),
            ("Logs", "Les logs juste à côté des courbes", ["Les logs de journald, de Docker et de Windows se cherchent au même endroit, par machine, par niveau ou par mot. Les messages jamais vus sont signalés, et les secrets sont masqués avant de quitter la machine. Depuis une alerte, un clic ouvre les logs du moment."],
             "Recherche dans les logs avec histogramme et niveaux"),
            ("Sondes", "Vos services, testés comme par un visiteur", ["Mirador ouvre vos pages, vos ports et vos noms DNS, depuis le serveur ou depuis votre réseau. Il regarde la réponse, le délai, le texte attendu et la date du certificat.", "Les services qu'il trouve sur le réseau local deviennent des sondes en un clic."],
             "Page Sondes : état, temps de réponse et disponibilité sur 24 h de chaque service"),
            ("Schéma réseau", "Le schéma se dessine tout seul", ["Sous-réseaux, hyperviseurs et leurs VM, ports des switchs : Mirador assemble ce que les agents et le collecteur voient. Un appareil inconnu se repère tout de suite."],
             "Schéma réseau : sous-réseaux, machines et appareils inconnus"),
            ("Sauvegardes", "Savoir dès le matin que la sauvegarde a raté", ["Proxmox, restic, borg, Windows Server Backup, Veeam, Commvault… Chaque sauvegarde a sa ligne, quel que soit l'outil. Le vôtre n'y est pas ? Mirador vous donne une adresse que votre script appelle quand il a fini, comme avec Healthchecks.io.", "Vous êtes prévenu d'un échec, d'un retard, d'une taille bizarre, et surtout des machines que personne ne sauvegarde."],
             "Page Sauvegardes : sauvegardes suivies, dernière et prochaine exécution, état"),
            ("Cybersécurité", "Ce qu'il faut corriger en premier", ["Failles déjà utilisées par des pirates, SSH ouvert à root, ports visibles d'Internet, comptes oubliés, boîtes mail encore ouvertes après un départ. Le plus grave est en haut, avec ce qu'il faut faire.", "Chaque machine Linux a sa note sur 100. Mirador lit, et ne change rien sur vos machines."],
             "Page Cybersécurité : points à traiter, le plus grave d'abord"),
            ("Attaques", "Voir qui vous attaque, et le bloquer", ["La carte montre d'où viennent les attaques, ce que vos pare-feu ont arrêté et ce qui a atteint un service. Cliquez sur un pays pour bloquer un de ses réseaux. Cliquez sur une adresse pour voir quelle règle l'a arrêtée.", "Mirador vous prévient aussi si un pirate laisse des traces sur une machine Linux : un programme lancé depuis un dossier temporaire, un compte caché avec les droits de root, un fichier sensible qui change."],
             "Onglet Attaques : carte du monde par pays, et nombre d'adresses qui ont passé le pare-feu"),
            ("CrowdSec", "CrowdSec, sans une interface de plus à ouvrir", ["Les alertes et les bannissements de vos CrowdSec, jusqu'à dix, sur une seule page. Vous bannissez ou débannissez une adresse depuis là, avec votre code 2FA.", "Si CrowdSec ne répond plus ou ne voit plus rien, vous le savez."],
             "Page CrowdSec : adresses bannies, carte des attaques par pays et alertes sur 7 jours"),
            ("Domaines", "Vos noms de domaine, vérifiés chaque jour", ["Expiration, bureau d'enregistrement, verrou de transfert, serveurs DNS, SPF, DKIM et DMARC. Quand Mirador connaît la correction, la ligne DNS est prête à copier.", "Vous êtes prévenu si un domaine a peut-être été transféré, ou si un site mène à une adresse inconnue."],
             "Page Domaines : quoi faire d'abord, avec la ligne DNS à copier, puis la liste des domaines"),
            ("Messagerie", "Votre serveur mail aussi", ["Pour mailcow et Stalwart : messages, file d'attente, boîtes et filtres. Vous êtes prévenu si un mot de passe semble volé, ou si un nouveau transfert vers l'extérieur apparaît. Le contenu des messages n'est jamais gardé."],
             "Page Messagerie : messages, file d'attente et filtres"),
            ("Trafic web", "Ce que vos sites reçoivent vraiment", ["L'agent lit les logs de nginx, Apache, Traefik, Caddy, HAProxy et Nginx Proxy Manager. Vous voyez les requêtes, les erreurs et les temps de réponse par site, en direct et sur 30 jours. Quand le journal le permet, Mirador dit si une lenteur vient de l'application ou du proxy. Vous pouvez suivre les requêtes une par une, les filtrer, et faire une alerte à partir d'un filtre."],
             "Trafic web en direct : requêtes par seconde par code de réponse, temps de réponse et débit"),
            ("Page de statut", "Une page à partager avec vos utilisateurs", ["Vous choisissez les applications à montrer. La page donne leur état, leur disponibilité sur 90 jours et les incidents récents, à une adresse secrète et sans compte. Elle ne montre jamais un nom de machine, une adresse IP ni un log."],
             "Page de statut publique : services et disponibilité sur 90 jours"),
            ("Tableaux", "Des tableaux à modifier dans le navigateur", ["Les tableaux des serveurs, des conteneurs et du parc sont fournis. Pour faire les vôtres, l'aide PromQL s'affiche pendant que vous tapez. Il y a aussi un mode pour l'écran accroché au mur."],
             "Tableau de bord des serveurs Linux"),
        ],
        "n_h2": "Mirador vous prévient là où vous êtes déjà",
        "n_p": "Vous choisissez les canaux selon la gravité. Si le canal principal tombe, un canal de secours prend le relais. Et toutes les pages marchent sur un téléphone.",
        "n_alt": ("Vue d'ensemble sur téléphone", "Sondes sur téléphone"),
        "canaux": ["Mail", "Telegram", "ntfy", "Gotify", "Discord", "Slack", "Microsoft Teams", "Matrix", "Pushover", "Webhooks", "Olvid", "Notifications web"],
        "r_h2": "Ce que Mirador connaît déjà",
        "reconnus": [
            ("Outils de sauvegarde", "Reconnus par leur nom, ou grâce à une adresse à appeler.", ["Proxmox VE", "Proxmox Backup Server", "restic", "borg", "borgmatic", "kopia", "rclone", "rsync", "Duplicati", "pg_dump", "Windows Server Backup", "Veeam", "Commvault", "Hyper Backup", "Healthchecks.io"]),
            ("Machines virtuelles et conteneurs", "État, ressources et instantanés.", ["Proxmox VE", "VMware ESXi", "vCenter", "Hyper-V", "KVM (libvirt)", "Incus", "LXD", "systemd-nspawn", "Docker", "Podman"]),
            ("Bases de données", "Taille et connexions, et selon la base, copies et requêtes lentes.", ["PostgreSQL", "MySQL", "MariaDB", "Redis", "Valkey", "MongoDB", "SQLite", "DuckDB"]),
            ("Équipements sans agent", "Un petit collecteur, sur votre réseau, les lit.", ["SNMP", "Onduleurs", "UniFi", "Syslog", "NetFlow", "Exporteurs Prometheus", "iDRAC", "iLO", "IPMI"]),
            ("Domotique", "Elle lit l'état de Mirador, sans rien pouvoir changer. Les exemples sont prêts à coller.", ["Home Assistant", "Gladys", "Scripts (curl)"]),
        ],
        "ap_id": "apparences", "ap_h2": "Choisissez l'apparence qui vous plaît",
        "ap_p": "Il y en a neuf, chacune de jour et de nuit. Chacun choisit la sienne dans <em>Mon compte</em>.",
        "ap_choix": "Apparence à montrer", "ap_jour": "Jour", "ap_nuit": "Nuit", "ap_alt": "Vue d'ensemble de Mirador, apparence {nom}, {mode}",
        "apparences": [("classique", "Classique"), ("ardoise", "Ardoise"), ("sobre", "Sobre"), ("editorial", "Éditorial"), ("boreal", "Boréal"), ("terminal", "Terminal"), ("prune", "Prune"), ("encre", "Encre"), ("leazone", "Leazone")],
        "a_h2": "Une commande par machine, ou un jeton pour mille",
        "a_p": "Mirador écrit la commande, vous la collez, et la machine attend votre accord. Pour un grand parc, un seul jeton de déploiement couvre jusqu'à 10 000 machines, avec Ansible, une GPO ou Intune.",
        "linux": ("Linux", "Toutes les distributions avec systemd : Debian, Ubuntu, RHEL, Rocky, Alma, Fedora, openSUSE, Arch… En amd64, arm64 et armv7, Raspberry Pi compris."),
        "windows": ("Windows", "Server 2016 à 2025, Windows 10 et 11. Le service tourne sans droits d'administrateur. Un script PowerShell, ou un MSI pour GPO et Intune."),
        "freebsd": ("FreeBSD", "Versions 14 et 15, en amd64 et arm64. Un simple script sh et un service rc.d."),
        "exemple": "mirador.example.org:9440",
        "a_lien": "Suivre le guide illustré", "a_tous": "Proxy, certificat d'entreprise, installation en masse",
        "s_h2": "Fermé par défaut",
        "s_p": "Il n'y a rien à durcir après l'installation.",
        "securite": [
            ("La 2FA pour tout le monde", "Chaque compte utilise une application de codes ou une clé d'accès. La connexion se bloque après plusieurs échecs, la connexion unique est prise en charge, et un compte peut être limité à un site ou à un groupe."),
            ("L'agent n'ouvre aucun port", "C'est lui qui appelle le serveur, jamais l'inverse. Pas de shell à distance, pas de script dans sa configuration. Son jeton est renouvelé tous les 90 jours, et vous pouvez le révoquer à tout moment."),
            ("Des mises à jour signées", "Chaque version de l'agent et du serveur est signée. Prenez la clé du projet, ou compilez Mirador et signez-le avec la vôtre."),
            ("Des sauvegardes chiffrées", "Mirador se sauvegarde tout seul. La dernière copie est relue chaque semaine, celles qui sont ailleurs chaque mois, et la restauration est expliquée pas à pas."),
            ("Un journal des changements", "Chaque modification est notée, avec son auteur. Les pages ne chargent rien depuis l'extérieur."),
            ("Testé à chaque changement", "Des contrôles automatiques cherchent les failles et les mauvaises licences, sous Linux et sur un vrai Windows. L'interface est essayée dans Firefox et avec le moteur de Safari."),
        ],
        "d_h2": "Du labo à la maison au parc d'entreprise",
        "d_p": "Nous avons mesuré avec des agents simulés. Chacun envoyait 600 métriques toutes les 30 secondes, plus ses logs, avec plus de 70 règles d'alerte en marche.",
        "d_entetes": ["Machines", "Mémoire au plus", "Processeur en moyenne", "Écrit sur le disque", "Conteneur conseillé"],
        "d_lignes": [("50", "157 Mo", "Environ 1 % d'un cœur", "1,6 Go par jour", "300 Mo, 1 CPU (par défaut)"), ("200", "397 Mo", "4 %", "7 Go par jour", "768 Mo, 1 CPU"),
                     ("500", "838 Mo", "11 %", "13 Go par jour", "1,5 Go, 1 CPU"), ("1 500", "2,2 Go", "32 %", "39 Go par jour", "4 Go, 2 CPU")],
        "d_note": "Un serveur sert à une seule organisation : il n'y a pas de mode pour séparer plusieurs clients.",
        "g_h2": "En service en dix minutes",
        "g_p": "Il vous faut une machine Linux avec Docker, un nom DNS qui pointe dessus, et les ports 443 et 9440 ouverts. Mirador obtient son certificat tout seul, et il marche aussi derrière votre proxy inverse.",
        "etapes": [("installer", "Lancez le serveur", "Deux fichiers à remplir, une clé secrète à créer, puis <code>docker compose up -d</code>."),
                   ("installer", "Créez votre compte", "Avec le jeton écrit dans le journal, un mot de passe et la 2FA."),
                   ("ajouter-une-machine", "Ajoutez vos machines", "Vous collez la commande, vous approuvez, et les données arrivent."),
                   ("recevoir-les-alertes", "Activez les alertes", "Une fois que vous avez vu à quoi elles ressemblent.")],
        "fin_h2": "Un logiciel libre",
        "fin_p": "Mirador est sous licence GNU GPL v3 ou ultérieure. Vous pouvez l'utiliser, lire le code, le modifier et le partager.",
        "fin_b1": "Code source", "fin_b2": "Versions", "start": "demarrer",
    },
}


def unite(nom, etat, voyant="", milieu='<i class="grille"></i>', classe=""):
    """Un équipement de la baie : étiquette, façade, état et voyant."""
    return (f'<li class="u {classe}"><strong>{nom}</strong>{milieu}<span>{etat}</span>'
            f'<i class="voyant {voyant}"></i></li>')


def page(langue):
    t, m = T[langue], MOTS[langue]
    rang = 0 if langue == "fr" else 1
    racine = "" if langue == "en" else "../"
    img = f"{racine}assets/img/{langue}/"
    d = docs(langue, racine)
    an_fonctions, an_agents, an_securite, an_taille = (x[0] for x in m["sections"][:4])
    lien_en, lien_fr = ("./", "fr/") if langue == "en" else ("../", "./")

    def image(nom, alt, taille, classe="", paresseuse=True):
        """Une capture : la version « -nuit » si l'appareil est en mode sombre."""
        return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="{img}{nom}-nuit.webp">'
                f'<img{classe} src="{img}{nom}.webp" alt="{alt}"{" loading=" + chr(34) + "lazy" + chr(34) if paresseuse else ""} width="{taille[0]}" height="{taille[1]}"></picture>')

    def liste(mots):
        return "".join(f"<li>{x}</li>" for x in mots)

    # La baie du haut de la page.
    ports = '<i class="ports">' + "".join(f'<i{" class=" + chr(34) + "vide" + chr(34) if k in (4, 9) else ""}></i>' for k in range(12)) + "</i>"
    disques = '<i class="disques">' + "".join(f'<i{" class=" + chr(34) + "mort" + chr(34) if k == 3 else ""}></i>' for k in range(8)) + "</i>"
    u = t["u"]
    baie = (unite(*u["fw"]) + unite(*u["sw"], milieu=ports)
            + f'<li class="mirador"><div><img src="{racine}assets/icon.svg" alt="" width="26" height="26"><strong>{u["mi"][0]}</strong><span>{u["mi"][1]}</span></div>'
            + image("overview", t["vue"], (2160, 1350), paresseuse=False) + "</li>"
            + unite(*u["pve"], "orange") + unite(*u["nas"], "rouge", disques, "u2") + unite(*u["nasb"], "rouge")
            + unite(*u["mail"], "rouge") + unite(*u["vps"], "orange"))
    libres = "".join(f'<li class="libre">{t["libre"].format(x)}</li>' for x in ("Prometheus", "Loki", "Grafana", "vmalert", "Alertmanager"))
    chiffres = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in t["chiffres"])

    # La console : une ligne à gauche, son écran à droite (boutons radio, sans script).
    console = ""
    for i, ((nom, taille, guide), (court, titre, textes, alt)) in enumerate(zip(ECRANS, t["ecrans"])):
        lien = f'<p><a href="{d}{guide[rang]}.html">{t["ecran"]}</a></p>' if guide else ""
        console += (f'<label class="ligne"><input type="radio" name="ecran" value="{nom}"{" checked" if not i else ""}><i class="voyant"></i>{court}</label>'
                    f'<div class="ecran"><div class="ecran-texte"><h3>{titre}</h3><div>{"".join(f"<p>{x}</p>" for x in textes)}{lien}</div></div>{image(nom, alt, taille)}</div>\n')

    reconnus = "".join(f'<div><h3>{h}</h3><p>{p}</p><ul class="mots">{liste(x)}</ul></div>' for h, p, x in t["reconnus"])

    def choix_apparence(cle, nom):
        coche = " checked" if cle == "boreal" else ""
        return (f'<label><input type="radio" name="apparence" id="ap-{cle}"{coche}>'
                f'<span class="teinte t-{cle}"></span>{nom}</label>')

    def apparence(cle, nom):
        vues = ""
        for mode in ("jour", "nuit"):
            legende = t["ap_" + mode]
            alt = t["ap_alt"].format(nom=nom, mode=legende.lower())
            vues += (f'<figure><img src="{img}theme-{cle}-{mode}.webp" alt="{alt}" loading="lazy" '
                     f'width="1200" height="750"><figcaption>{legende}</figcaption></figure>')
        return f'<div class="apparence v-{cle}">{vues}</div>'

    ex = t["exemple"]
    commandes = {
        "linux": (f'<span class="p">$</span> curl -fsSLo install.sh \\\n    https://{ex}/api/agent/v1/install\n'
                  f'<span class="p">$</span> MIRADOR_JETON=… bash install.sh \\\n    --serveur https://{ex}'),
        "windows": (f'<span class="p">&gt;</span> msiexec /qn /i ^\n    mirador-agent-windows-amd64.msi ^\n    SERVEUR=https://{ex} JETON=…'),
        "freebsd": (f'<span class="p">$</span> curl -fsSLo install.sh \\\n    https://{ex}/api/agent/v1/install/freebsd\n'
                    f'<span class="p">$</span> env MIRADOR_JETON=… sh install.sh \\\n    --serveur https://{ex}'),
    }
    agents = "".join(f'<article class="agent"><h3>{t[k][0]}</h3><p>{t[k][1]}</p><pre tabindex="0"><code>{c}</code></pre></article>' for k, c in commandes.items())
    securite = "".join(f"<div><h3>{h}</h3><p>{p}</p></div>" for h, p in t["securite"])
    entetes = "".join(f'<th scope="col">{x}</th>' for x in t["d_entetes"])
    lignes = "".join(f'<tr><th scope="row" data-nom="{t["d_entetes"][0].lower()}">{l[0]}</th>' + "".join(f'<td data-nom="{n}">{x}</td>' for n, x in zip(t["d_entetes"][1:], l[1:])) + "</tr>" for l in t["d_lignes"])
    etapes = "".join(f'<li><a href="{d}{g}.html">{h}</a><p>{p}</p></li>' for g, h, p in t["etapes"])

    return f"""<!DOCTYPE html>
<html lang="{langue}">
<head>
<meta charset="utf-8">
{SCRIPT_REDIRECTION if langue == 'en' else ''}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['titre']}</title>
<meta name="description" content="{t['description']}">
{partage(langue, t['og_titre'], t['description'], "" if langue == "en" else "fr/")}
<meta name="theme-color" content="#F6F8FA" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#1B1F26" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{racine}assets/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{racine}assets/icon-192.png">
{jumelles("", "fr/")}
<link rel="preload" href="{racine}assets/fonts/plex-condensed-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{racine}assets/style.css">
</head>
<body class="page-accueil">
<a class="saut" href="#contenu">{t['saut']}</a>
{entete(langue, racine, lien_en, lien_fr)}

<main id="contenu">
<section class="hero">
  <div class="conteneur">
    <div class="hero-texte">
      <h1>{t['h1']}</h1>
      <p class="sous">{t['sous']}</p>
      <div class="boutons">
        <a class="bouton plein" href="{d}{m['p_installer']}.html">{t['b_installer']}</a>
        <a class="bouton vide" href="{d}">{t['b_docs']}</a>
      </div>
      <p><a href="{d}{m['nouveautes']}.html">{t['b_nouveautes']}</a></p>
    </div>
    <ul class="baie" aria-label="{t['baie']}">{baie}</ul>
  </div>
</section>

<section class="sombre cinq">
  <div class="conteneur">
    <div>
      <h2>{t['pq_h2']}</h2>
      <p>{t['pq_p']}</p>
      <p>{t['pq_p2']}</p>
      <dl class="chiffres">{chiffres}</dl>
    </div>
    <ul class="baie"><li class="mirador"><div><img src="{racine}assets/icon.svg" alt="" width="26" height="26"><strong>Mirador</strong><span>{t['port']}</span></div></li>{libres}</ul>
  </div>
</section>

<section id="{an_fonctions}">
  <div class="conteneur">
    <div class="titre-section">
      <h2>{t['f_h2']}</h2>
      <p>{t['f_p']}</p>
    </div>
    <fieldset class="console"><legend>{t['f_h2']}</legend>
{console}    </fieldset>
  </div>
</section>

<section class="claire prevenir">
  <div class="conteneur">
    <div>
      <h2>{t['n_h2']}</h2>
      <p class="chapo">{t['n_p']}</p>
      <ul class="mots grands">{liste(t['canaux'])}</ul>
    </div>
    <div class="telephones">{image('phone-overview', t['n_alt'][0], (390, 844), ' class="telephone"')}{image('phone-probes', t['n_alt'][1], (390, 844), ' class="telephone"')}</div>
  </div>
</section>

<section>
  <div class="conteneur">
    <h2>{t['r_h2']}</h2>
    <div class="reconnus">{reconnus}</div>
  </div>
</section>

<section id="{t['ap_id']}" class="claire">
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

<section id="{an_agents}">
  <div class="conteneur">
    <div class="titre-section">
      <h2>{t['a_h2']}</h2>
      <p>{t['a_p']}</p>
    </div>
    <div class="agents">{agents}</div>
    <p class="liens"><a href="{d}{m['guides'][1][0]}.html">{t['a_lien']}</a><a href="{d}agents.html">{t['a_tous']}</a></p>
  </div>
</section>

<section id="{an_securite}" class="claire">
  <div class="conteneur">
    <div class="titre-section">
      <h2>{t['s_h2']}</h2>
      <p>{t['s_p']}</p>
    </div>
    <div class="grille-securite">{securite}</div>
  </div>
</section>

<section id="{an_taille}">
  <div class="conteneur">
    <div class="titre-section">
      <h2>{t['d_h2']}</h2>
      <p>{t['d_p']}</p>
    </div>
    <div class="defile" tabindex="0" role="region" aria-label="{m['sections'][3][1]}"><table class="tableau"><thead><tr>{entetes}</tr></thead><tbody>{lignes}</tbody></table></div>
    <p class="note">{t['d_note']}</p>
  </div>
</section>

<section id="{t['start']}" class="sombre demarrer">
  <div class="conteneur">
    <div>
      <h2>{t['g_h2']}</h2>
      <p>{t['g_p']}</p>
      <div class="boutons"><a class="bouton plein" href="{d}{m['p_installer']}.html">{t['b_installer']}</a></div>
      <h3>{t['fin_h2']}</h3>
      <p>{t['fin_p']}</p>
      <p class="liens"><a href="{DEPOT}">{t['fin_b1']}</a><a href="{DEPOT}/releases">{t['fin_b2']}</a></p>
    </div>
    <ol class="etapes">{etapes}</ol>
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
    vide = '<li class="libre">404</li>'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>404 — Mirador</title>
<meta name="robots" content="noindex">
<link rel="icon" href="{URL}assets/icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{URL}assets/style.css">
</head>
<body class="page-404">
<main class="conteneur">
<a class="marque" href="{URL}"><img src="{URL}assets/icon.svg" alt="" width="28" height="28"><span>Mirador</span></a>
<h1 class="cache">404</h1>
<ul class="baie" aria-hidden="true"><li class="u"><strong>Mirador</strong><i class="grille"></i><i class="voyant"></i></li>{vide}<li class="u"><strong>Documentation</strong><i class="grille"></i><i class="voyant"></i></li></ul>
<div class="deux">
{bloc("fr", "Cet emplacement est vide", "La page a peut-être changé de nom. Repartez de l'accueil ou de la documentation.", "Accueil", "Documentation")}
{bloc("en", "This slot is empty", "The page may have been renamed. Start again from the home page or the documentation.", "Home", "Documentation")}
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
