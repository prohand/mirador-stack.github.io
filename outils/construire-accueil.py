#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Pages d'accueil du site : index.html (anglais) et fr/index.html (français).

Usage : python3 outils/construire-accueil.py

Un seul gabarit, deux tables de textes : les deux langues gardent la même
structure. Modifier les textes ici, puis relancer le script.
"""
import os

from commun import DEPOT, GITHUB_SVG, MOTS, SCRIPT_REDIRECTION, docs, entete, pied

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = "https://prohand.github.io/mirador-stack.github.io/"

ICONES = {
    "linux": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9l3 3-3 3M13 15h4"/></svg>',
    "windows": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M3 5.5l7.5-1v7H3zM12.5 4.2L21 3v8.5h-8.5zM3 12.5h7.5v7L3 18.5zM12.5 12.5H21V21l-8.5-1.2z"/></svg>',
    "cadenas": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>',
    "bouclier": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg>',
    "signe": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 15l2 2 4-4"/></svg>',
    "base": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><ellipse cx="12" cy="6" rx="8" ry="3"/><path d="M4 6v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/></svg>',
    "ecran": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/></svg>',
    "code": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 18l-6-6 6-6M15 6l6 6-6 6"/></svg>',
}
FLECHE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

T = {
    "en": {
        "titre": "mirador-stack — lightweight, self-hosted monitoring for Linux, Windows and FreeBSD",
        "description": "Metrics, logs, alerts, notifications and dashboards in one small Go server. Agents that open no port. Self-hosted, free software (GPL-3.0).",
        "og_titre": "mirador-stack — monitoring that fits in one small server",
        "saut": "Skip to content",
        "etiquette_b": "GPL-3.0", "etiquette": "Free software · self-hosted",
        "h1": 'Monitoring that fits in <span class="degrade">one small server</span>',
        "sous": "Metrics, logs, alerts, notifications and dashboards for your Linux, Windows and FreeBSD machines, in a single Go binary. Agents push over HTTPS and never open a port.",
        "b_demarrer": "Get started", "b_docs": "Read the docs", "b_nouveautes": "See what's new in the latest version",
        "commande": "One container to run", "alt_principale": "mirador overview: machines, alerts and resource usage at a glance",
        "systemes": "Agents for",
        "chiffres": [("&lt;&nbsp;256&nbsp;MiB", "server memory, 50 machines"), ("&lt;&nbsp;30&nbsp;MiB", "per agent"), ("0", "ports opened by agents"), ("5&nbsp;→&nbsp;1,500", "machines per server")],
        "pq_sur": "Why mirador", "pq_h2": "One server instead of five",
        "pq_p": "A classic monitoring stack is five tools to install, secure, upgrade and back up. mirador does the same job in one process, with a memory budget you can hold in your head.",
        "pile": [("Time-series database", "Prometheus, VictoriaMetrics"), ("Log store", "Loki, Elasticsearch"), ("Dashboards", "Grafana"), ("Alert engine", "vmalert, rules"), ("Alert routing", "Alertmanager")],
        "un_titre": "mirador-server", "un_p": "One binary, one configuration, one backup.",
        "un_liste": ["Metrics (PromQL)", "Logs", "Alerts", "Notifications", "Dashboards", "Web interface", "Encrypted backups", "Signed updates"],
        "f_sur": "Features", "f_h2": "Everything you look at, in one place",
        "f_p": "Built for the people who run the servers: clear pages, sensible defaults, and nothing to assemble.",
        "c_machines": ("Machines", "Everything about a machine on one page", "CPU, memory, disks, network, services, containers, pending updates and logs, live and over months, with the alerts that concern it.", "Machine page with live CPU, memory, network and disk charts"),
        "c_ombre": ("Shadow mode", "Trust before you notify", "Every rule is computed, nothing is sent. Turn notifications on when the alerts look right.", "0", "notification sent until you decide"),
        "c_logs": ("Logs", "Logs next to the metrics", "journald, Docker and Windows event logs, searched by machine, level or text. New patterns are flagged; secrets are masked before sending.", "Log search with histogram and levels"),
        "c_alertes": ("Alerts", "Alerts that do not wake you for nothing", "PromQL rules with silences, maintenance windows, dependencies and grouping. Import your Prometheus and vmalert rules.", "Alerts grouped by machine"),
        "c_canaux": ("Notifications", "Where your team already is", "One rule, the channels of your choice, by severity."),
        "canaux": ["E-mail", "Telegram", "ntfy", "Gotify", "Discord", "Slack", "Microsoft Teams", "Matrix", "Pushover", "Webhooks", "Olvid", "Web push"],
        "c_web": ("Web traffic", "What your web servers really receive", "nginx, Apache, Traefik, Caddy, HAProxy and Nginx Proxy Manager access logs read by the agent: requests, errors, response times (p95) and volume per site, live and over 30 days. Optional module.", "Live web traffic: requests per second by response code, p95 and sent rate"),
        "c_requetes": ("HTTP requests", "Every request, live", "Filter by machine, site, code, method, path, client, country or slowness. Create an alert from a filter, or block an address with ready-to-copy nft or iptables commands.", "Live list of HTTP requests with filters"),
        "c_sauvegardes": ("Backups", "Every backup, whatever the tool", "Proxmox VE and Backup Server, systemd timers and containers, Windows Server Backup and Veeam Agent read by the agent; any other tool through a ping URL compatible with Healthchecks.io. Failed, late or unusual runs, machines with no backup at all, datastore space and verification, reminders for backups done by hand. Optional module.", "Backups page: tracked backups, failures, late and unusual runs, machines without backup"),
        "c_outils": ("Compatible", "Already speaks your tools", "Recognised by name, or through a ping URL (/start, /fail, size and file count)."),
        "outils": ["Proxmox VE", "Proxmox Backup Server", "restic", "borg", "borgmatic", "kopia", "rclone", "rsync", "Duplicati", "pg_dump", "Windows Server Backup", "Veeam Agent", "Hyper Backup", "Healthchecks.io"],
        "c_tableaux": ("Dashboards", "Dashboards you edit in the browser", "Built-in dashboards for servers, containers and the fleet, your own with PromQL help as you type, wall screen mode.", "Linux servers dashboard"),
        "a_sur": "Agents", "a_h2": "One command per machine, or one token for a thousand",
        "a_p": "Each machine enrols with a token and waits for your approval. For large fleets, a deployment token covers up to 10,000 machines through Ansible, a GPO or Intune. Devices without an agent are read by a LAN collector: SNMP, UniFi, syslog, NetFlow, Prometheus exporters and server management cards (iDRAC, iLO, IPMI); it also suggests probes for the services it finds. Everything then appears on a network map drawn on its own: subnets, hypervisors and their guests, switch ports.",
        "linux": ("Linux", "Any distribution with systemd: Debian, Ubuntu, RHEL, Rocky, Alma, Fedora, openSUSE, Arch… Pending updates from apt, dnf or zypper. SELinux handled.", ["amd64", "arm64", "armv7 · Raspberry Pi"]),
        "windows": ("Windows", "Server 2016 to 2025, Windows 10 and 11. A service under a virtual account with no admin rights. PowerShell, or an MSI for GPO and Intune.", ["amd64", "arm64", "MSI"]),
        "exemple": "mirador.example.org",
        "ajout_h3": "The interface writes the commands for you",
        "ajout_p": "Linux, PowerShell, MSI, and the file to drop next to the MSI for a GPO. New machines then wait in <em>To approve</em>: one by one, or all at once.",
        "ajout_liste": ["FreeBSD 14 and 15: POSIX sh script, rc.d service", "Outgoing HTTP(S) proxy (<code>--proxy</code>)", "Company certificate authority (<code>--ca</code>)", "Install scripts in English or French", "Signed automatic updates on Linux"],
        "alt_ajout": "Add a machine: commands for Linux, Windows and the MSI package",
        "s_sur": "Security", "s_h2": "Secure by default, not by option", "s_p": "The safe choice is the default one. Nothing to harden after the install.",
        "securite": [
            ("cadenas", "Mandatory 2FA", "TOTP or passkeys for every account, Argon2id passwords, login lock-out, single sign-on (OpenID Connect), read-only accounts limited to a site or a group."),
            ("bouclier", "Agents that only talk", "No listening port, no remote shell, no script in the configuration. Per-machine tokens, hashed, revocable, renewed on their own every 90 days."),
            ("signe", "Signed updates", "Ed25519 signatures for agents and server. Use the project's key, or build and sign with your own."),
            ("base", "Encrypted at rest", "Secrets and backups are encrypted. Backups run on their own; restore is documented step by step."),
            ("ecran", "Strict web interface", "Strict CSP with no inline script, CSRF protection, an audit log of every change, no external resource."),
            ("code", "Checked in CI", "Race detector, fuzzing, gosec, govulncheck and a licence check, on Linux and on a real Windows."),
        ],
        "d_sur": "Sizing", "d_h2": "From a homelab to a company fleet",
        "d_p": "Measured with simulated agents: 600 series every 30 s and log lines from each machine, more than 70 alert rules, no error in any run.",
        "d_entetes": ["Machines", "Memory (max)", "CPU (average)", "Written to disk", "Advised container"],
        "d_lignes": [("50", "157 MB", "~1 % of a core", "~1.6 GB / day", "300 MB, 1 CPU (default)"), ("200", "397 MB", "4 %", "~7 GB / day", "768 MB, 1 CPU"),
                     ("500", "838 MB", "11 %", "~13 GB / day", "1.5 GB, 1 CPU"), ("1,500", "2.2 GB", "32 %", "~39 GB / day", "4 GB, 2 CPUs")],
        "d_note": "One organisation per server (no multi-tenant mode). Agents: under 30 MiB of memory and well under 1 % of a CPU core.",
        "g_sur": "Get started", "g_h2": "Running in ten minutes",
        "g_p": "A Linux host with Docker, a DNS name pointing to it, ports 443 and 9440 open. mirador gets its own certificate, or sits behind your reverse proxy.",
        "etapes": [("Start the server", "Clone, set your DNS name, create the secret key, <code>docker compose up -d</code>."),
                   ("Create the first account", "Open <code>/first-admin</code> with the one-time token, set a password and 2FA."),
                   ("Follow the assistant", "Language, time zone and the modules you use. Everything else stays hidden."),
                   ("Add your machines", "<em>Machines › Add</em> gives the command to paste. Approve, and the data arrives.")],
        "g_liens": [("demarrage", "Quick start guide"), ("agents", "Installing agents"), ("distribution", "Official build or your own")],
        "terminal": "your server",
        "code": [("git clone https://github.com/prohand/mirador-stack.git", ""), ("cd mirador-stack/deploy/demarrage-rapide", ""),
                 ("cp .env.exemple .env", "MIRADOR_IMAGE (version), TZ"), ("nano server.conf", "MIRADOR_TLS_AUTO=your.dns.name"),
                 ("mkdir -p secrets &amp;&amp; openssl rand -base64 32 &gt; secrets/mirador_cle", ""),
                 ("sudo chown 65532:65532 secrets/mirador_cle server.conf", ""), ("sudo chmod 0400 secrets/mirador_cle server.conf", ""),
                 ("docker compose up -d", ""), ("docker logs mirador-server 2&gt;&amp;1 | grep mirador_premier_", "one-time token")],
        "fin_h2": 'Free software, <span class="degrade">for good</span>',
        "fin_p": "mirador-stack is released under the GNU GPL v3 or later. Run it, study it, change it and share it.",
        "fin_b1": "Source code", "fin_b2": "Releases",
        "pages": {"demarrage": "quickstart", "agents": "agents", "distribution": "distribution"},
    },
    "fr": {
        "titre": "mirador-stack — supervision légère et auto-hébergée pour Linux, Windows et FreeBSD",
        "description": "Métriques, logs, alertes, notifications et tableaux de bord dans un petit serveur Go. Des agents qui n'ouvrent aucun port. Auto-hébergé, logiciel libre (GPL-3.0).",
        "og_titre": "mirador-stack — toute la supervision dans un seul petit serveur",
        "saut": "Aller au contenu",
        "etiquette_b": "GPL-3.0", "etiquette": "Logiciel libre · auto-hébergé",
        "h1": 'Toute la supervision dans <span class="degrade">un seul petit serveur</span>',
        "sous": "Métriques, logs, alertes, notifications et tableaux de bord pour vos machines Linux, Windows et FreeBSD, dans un seul binaire Go. Les agents envoient en HTTPS et n'ouvrent jamais de port.",
        "b_demarrer": "Démarrer", "b_docs": "Lire la documentation", "b_nouveautes": "Voir les nouveautés de la dernière version",
        "commande": "Un seul conteneur à lancer", "alt_principale": "Vue d'ensemble de mirador : machines, alertes et ressources d'un coup d'œil",
        "systemes": "Agents pour",
        "chiffres": [("&lt;&nbsp;256&nbsp;Mio", "de mémoire serveur, 50 machines"), ("&lt;&nbsp;30&nbsp;Mio", "par agent"), ("0", "port ouvert par les agents"), ("5&nbsp;→&nbsp;1&nbsp;500", "machines par serveur")],
        "pq_sur": "Pourquoi mirador", "pq_h2": "Un serveur au lieu de cinq",
        "pq_p": "Une supervision classique, c'est cinq outils à installer, sécuriser, mettre à jour et sauvegarder. mirador fait le même travail dans un seul processus, avec une consommation mémoire facile à prévoir.",
        "pile": [("Base de séries temporelles", "Prometheus, VictoriaMetrics"), ("Stockage des logs", "Loki, Elasticsearch"), ("Tableaux de bord", "Grafana"), ("Moteur d'alertes", "vmalert, règles"), ("Routage des alertes", "Alertmanager")],
        "un_titre": "mirador-server", "un_p": "Un binaire, une configuration, une sauvegarde.",
        "un_liste": ["Métriques (PromQL)", "Logs", "Alertes", "Notifications", "Tableaux de bord", "Interface web", "Sauvegardes chiffrées", "Mises à jour signées"],
        "f_sur": "Fonctions", "f_h2": "Tout ce que vous regardez, au même endroit",
        "f_p": "Pensé pour ceux qui gèrent les serveurs : des pages claires, de bons réglages par défaut, rien à assembler.",
        "c_machines": ("Machines", "Tout sur une machine, sur une seule page", "CPU, mémoire, disques, réseau, services, conteneurs, mises à jour en attente et logs, en direct et sur des mois, avec les alertes qui la concernent.", "Page d'une machine avec les graphiques CPU, mémoire, réseau et disque en direct"),
        "c_ombre": ("Mode ombre", "La confiance avant les notifications", "Chaque règle est calculée, rien n'est envoyé. Activez les notifications quand les alertes vous conviennent.", "0", "notification envoyée tant que vous n'avez pas décidé"),
        "c_logs": ("Logs", "Les logs à côté des métriques", "journald, Docker et journaux d'événements Windows, cherchés par machine, niveau ou texte. Nouveaux messages signalés ; secrets masqués avant l'envoi.", "Recherche dans les logs avec histogramme et niveaux"),
        "c_alertes": ("Alertes", "Des alertes qui ne réveillent pas pour rien", "Règles PromQL avec silences, fenêtres de maintenance, dépendances et regroupement. Import de vos règles Prometheus et vmalert.", "Alertes regroupées par machine"),
        "c_canaux": ("Notifications", "Là où votre équipe se trouve déjà", "Une règle, les canaux de votre choix, selon la gravité."),
        "canaux": ["E-mail", "Telegram", "ntfy", "Gotify", "Discord", "Slack", "Microsoft Teams", "Matrix", "Pushover", "Webhooks", "Olvid", "Notifications web"],
        "c_web": ("Trafic web", "Ce que vos serveurs web reçoivent vraiment", "Journaux d'accès de nginx, Apache, Traefik, Caddy, HAProxy et Nginx Proxy Manager lus par l'agent : requêtes, erreurs, temps de réponse (p95) et volume par site, en direct et sur 30 jours. Module à activer.", "Trafic web en direct : requêtes par seconde par code de réponse, p95 et débit envoyé"),
        "c_requetes": ("Requêtes HTTP", "Chaque requête, en direct", "Filtres par machine, site, code, méthode, chemin, client, pays ou lenteur. Une alerte créée depuis un filtre, ou une adresse bloquée avec les commandes nft ou iptables prêtes à copier.", "Liste des requêtes HTTP en direct avec filtres"),
        "c_sauvegardes": ("Sauvegardes", "Toutes les sauvegardes, quel que soit l'outil", "Proxmox VE et Backup Server, timers systemd et conteneurs, Windows Server Backup et Veeam Agent lus par l'agent ; tout autre outil par une adresse de signal compatible Healthchecks.io. Échecs, retards, durées ou tailles inhabituelles, machines sans aucune sauvegarde, place et vérification des datastores, rappel des sauvegardes faites à la main. Module désactivable.", "Page Sauvegardes : sauvegardes suivies, échecs, retards, inhabituelles, machines sans sauvegarde"),
        "c_outils": ("Compatible", "Parle déjà à vos outils", "Reconnus par leur nom, ou par une adresse de signal (/start, /fail, taille et nombre de fichiers)."),
        "outils": ["Proxmox VE", "Proxmox Backup Server", "restic", "borg", "borgmatic", "kopia", "rclone", "rsync", "Duplicati", "pg_dump", "Windows Server Backup", "Veeam Agent", "Hyper Backup", "Healthchecks.io"],
        "c_tableaux": ("Tableaux de bord", "Des tableaux modifiables dans le navigateur", "Tableaux fournis pour les serveurs, les conteneurs et le parc, les vôtres avec une aide PromQL pendant la saisie, mode écran mural.", "Tableau de bord des serveurs Linux"),
        "a_sur": "Agents", "a_h2": "Une commande par machine, ou un jeton pour mille",
        "a_p": "Chaque machine s'inscrit avec un jeton et attend votre approbation. Pour un grand parc, un jeton de déploiement couvre jusqu'à 10 000 machines, par Ansible, une GPO ou Intune. Les équipements sans agent sont lus par un collecteur du réseau local : SNMP, UniFi, syslog, NetFlow, exporteurs Prometheus et cartes de gestion des serveurs (iDRAC, iLO, IPMI) ; il propose aussi des sondes pour les services qu'il trouve. Le tout apparaît sur un schéma réseau dessiné tout seul : sous-réseaux, hyperviseurs et leurs invités, ports des switchs.",
        "linux": ("Linux", "Toute distribution avec systemd : Debian, Ubuntu, RHEL, Rocky, Alma, Fedora, openSUSE, Arch… Mises à jour en attente lues avec apt, dnf ou zypper. SELinux pris en charge.", ["amd64", "arm64", "armv7 · Raspberry Pi"]),
        "windows": ("Windows", "Server 2016 à 2025, Windows 10 et 11. Un service sous compte virtuel, sans droits d'administrateur. PowerShell, ou un MSI pour GPO et Intune.", ["amd64", "arm64", "MSI"]),
        "exemple": "mirador.exemple.fr",
        "ajout_h3": "L'interface écrit les commandes pour vous",
        "ajout_p": "Linux, PowerShell, MSI, et le fichier à poser à côté du MSI pour une GPO. Les nouvelles machines attendent ensuite dans <em>À approuver</em> : une par une, ou toutes d'un coup.",
        "ajout_liste": ["FreeBSD 14 et 15 : script sh POSIX, service rc.d", "Proxy HTTP(S) sortant (<code>--proxy</code>)", "Autorité de certification d'entreprise (<code>--ca</code>)", "Scripts d'installation en français ou en anglais", "Mises à jour automatiques signées sous Linux"],
        "alt_ajout": "Ajouter une machine : commandes pour Linux, Windows et le paquet MSI",
        "s_sur": "Sécurité", "s_h2": "Sûr par défaut, pas en option", "s_p": "Le choix sûr est le choix par défaut. Rien à durcir après l'installation.",
        "securite": [
            ("cadenas", "2FA obligatoire", "TOTP ou clés d'accès (passkeys) pour chaque compte, mots de passe Argon2id, blocage après échecs, connexion unique (OpenID Connect), comptes en lecture limités à un site ou un groupe."),
            ("bouclier", "Des agents qui ne font que parler", "Aucun port en écoute, aucun shell à distance, aucun script dans la configuration. Jetons par machine, hachés, révocables, renouvelés tout seuls tous les 90 jours."),
            ("signe", "Mises à jour signées", "Signatures Ed25519 pour les agents et le serveur. La clé du projet, ou votre propre version signée avec la vôtre."),
            ("base", "Chiffré au repos", "Secrets et sauvegardes chiffrés. Les sauvegardes se font seules ; la restauration est documentée pas à pas."),
            ("ecran", "Interface stricte", "CSP stricte sans script en ligne, protection CSRF, journal d'audit de chaque changement, aucune ressource externe."),
            ("code", "Vérifié en CI", "Détection des accès concurrents, fuzzing, gosec, govulncheck et contrôle des licences, sous Linux et sur un vrai Windows."),
        ],
        "d_sur": "Dimensionnement", "d_h2": "Du homelab au parc d'entreprise",
        "d_p": "Mesuré avec des agents simulés : 600 séries toutes les 30 s et des lignes de logs par machine, plus de 70 règles d'alerte, aucune erreur.",
        "d_entetes": ["Machines", "Mémoire (max)", "CPU (moyenne)", "Écrit sur disque", "Conteneur conseillé"],
        "d_lignes": [("50", "157 Mo", "~1 % d'un cœur", "~1,6 Go / jour", "300 Mo, 1 CPU (par défaut)"), ("200", "397 Mo", "4 %", "~7 Go / jour", "768 Mo, 1 CPU"),
                     ("500", "838 Mo", "11 %", "~13 Go / jour", "1,5 Go, 1 CPU"), ("1 500", "2,2 Go", "32 %", "~39 Go / jour", "4 Go, 2 CPU")],
        "d_note": "Une organisation par serveur (pas de mode multi-client). Agents : moins de 30 Mio de mémoire et bien moins de 1 % d'un cœur.",
        "g_sur": "Démarrer", "g_h2": "En service en dix minutes",
        "g_p": "Un hôte Linux avec Docker, un nom DNS qui pointe dessus, les ports 443 et 9440 ouverts. mirador obtient son propre certificat, ou se place derrière votre proxy inverse.",
        "etapes": [("Lancer le serveur", "Cloner, indiquer votre nom DNS, créer la clé secrète, <code>docker compose up -d</code>."),
                   ("Créer le premier compte", "Ouvrir <code>/first-admin</code> avec le jeton à usage unique, choisir un mot de passe et la 2FA."),
                   ("Suivre l'assistant", "Langue, fuseau horaire et modules utilisés. Tout le reste reste masqué."),
                   ("Ajouter vos machines", "<em>Machines › Ajouter</em> donne la commande à coller. Approuvez, les données arrivent.")],
        "g_liens": [("demarrage", "Guide de démarrage"), ("agents", "Installer les agents"), ("distribution", "Version officielle ou la vôtre")],
        "terminal": "votre serveur",
        "code": [("git clone https://github.com/prohand/mirador-stack.git", ""), ("cd mirador-stack/deploy/demarrage-rapide", ""),
                 ("cp .env.exemple .env", "MIRADOR_IMAGE (version), TZ"), ("nano server.conf", "MIRADOR_TLS_AUTO=votre.nom.dns"),
                 ("mkdir -p secrets &amp;&amp; openssl rand -base64 32 &gt; secrets/mirador_cle", ""),
                 ("sudo chown 65532:65532 secrets/mirador_cle server.conf", ""), ("sudo chmod 0400 secrets/mirador_cle server.conf", ""),
                 ("docker compose up -d", ""), ("docker logs mirador-server 2&gt;&amp;1 | grep mirador_premier_", "jeton à usage unique")],
        "fin_h2": 'Un logiciel libre, <span class="degrade">pour de bon</span>',
        "fin_p": "mirador-stack est publié sous licence GNU GPL v3 ou ultérieure. Utilisez-le, étudiez-le, modifiez-le, partagez-le.",
        "fin_b1": "Code source", "fin_b2": "Versions",
        "pages": {"demarrage": "demarrage-rapide", "agents": "agents", "distribution": "distribution"},
    },
}

SYSTEMES = ["Debian", "Ubuntu", "RHEL", "Rocky", "Fedora", "openSUSE", "Raspberry Pi", "FreeBSD", "Windows Server", "Windows 11"]


def page(langue):
    t, m = T[langue], MOTS[langue]
    racine = "" if langue == "en" else "../"
    img = f"{racine}assets/img/{langue}/"
    an = m["ancres"]
    d = docs(langue, racine)
    lien_en, lien_fr = ("./", "fr/") if langue == "en" else ("../", "./")

    def case(cle, classe, image, decor=""):
        sur, h3, p, alt = t[cle]
        return f"""      <article class="case {classe} apparait">
        <span class="sur-titre">{sur}</span>
        <h3>{h3}</h3>
        <p>{p}</p>
        <div class="apercu{decor}"><img src="{img}{image}.webp" alt="{alt}" loading="lazy" width="1440" height="900"></div>
      </article>"""

    chiffres = "".join(f"<div><strong>{a}</strong><span>{b}</span></div>" for a, b in t["chiffres"])
    pile = "".join(f"<div><span>{a}</span><small>{b}</small></div>" for a, b in t["pile"])
    un = "".join(f"<li><span>{x}</span></li>" for x in t["un_liste"])
    canaux = "".join(f"<span>{c}</span>" for c in t["canaux"])
    o_sur, o_h3, o_p, o_n, o_legende = t["c_ombre"]
    n_sur, n_h3, n_p = t["c_canaux"]
    s_sur, s_h3, s_p = t["c_outils"]
    outils = "".join(f"<span>{x}</span>" for x in t["outils"])

    def carte_agent(cle, icone, code):
        nom, texte, pastilles = t[cle]
        p = "".join(f"<span>{x}</span>" for x in pastilles)
        return f"""      <div class="carte apparait">
        <div class="carte-tete"><div class="icone">{ICONES[icone]}</div><h3>{nom}</h3></div>
        <p>{texte}</p>
        <div class="pastilles">{p}</div>
