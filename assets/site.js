// SPDX-License-Identifier: GPL-3.0-or-later
// Le seul script des pages : langue choisie, menu du téléphone, bouton « Copier »
// et recherche dans la documentation. Sans lui, tout le reste marche.
(() => {
  'use strict';
  const tous = (css, dans = document) => [...dans.querySelectorAll(css)];

  // Un clic sur EN ou FR mémorise le choix (localStorage, aucun cookie).
  for (const a of tous('.langues a')) a.addEventListener('click', () => { try { localStorage.setItem('mirador-langue', a.hreflang); } catch { /* stockage refusé */ } });
  for (const a of tous('.menu-tel a')) a.addEventListener('click', () => { a.closest('details').open = false; });

  // Copier : seulement les commandes, sans le « $ » ni ce qui s'affiche ensuite.
  if (navigator.clipboard) for (const b of tous('button.copier')) {
    b.hidden = false;
    const nom = b.textContent;
    b.addEventListener('click', async () => {
      const vue = tous('pre', b.parentElement).find(p => p.offsetParent);
      try { await navigator.clipboard.writeText(tous('.cmd kbd', vue).map(k => k.textContent).join('\n')); } catch { return; }
      b.textContent = b.dataset.copie;
      setTimeout(() => { b.textContent = nom; }, 1600);
    });
  }

  // Recherche : l'index (titres et textes) n'est lu qu'au premier clic dans le champ.
  const net = t => t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[’]/g, "'");
  for (const boite of tous('.recherche')) {
    const champ = boite.querySelector('input'), liste = boite.querySelector('.resultats');
    let index, choix = -1;
    boite.hidden = false;
    const lire = () => (index ||= fetch(boite.dataset.index).then(r => r.json()).then(l => l.map(([page, titre, lien, texte, poids]) => ({ page, titre, lien, texte, poids, t: net(titre), p: net(page), x: net(texte) }))).catch(() => { index = null; return []; }));
    const fermer = () => { liste.hidden = true; champ.setAttribute('aria-expanded', 'false'); champ.removeAttribute('aria-activedescendant'); choix = -1; };
    const viser = n => {
      const l = tous('a', liste);
      if (!l.length) return;
      choix = (n + l.length) % l.length;
      l.forEach((a, i) => a.setAttribute('aria-selected', i === choix));
      champ.setAttribute('aria-activedescendant', l[choix].id);
      l[choix].scrollIntoView({ block: 'nearest' });
    };
    const chercher = async () => {
      const mots = net(champ.value).split(/\s+/).filter(Boolean);
      if (!mots.length || mots.join('').length < 2) return fermer();
      const avant = champ.value, tout = await lire();
      if (champ.value !== avant) return;
      const trouves = [];
      for (const e of tout) {
        let n = 0;
        for (const m of mots) {
          const s = e.t.startsWith(m) ? 12 : e.t.includes(m) ? 8 : e.p.includes(m) ? 3 : e.x.includes(m) ? 1 : 0;
          if (!s) { n = 0; break; }
          n += s;
        }
        if (n) trouves.push([n * e.poids, e]);
      }
      trouves.sort((a, b) => b[0] - a[0]);
      liste.replaceChildren(...trouves.slice(0, 8).map(([, e], i) => {
        const a = document.createElement('a');
        a.href = boite.dataset.base + e.lien; a.id = liste.id + i;
        a.setAttribute('role', 'option'); a.tabIndex = -1;
        const b = document.createElement('strong'), s = document.createElement('span');
        b.textContent = e.titre; s.textContent = e.titre === e.page ? e.texte.slice(0, 90) : e.page;
        a.append(b, s);
        a.addEventListener('click', fermer);
        return a;
      }));
      if (!trouves.length) { const p = document.createElement('p'); p.textContent = boite.dataset.rien; liste.append(p); }
      liste.hidden = false; choix = -1; champ.setAttribute('aria-expanded', 'true');
    };
    champ.addEventListener('focus', lire);
    champ.addEventListener('input', chercher);
    champ.addEventListener('keydown', e => {
      if (e.key === 'ArrowDown') { e.preventDefault(); viser(choix + 1); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); viser(choix - 1); }
      else if (e.key === 'Enter') { const a = tous('a', liste)[Math.max(choix, 0)]; if (a && !liste.hidden) { e.preventDefault(); a.click(); } }
      else if (e.key === 'Escape') { if (!liste.hidden) { e.preventDefault(); fermer(); } }
    });
    boite.addEventListener('focusout', e => { if (!boite.contains(e.relatedTarget)) fermer(); });
    liste.addEventListener('mousedown', e => e.preventDefault());
  }
  // Ancien lien vers l'aide d'un seul tenant (aide.html#sondes) : aller au sujet.
  const ancien = location.hash.length > 1 && document.getElementById(decodeURIComponent(location.hash.slice(1)));
  const sujet = ancien && ancien.closest('.sujets li, .sujet');
  if (sujet) location.replace(sujet.querySelector('a').href.split('#')[0] + location.hash);
  // « / » met le curseur dans la recherche.
  addEventListener('keydown', e => {
    if (e.key !== '/' || e.ctrlKey || e.metaKey || e.altKey || /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)) return;
    const c = tous('.recherche input').filter(i => i.offsetParent).pop();
    if (c) { e.preventDefault(); c.focus(); }
  });
})();
