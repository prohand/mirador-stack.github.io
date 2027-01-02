// SPDX-License-Identifier: GPL-3.0-or-later
// Captures des guides illustrés (guides/), prises sur la démo de mirador-stack.
//
//   DEMO=http://127.0.0.1:18080 SESSION=etat.json node outils/captures-guides.js DOSSIER [noms…]
//
// SESSION : cookies d'une session ouverte sur la démo (storageState de Playwright).
// NEUF : adresse d'un serveur neuf, sans compte, pour la page du premier compte.
// Écrit DOSSIER/<langue>/<nom>[-nuit].png, et la place des repères numérotés dans
// outils/reperes.json : chacun est attaché à un élément de la page, pas à des pixels.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const DEMO = process.env.DEMO || 'http://127.0.0.1:18080';
const NEUF = process.env.NEUF;
const [dossier, ...choix] = process.argv.slice(2);
const REPERES = path.join(__dirname, 'reperes.json');

// Un élément : sélecteur CSS, ou [sélecteur, texte français, texte anglais].
// Un repère : [élément, côté] ; d = à droite, g = à gauche, h = coin en haut à droite, b = dessous, c = dedans.
// de / a : la capture va du premier élément au second. marge : espace au-dessus et en dessous.
const VUES = {
  'guide-first-account': { neuf: true, url: '/first-admin', de: 'h1', a: ['button', 'Créer le compte', 'Create the account'], cadre: { x: 200, l: 600 }, marge: 22, bas: 16,
    reperes: [[['label', 'Jeton', 'Token'], 'd'], [['label', 'Nom', 'Name'], 'd'], [['button', 'Créer le compte', 'Create the account'], 'd']] },
  'guide-setup': { url: '/setup', de: 'main h1', a: ['main section, main .carte', '2. Adresses', '2. Addresses'],
    reperes: [[['main h2', '1. Langue et heure', '1. Language and time'], 'd'], [['main h2', '2. Adresses', '2. Addresses'], 'd']] },
  'guide-add-machine': { url: '/machines/add', de: 'main h1', a: ['main button', "Créer la commande d'installation", 'Create the install command'], marge: 6, bas: 14,
    avant: () => { const e = [...document.querySelectorAll('main *')].find(x => /^(Adresse d'ingestion pas|Ingestion address not|The ingestion)/.test(x.textContent.trim()) && x.children.length < 3); if (e) e.remove(); const n = document.querySelector('main input[name=nom]') || [...document.querySelectorAll('main input[type=text]')].find(i => i.offsetParent); if (n) n.value = 'web01'; },
    reperes: [['main .choix-ajout a.choisi', 'h'], ['main input[name=nom]', 'c'], [['main button', "Créer la commande d'installation", 'Create the install command'], 'd']] },
  'guide-approve': { url: '/machines', de: 'main h1', a: 'main summary:has(.puce) .bouton, main summary:has(.puce)', remplacer: [['nouvelle-vm', 'web01']],
    reperes: [['main summary:has(.puce) .bouton', 'g']] },
  'guide-channels': { url: '/settings/notifications', de: ['main h2', 'État', 'Status'], a: ['main summary, main h3, main strong, main b', 'Mail', 'Email'], bas: 70,
    reperes: [[['main summary, main h3, main strong, main b', 'Telegram', 'Telegram'], 'd'], [['main button, main summary, main a', "Activer l'envoi", 'Enable sending'], 'g']] },
  'guide-alerts': { url: '/alerts', de: 'main h1', haut: 470,
    reperes: [['main .actions-alerte .menu-carte > summary', 'g'], [['main button, main summary', 'Silence 1 h', 'Silence 1 h'], 'h'], [['main nav a, main a, main button', 'Historique', 'History'], 'd']] },
  'guide-attack-map': { url: '/cybersecurity?vue=adresses&pays=DE', de: ['main h2', "D'où viennent les attaques", 'Where attacks come from'], haut: 500, larg: 1300,
    reperes: [['main a.ca-passees', 'h'], ['main a.ca-arretees', 'h'], [['main .segment a', 'Depuis hier', 'Since yesterday'], 'g']] },
  'guide-attack-country': { url: '/cybersecurity?vue=adresses&pays=DE', de: ['main button, main a, main summary', 'Voir les adresses', 'See the addresses'], haut: 215, marge: 60, larg: 1300, cadreDe: 'main .ca-detail',
    reperes: [[['main h4', "Réseaux d'où ça vient", 'Networks they come from'], 'd'], [['main .ca-reseaux dd a', 'Bloquer', 'Block'], 'b'], [['main h4', 'Ce qui est visé', 'What is targeted'], 'd']] },
  'guide-address': { url: '/address?ip=89.248.165.73&periode=1', de: '#pare-feu', haut: 330, larg: 1300, remplacer: [['89.248.165.', '203.0.113.']],
    reperes: [[['#pare-feu th', 'Port ou protocole', 'Port or protocol'], 'd'], [['#pare-feu th', 'Règle', 'Rule'], 'd'], [['#pare-feu th', 'Paquets bloqués', 'Blocked packets'], 'g']] },
  'guide-backups': { url: '/backups', de: 'main h1', haut: 705,
    reperes: [[['main small', 'À regarder', 'Needs attention'], 'd'], ['main a.btn-erreur', 'd'], [['main a', 'nas-backup', 'nas-backup'], 'd']] },
  'guide-backups-detected': { url: '/backups', de: '#proposees', a: ['#proposees button', 'Suivre la sélection', 'Track the selection'], bas: 24,
    avant: () => { const d = document.querySelector('#proposees'); d.open = true; [...d.querySelectorAll('tbody input[type=checkbox]')].slice(1, 4).forEach(c => c.click());
      // Liste courte, pour voir le bouton sous les lignes.
      [...d.querySelectorAll('tbody tr')].slice(5).forEach(l => l.remove()); [...d.querySelectorAll('*')].filter(e => getComputedStyle(e).position === 'sticky').forEach(e => { e.style.position = 'static'; }); },
    reperes: [['#proposees tbody tr:nth-child(2) input[type=checkbox]', 'g'], [['#proposees button', 'Suivre la sélection', 'Track the selection'], 'd'], [['#proposees tbody tr:nth-child(3) summary', 'Suivre', 'Track'], 'g']] },
  'guide-coverage': { url: '/backups#couverture', de: ['main a, main button', 'Couverture', 'Coverage'], haut: 420,
    reperes: [[['main a, main button', 'Couverture', 'Coverage'], 'h'], [['main summary, main button', 'Que faire ▾', 'What to do ▾'], 'g']] },
  'guide-probe-add': { url: '/probes?quoi=http', de: 'main h1', a: ['main button', 'Ajouter la sonde', 'Add the probe'], marge: 6, bas: 16,
    champs: { cible: 'https://www.example.org/', contenu: ['Bienvenue', 'Welcome'] },
    reperes: [[['main .choix-ajout a', 'Page web', 'Web page'], 'h'], ['main input[name=cible]', 'c'], ['main input[name=contenu]', 'c'], [['main button', 'Ajouter la sonde', 'Add the probe'], 'd']] },
  'guide-probes': { url: '/probes', de: 'main h1', haut: 640,
    reperes: [[['main th button, main th', 'Dispo 24 h', 'Uptime 24 h'], 'g'], ['main tbody tr:first-child button', 'b'], [['main a', '+ Ajouter une sonde', '+ Add a probe'], 'g']] },
  'guide-logs': { url: '/logs?q=error&periode=6h', de: 'main h1', haut: 760,
    reperes: [['main input[name=q]', 'c'], ['main a[href*="level=err%2B"]:not(summary ~ * a)', 'd'], [['main a, main button', 'Messages regroupés', 'Grouped messages'], 'd'], [['main summary, main button', 'Alerter ▾', 'Alert ▾'], 'h']] },
  'guide-log-alert': { url: '/logs/alerts?requete=q%3Derror', de: ['main h2', 'Nouvelle alerte', 'New alert'], a: ['main button', 'Enregistrer', 'Save'], bas: 24,
    champs: { nom: ['Erreurs en série', 'Errors in a row'] },
    reperes: [['main input[name=seuil]', 'c'], ['main select[name=gravite]', 'd']] },
  'guide-packages': { url: '/system-updates', de: 'main h1', haut: 640,
    reperes: [[['main a', 'Par machine', 'Per machine'], 'g'], [['main a', 'Relevé en échec', 'Report failed'], 'd'], [['main a, main summary, main button', 'Voir les paquets ▾', 'Show packages ▾'], 'g']] },
  'guide-server-update': { url: '/settings/server', de: ['main small, main dt', 'Version installée', 'Installed version'], a: ['main a', 'Mises à jour des agents', 'Agent updates'], bas: 10,
    remplacer: [['dev', '0.59.0']],
    reperes: [['main input[name=code]', 'c'], [['main button', 'Mettre à jour', 'Update'], 'd'], [['main a', 'Mises à jour des agents', 'Agent updates'], 'd']] },
  'guide-agents-update': { url: '/updates', de: ['main h2', 'Déployer la version', 'Deploy version'], a: ['main button', 'Déployer 0', 'Deploy 0'], bas: 30, remplacer: [['0.49.0', '0.60.0'], ['v0.6.3', 'v0.60.0']],
    avant: () => { const e = [...document.querySelectorAll('main p, main small')].find(x => /403/.test(x.textContent)); if (e) e.remove(); document.querySelectorAll('main input[placeholder]').forEach(i => { i.placeholder = i.placeholder.replace('v0.6.3', 'v0.60.0'); }); },
    reperes: [[['main button', 'Importer', 'Import'], 'd'], [['main button', 'Essayer', 'Test'], 'd'], [['main button', 'Déployer 0', 'Deploy 0'], 'd']] },
  'guide-crowdsec-setup': { url: '/crowdsec?vue=reglages', de: ['main summary', 'Suivre un autre CrowdSec', 'Follow another CrowdSec'], a: ['main button', 'Tester et enregistrer', 'Test and save'], bas: 24, larg: 900,
    avant: () => { document.querySelectorAll('main details:has(input[name=adresse])').forEach((d, i, l) => { if (i < l.length - 1) d.remove(); else d.open = true; }); },
    champs: { adresse: 'http://crowdsec:8080', mdp: 'exemple-de-mot-de-passe', nom: ['maison', 'home'], prive: true },
    reperes: [['main input[name=adresse]', 'c'], ['main input[name=mdp]', 'c'], [['main button', 'Tester et enregistrer', 'Test and save'], 'd']] },
  'guide-crowdsec': { url: '/crowdsec', de: 'main h1', haut: 1180, larg: 1200,
    reperes: [['main .cs-ecart:last-child', 'd'], [['main h2', 'À regarder', 'Needs attention'], 'd']] },
  'guide-crowdsec-ban': { url: '/crowdsec?vue=bannissements', de: 'main h1', haut: 760, larg: 1200,
    avant: () => { document.querySelector('main details:has(select[name=duree])').open = true; }, champs: { ip: '203.0.113.7' },
    reperes: [['main input[name=ip]', 'c'], [['main button', 'Appliquer dans CrowdSec', 'Apply in CrowdSec'], 'd']] },
};

// Dans la page : trouve l'élément visible demandé et renvoie sa place.
const place = ([quoi, rang]) => {
  const [css, ...mots] = Array.isArray(quoi) ? quoi : [quoi];
  const mot = mots[rang];
  const net = t => t.replace(/\s+/g, ' ').trim();
  const vus = [...document.querySelectorAll(css)].filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; });
  const e = !mot ? vus[0] : vus.find(x => net(x.textContent) === mot) || vus.filter(x => net(x.textContent).startsWith(mot)).pop();
  if (!e) return null;
  // Titre ou cellule : la place du texte, pas celle du bloc entier.
  const zone = document.createRange(); zone.selectNodeContents(e);
  const r = (/^(H\d|SMALL|TH|DT|LABEL)$/.test(e.tagName) ? zone : e).getBoundingClientRect();
  return { x: r.x + scrollX, y: r.y + scrollY, l: r.width, h: r.height };
};

async function une(nav, langue, nom, mode, reperes) {
  const v = VUES[nom];
  const rang = langue === 'fr' ? 0 : 1;
  const cx = await nav.newContext({
    bypassCSP: true, ignoreHTTPSErrors: !!v.neuf, storageState: v.neuf ? undefined : process.env.SESSION,
    locale: langue === 'fr' ? 'fr-FR' : 'en-US', timezoneId: 'Europe/Paris', colorScheme: mode === 'nuit' ? 'dark' : 'light',
    viewport: { width: v.neuf ? 1000 : (v.larg || 1000) + 240, height: 1400 }, deviceScaleFactor: 1.5,
  });
  const p = await cx.newPage();
  await p.goto((v.neuf ? NEUF : DEMO) + v.url);
  await p.addStyleTag({ content: '.bandeau.admin,.etat-ombre{display:none!important}*{caret-color:transparent!important}' });
  await p.waitForTimeout(1500);
  if (v.avant) await p.evaluate(v.avant);
  // Champs remplis pour l'image : le dernier du même nom, visible (rien n'est envoyé).
  for (const [champ, x] of Object.entries(v.champs || {})) await p.evaluate(([champ, x]) => {
    const e = [...document.querySelectorAll(`main [name="${champ}"]`)].filter(i => i.offsetParent).pop();
    if (x === true) e.checked = true; else e.value = x;
  }, [champ, Array.isArray(x) ? x[rang] : x]);
  for (const [a, b] of v.remplacer || []) await p.evaluate(([a, b]) => {
    document.querySelectorAll('input').forEach(i => { i.value = i.value.replace(a, b); });
    const w = document.createTreeWalker(document.body, 4);
    while (w.nextNode()) w.currentNode.data = w.currentNode.data.replaceAll(a, b);
  }, [a, b]);
  await p.waitForTimeout(200);
  const cadre = v.cadre ? v.cadre : await p.evaluate(() => { const r = document.querySelector('main').getBoundingClientRect(); return { x: r.x, l: r.width }; });
  if (v.cadreDe) { const r = await p.evaluate(place, [v.cadreDe, rang]); cadre.x = r.x - 14; cadre.l = r.l + 28; }
  const de = await p.evaluate(place, [v.de, rang]), a = v.a && await p.evaluate(place, [v.a, rang]);
  if (!de || (v.a && !a)) { console.log(`${langue} ${nom} : début ou fin introuvable`); await cx.close(); return; }
  const marge = v.marge ?? 18;
  const y = Math.max(0, de.y - marge), h = v.haut || a.y + a.h + (v.bas ?? 22) - y;
  await p.screenshot({ path: path.join(dossier, langue, nom + (mode === 'nuit' ? '-nuit' : '') + '.png'), fullPage: true, clip: { x: cadre.x, y, width: cadre.l, height: h } });
  if (mode === 'jour') {
    const points = [], ecart = cadre.l / 40 + 2;  // une capture large est plus réduite sur la page
    for (const [quoi, cote] of v.reperes) {
      const r = await p.evaluate(place, [quoi, rang]);
      if (!r) { console.log(`${langue} ${nom} : repère introuvable ${JSON.stringify(quoi)}`); continue; }
      const px = cote === 'g' ? r.x - ecart : cote === 'c' ? r.x + r.l - 22 : cote === 'h' ? r.x + r.l + 5 : cote === 'b' ? r.x + r.l / 2 : r.x + r.l + ecart;
      const py = cote === 'h' ? r.y - 5 : cote === 'b' ? r.y + r.h + 22 : r.y + r.h / 2;
      points.push([+((px - cadre.x) / cadre.l * 100).toFixed(1), +((py - y) / h * 100).toFixed(1)]);
    }
    (reperes[langue] ||= {})[nom] = { l: Math.round(cadre.l), h: Math.round(h), points };
  }
  await cx.close();
}

(async () => {
  const nav = await chromium.launch();
  const reperes = fs.existsSync(REPERES) ? JSON.parse(fs.readFileSync(REPERES, 'utf8')) : {};
  const file = [];
  for (const l of ['fr', 'en']) {
    fs.mkdirSync(path.join(dossier, l), { recursive: true });
    for (const n of choix.length ? choix : Object.keys(VUES)) if (!VUES[n].neuf || NEUF) for (const m of ['jour', 'nuit']) file.push([l, n, m]);
  }
  await Promise.all([0, 1, 2, 3].map(async () => { while (file.length) { const t = file.shift(); await une(nav, ...t, reperes).catch(e => console.log(t.join(' '), e.message.slice(0, 200))); } }));
  fs.writeFileSync(REPERES, JSON.stringify(reperes, null, 1) + '\n');
  await nav.close();
})();