<pre><code>{code}</code></pre>
      </div>"""

    ex = t["exemple"]
    code_linux = (f'<span class="p">$</span> curl -fsSLo install.sh \\\n'
                  f'    https://{ex}/api/agent/v1/install\n'
                  f'<span class="p">$</span> MIRADOR_JETON=… bash install.sh \\\n'
                  f'    --serveur https://{ex}')
    code_windows = (f'<span class="p">&gt;</span> msiexec /qn /i ^\n'
                    f'    mirador-agent-windows-amd64.msi ^\n'
                    f'    SERVEUR=https://{ex} JETON=…')
    ajout = "".join(f"<li><span>{x}</span></li>" for x in t["ajout_liste"])
    securite = "".join(f'<div class="apparait"><div class="icone">{ICONES[i]}</div><h3>{h}</h3><p>{p}</p></div>' for i, h, p in t["securite"])
    entetes = "".join(f"<th>{x}</th>" for x in t["d_entetes"])
    lignes = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in l) + "</tr>" for l in t["d_lignes"])
    etapes = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in t["etapes"])
    liens = "".join(f'<a href="{d}{T[langue]["pages"][k]}.html">{x} →</a>' for k, x in t["g_liens"])
    code = "\n".join(f'<span class="p">$</span> {c}' + (f'  <span class="c"># {n}</span>' if n else "") for c, n in t["code"])
    systemes = "".join(f"<li>{s}</li>" for s in SYSTEMES)

    return f"""<!DOCTYPE html>
