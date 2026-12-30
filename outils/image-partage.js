// SPDX-License-Identifier: GPL-3.0-or-later
// Images d'aperçu des liens partagés (assets/img/og.png et og-fr.png), prises
// sur l'accueil : le titre et la baie, en 1200 × 630.
//   python3 -m http.server 8000 & SITE=http://127.0.0.1:8000/ node outils/image-partage.js
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const nav = await chromium.launch();
  for (const [page, nom] of [['', 'og'], ['fr/', 'og-fr']]) {
    const p = await (await nav.newContext({ viewport: { width: 1200, height: 630 }, locale: page ? 'fr-FR' : 'en-US' })).newPage();
    await p.goto(process.env.SITE + page);
    await p.addStyleTag({ content: '.entete,.hero .boutons,.hero .boutons+p{display:none}.hero{height:630px;overflow:hidden}.hero .conteneur{grid-template-columns:400px 1fr;gap:44px;width:1100px}.hero-texte{position:static;padding-top:80px}.hero h1{font-size:74px}.hero .sous{font-size:21px}' });
    await p.waitForLoadState('networkidle');
    await p.screenshot({ path: path.join(__dirname, '..', 'assets', 'img', nom + '.png') });
  }
  await nav.close();
})();
