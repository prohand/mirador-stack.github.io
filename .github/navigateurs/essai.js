// SPDX-License-Identifier: GPL-3.0-or-later
//
// Essai du site : chaque page, au téléphone, sur tablette et sur ordinateur,
// de jour et de nuit, puis les gestes (recherche, copie, onglets, console de
// l'accueil, menu du téléphone, anciens liens de l'aide).
//
//   node .github/navigateurs/essai.js [firefox webkit chromium]
//
// Sert le dossier du site lui-même. Liste tous les défauts, puis sort en
// erreur (code 1) s'il y en a.
'use strict';
const fs = require('node:fs');
const http = require('node:http');
const path = require('node:path');
const playwright = require('playwright');

const RACINE = path.join(__dirname, '..', '..');
const PUBLIC = 'https://prohand.github.io/mirador-stack.github.io/';
const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml',
  '.webp': 'image/webp', '.png': 'image/png', '.woff2': 'font/woff2' };
const navigateurs = process.argv.slice(2).length ? process.argv.slice(2) : ['firefox', 'webkit', 'chromium'];
const defauts = new Set();
const defaut = t => { if (!defauts.has(t)) { defauts.add(t); console.log('✗ ' + t); } };

function fichier(url) {
  let f = path.normalize(path.join(RACINE, decodeURIComponent(url)));
  if (!f.startsWith(path.normalize(RACINE + '/'))) return null;
  if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
  return fs.existsSync(f) ? f : null;
}

const serveur = http.createServer((q, r) => {
  const f = fichier(new URL(q.url, 'http://x').pathname);
  if (!f) { r.writeHead(404); r.end(); return; }
  r.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' });
  fs.createReadStream(f).pipe(r);
});

const pages = ['', 'fr'].flatMap(l => ['', 'docs'].flatMap(d => {
  const dossier = path.join(l, d);
  return fs.readdirSync(path.join(RACINE, dossier)).filter(f => f.endsWith('.html')).map(f => path.posix.join(l, d, f));
}));