<html lang="{langue}">
<head>
<meta charset="utf-8">
{SCRIPT_REDIRECTION if langue == 'en' else ''}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['titre']}</title>
<meta name="description" content="{t['description']}">
<meta property="og:title" content="{t['og_titre']}">
<meta property="og:description" content="{t['description']}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{'en_US' if langue == 'en' else 'fr_FR'}">
<meta property="og:image" content="{URL}assets/img/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#07080B">
<link rel="icon" href="{racine}assets/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{racine}assets/icon-192.png">
<link rel="alternate" hreflang="en" href="{URL}">
<link rel="alternate" hreflang="fr" href="{URL}fr/">
<link rel="stylesheet" href="{racine}assets/style.css">
</head>
<body>
<a class="saut" href="#contenu">{t['saut']}</a>
{entete(langue, racine, lien_en, lien_fr)}

<main id="contenu">
<section class="bandeau">
  <div class="conteneur">
    <span class="etiquette"><b>{t['etiquette_b']}</b>{t['etiquette']}</span>
    <h1>{t['h1']}</h1>
    <p class="sous">{t['sous']}</p>
    <div class="boutons">
      <a class="bouton plein" href="#{an['demarrer']}">{t['b_demarrer']}</a>
      <a class="bouton vide" href="{d}">{t['b_docs']}</a>
    </div>
    <p class="lien-nouveautes"><a href="{d}{m['pages']['nouveautes']}.html">{t['b_nouveautes']}</a></p>
    <div class="commande">{t['commande']} <code>docker compose up -d</code></div>
    <div class="vitrine-principale">
      <div class="fenetre"><div>
        <div class="barre"><i></i><i></i><i></i><span>{ex}</span></div>
        <img src="{img}overview.webp" alt="{t['alt_principale']}" width="1440" height="900" fetchpriority="high">
      </div></div>
    </div>
    <div class="systemes"><p>{t['systemes']}</p><ul>{systemes}</ul></div>
    <div class="chiffres">{chiffres}</div>
  </div>
</section>

<section id="pourquoi">
  <div class="conteneur">
    <div class="titre-section">
      <span class="sur-titre">{t['pq_sur']}</span>
      <h2>{t['pq_h2']}</h2>
      <p>{t['pq_p']}</p>
    </div>
    <div class="comparaison">
      <div class="pile-outils apparait">{pile}</div>
      <div class="fleche-comparaison">{FLECHE}</div>
      <div class="un-serveur apparait"><strong>{t['un_titre']}</strong><p>{t['un_p']}</p><ul>{un}</ul></div>
    </div>
  </div>
</section>

<section id="{an['fonctions']}" class="trait-haut">
  <div class="conteneur">
    <div class="titre-section">
      <span class="sur-titre">{t['f_sur']}</span>
      <h2>{t['f_h2']}</h2>
      <p>{t['f_p']}</p>
    </div>
    <div class="bento">
{case('c_machines', 'large', 'machine')}
      <article class="case texte-seul apparait">
        <span class="sur-titre">{o_sur}</span>
        <h3>{o_h3}</h3>
        <p>{o_p}</p>
        <div class="numero degrade">{o_n}</div>
        <p style="margin:0">{o_legende}</p>
      </article>
{case('c_logs', 'moitie', 'logs')}
{case('c_alertes', 'moitie', 'alerts')}
      <article class="case texte-seul apparait">
        <span class="sur-titre">{n_sur}</span>
        <h3>{n_h3}</h3>
        <p>{n_p}</p>
        <div class="canaux">{canaux}</div>
      </article>
{case('c_tableaux', 'large', 'dashboard')}
{case('c_web', 'moitie', 'web-traffic')}
{case('c_requetes', 'moitie', 'web-requests')}
{case('c_sauvegardes', 'large', 'backups')}
      <article class="case texte-seul apparait">
        <span class="sur-titre">{s_sur}</span>
        <h3>{s_h3}</h3>
        <p>{s_p}</p>
        <div class="canaux">{outils}</div>
      </article>
    </div>
  </div>