// Dans la page : ce qui dépasse, les textes trop pâles, les ancres et les liens.
function regarder() {
  const large = document.documentElement.clientWidth;
  const trop = document.documentElement.scrollWidth > large + 1
    ? [...document.querySelectorAll('body *')].filter(e => e.getBoundingClientRect().right > large + 1).slice(0, 3).map(e => (typeof e.className === 'string' && e.className) || e.tagName) : null;
  const lire = c => (c.match(/[\d.]+/g) || []).map(Number);
  const lum = c => { const [r, v, b] = c.slice(0, 3).map(x => { x /= 255; return x <= 0.03928 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4; }); return 0.2126 * r + 0.7152 * v + 0.0722 * b; };
  const pales = new Set();
  for (const e of document.querySelectorAll('body *')) {
    if (!e.offsetParent || ![...e.childNodes].some(n => n.nodeType === 3 && n.data.trim())) continue;
    let f = e, fond = [255, 255, 255];
    while (f) { const c = lire(getComputedStyle(f).backgroundColor); if (c.length === 3 || c[3] > 0) { fond = c; break; } f = f.parentElement; }
    const a = lum(lire(getComputedStyle(e).color)), b = lum(fond), k = (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
    if (k < 4.5) pales.add(`${e.tagName} « ${e.textContent.trim().slice(0, 30)} » ${k.toFixed(1)}:1`);
  }
  const ids = [...document.querySelectorAll('[id]')].map(e => e.id);
  return { trop, pales: [...pales].slice(0, 4), ids, doubles: ids.filter((x, i) => ids.indexOf(x) !== i), liens: [...document.querySelectorAll('a[href]')].map(a => a.href),
    h1: document.querySelectorAll('h1').length, sansAlt: [...document.images].filter(i => !i.hasAttribute('alt')).length,
    images: [...document.querySelectorAll('img, source')].map(i => new URL(i.getAttribute('src') || i.getAttribute('srcset'), location).href) };
}

async function toutesLesPages(nav, nom, base) {
  const file = [], ids = {}, liens = [];
  for (const p of pages) for (const l of [390, 768, 1024, 1400]) for (const c of l === 390 || l === 1400 ? ['light', 'dark'] : ['light']) file.push([p, l, c]);
  const total = file.length;
  await Promise.all([0, 1, 2, 3].map(async () => {
    while (file.length) {
      const [p, large, couleurs] = file.shift(), ou = `${nom} ${p} ${large} px ${couleurs === 'dark' ? 'nuit' : 'jour'}`;
      const cx = await nav.newContext({ viewport: { width: large, height: 900 }, colorScheme: couleurs, locale: p.startsWith('fr') ? 'fr-FR' : 'en-US' });
      const page = await cx.newPage();
      // La page 404 charge le style par son adresse publique : servi d'ici.
      await page.route(PUBLIC + '**', r => { const f = fichier(new URL(r.request().url()).pathname.replace('/mirador-stack.github.io/', '/')); return f ? r.fulfill({ path: f }) : r.abort(); });
      page.on('pageerror', e => defaut(`${ou} : erreur de script, ${e.message}`));
      page.on('response', r => { if (r.status() >= 400) defaut(`${ou} : ${r.status()} ${r.url()}`); });
      try {
        await page.goto(base + p, { waitUntil: 'load' });
        const v = await page.evaluate(regarder);
        if (v.trop) defaut(`${ou} : la page déborde (${v.trop.join(', ')})`);
        for (const x of v.pales) defaut(`${ou} : trop pâle, ${x}`);
        if (large === 1400 && couleurs === 'light') {
          ids[p] = new Set(v.ids);
          if (v.h1 !== 1) defaut(`${p} : ${v.h1} titres h1`);
          if (v.sansAlt) defaut(`${p} : ${v.sansAlt} images sans texte de remplacement`);
          if (v.doubles.length) defaut(`${p} : identifiants en double, ${v.doubles.slice(0, 4).join(', ')}`);
          for (const h of v.liens) liens.push([p, h]);
          for (const h of new Set([...v.images, ...v.liens])) if (h.startsWith(base) && !fichier(new URL(h).pathname)) defaut(`${p} : ${h.slice(base.length)} n'existe pas`);
        }
      } catch (e) { defaut(`${ou} : ${e.message.split('\n')[0]}`); }
      await cx.close();
    }
  }));
  for (const [p, h] of liens) {
    if (!h.startsWith(base) || !h.includes('#')) continue;
    let [f, a] = h.slice(base.length).split('#');
    if (!f || f.endsWith('/')) f += 'index.html';
    if (a && ids[f] && !ids[f].has(decodeURIComponent(a))) defaut(`${p} : l'ancre ${f}#${decodeURIComponent(a)} n'existe pas`);
  }
  console.log(`${nom} : ${total} vues, ${liens.length} liens`);
}

async function gestes(nav, nom, base) {
  const verifier = (ok, texte) => { if (!ok) defaut(`${nom} : ${texte}`); };
  const cx = await nav.newContext({ viewport: { width: 1400, height: 900 }, locale: 'fr-FR' });
  const p = await cx.newPage();
  p.setDefaultTimeout(10000);
  p.on('pageerror', e => defaut(`${nom} : erreur de script, ${e.message}`));
  // Recherche au clavier.
  await p.goto(base + 'fr/docs/');
  await p.keyboard.press('/');
  await p.keyboard.type('sauvegarde');
  await p.waitForSelector('.resultats a');
  await p.keyboard.press('ArrowDown');
  await p.keyboard.press('Enter');
  await p.waitForURL(u => !u.pathname.endsWith('/fr/docs/'));
  // Onglets de terminaux et bouton Copier.
  await p.goto(base + 'fr/docs/ajouter-une-machine.html');
  await p.evaluate(() => { window.copie = ''; Object.defineProperty(navigator, 'clipboard', { configurable: true, value: { writeText: async t => { window.copie = t; } } }); });
  await p.locator('.onglets label').nth(1).click();
  await p.locator('.copier').first().click();
  verifier((await p.evaluate(() => window.copie)).includes('install/windows'), 'le bouton Copier ne prend pas la commande de l\'onglet choisi');
  // Console de l'accueil, à la souris puis au clavier.
  await p.goto(base + 'fr/');
  const choix = p.locator('.console input'), vus = () => p.evaluate(() => [...document.querySelectorAll('.ecran')].filter(e => e.offsetParent).map(e => e.querySelector('h3').textContent).join('|'));
  const avant = await vus();
  await choix.nth(3).check({ force: true });
  const apres = await vus();
  verifier(avant && apres && avant !== apres && !apres.includes('|'), `la console de l'accueil ne change pas d'écran (${avant} → ${apres})`);
  await choix.nth(3).focus();
  await p.keyboard.press('ArrowDown');
  verifier(await vus() !== apres, 'les flèches ne changent pas l\'écran de la console');
  // Anciens liens : aide.html#sondes doit mener au sujet.
  for (const [de, vers] of [['fr/docs/aide.html#sondes', '/fr/docs/aide-reseau-sondes.html#sondes'], ['docs/help.html#crowdsec', '/docs/help-cybersecurity.html#crowdsec']]) {
    await p.goto(base + de);
    await p.waitForURL(u => u.pathname + u.hash === vers).catch(() => defaut(`${nom} : ${de} ne mène pas à ${vers}`));
  }
  await cx.close();
  // Téléphone : le menu s'ouvre.
  const tel = await nav.newContext({ viewport: { width: 390, height: 844 }, locale: 'fr-FR' });
  const t = await tel.newPage();
  await t.goto(base + 'fr/');
  await t.locator('.menu-tel summary').click();
  verifier(await t.locator('.menu-tel nav a').first().isVisible(), 'le menu du téléphone ne s\'ouvre pas');
  await tel.close();
  // Sans script : tout se lit, sans bouton qui ne ferait rien.
  const sans = await nav.newContext({ javaScriptEnabled: false, viewport: { width: 1400, height: 900 } });
  const s = await sans.newPage();
  await s.goto(base + 'fr/docs/installer.html');
  verifier(!await s.locator('.copier').first().isVisible(), 'le bouton Copier est montré sans script');
  await sans.close();
}

serveur.listen(0, '127.0.0.1', async () => {
  const base = `http://127.0.0.1:${serveur.address().port}/`;
  for (const nom of navigateurs) {
    const nav = await playwright[nom].launch();
    await toutesLesPages(nav, nom, base);
    await gestes(nav, nom, base).catch(e => defaut(`${nom} : ${e.message.split('\n')[0]}`));
    await nav.close();
  }
  serveur.close();
  console.log(defauts.size ? `${defauts.size} défaut(s)` : 'Tout va bien.');
  process.exit(defauts.size ? 1 : 0);
});