</section>

<section id="{an['agents']}" class="trait-haut">
  <div class="conteneur">
    <div class="titre-section">
      <span class="sur-titre">{t['a_sur']}</span>
      <h2>{t['a_h2']}</h2>
      <p>{t['a_p']}</p>
    </div>
    <div class="deux-colonnes">
{carte_agent('linux', 'linux', code_linux)}
{carte_agent('windows', 'windows', code_windows)}
    </div>
    <div class="bande-ajout">
      <div>
        <h3 style="font-size:1.6rem;letter-spacing:-.03em">{t['ajout_h3']}</h3>
        <p class="doux">{t['ajout_p']}</p>
        <ul>{ajout}</ul>
      </div>
      <div class="capture apparait"><img src="{img}add-machine.webp" alt="{t['alt_ajout']}" loading="lazy" width="1440" height="900"></div>
    </div>
  </div>
</section>

<section id="{an['securite']}" class="trait-haut">
  <div class="conteneur">
    <div class="titre-section centre">
      <span class="sur-titre">{t['s_sur']}</span>
      <h2>{t['s_h2']}</h2>
      <p>{t['s_p']}</p>
    </div>
    <div class="grille-securite">{securite}</div>
  </div>
</section>

<section id="{an['dimensionnement']}" class="trait-haut">
  <div class="conteneur">
    <div class="titre-section">
      <span class="sur-titre">{t['d_sur']}</span>
      <h2>{t['d_h2']}</h2>
      <p>{t['d_p']}</p>
    </div>
    <div class="defile"><table class="tableau"><thead><tr>{entetes}</tr></thead><tbody>{lignes}</tbody></table></div>
    <p class="note">{t['d_note']}</p>
  </div>
</section>

<section id="{an['demarrer']}" class="trait-haut">
  <div class="conteneur demarrage">
    <div>
      <span class="sur-titre">{t['g_sur']}</span>
      <h2>{t['g_h2']}</h2>
      <p class="doux">{t['g_p']}</p>
      <ol class="etapes">{etapes}</ol>
      <div class="liens-docs">{liens}</div>
    </div>
    <div class="terminal apparait">
      <div class="barre"><i></i><i></i><i></i><span>{t['terminal']}</span></div>
<pre><code>{code}</code></pre>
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


def main():
    for langue, chemin in (("en", "index.html"), ("fr", "fr/index.html")):
        with open(os.path.join(SITE, chemin), "w", encoding="utf-8") as f:
            f.write(page(langue))
        print(f"{langue} → {chemin}")


if __name__ == "__main__":
    main()
