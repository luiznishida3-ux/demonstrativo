async (page) => {
  const L = ["her.clinicconcept/reel/Deh7_EJgZzM", "her.clinicconcept/reel/DeP6ElvksoU", "her.clinicconcept/reel/DeNEeLppfgj", "her.clinicconcept/reel/Dd4uEELgNuH", "her.clinicconcept/reel/Ddm1CJnJZ3B", "her.clinicconcept/reel/DdJoJLouP8E", "her.clinicconcept/reel/DdJnvm6uT0F", "her.clinicconcept/reel/DdJnl1tu7CJ", "her.clinicconcept/reel/DcwvZiQPQ-5", "her.clinicconcept/reel/DcUmVYfpuMR"];
  const out = [];
  for (const g of L) {
    const o = { g };
    try {
      await page.goto('https://www.instagram.com/' + g + '/', { timeout: 40000 }); await page.waitForTimeout(3000);
      const x = page.getByRole('button', { name: /Fechar|Close/ }).first(); if (await x.count()) await x.click({ timeout: 1500 }).catch(() => {});
      const imgs = {};
      const grab = async () => { for (const i of await page.evaluate(() => [...document.querySelectorAll('main img')].filter(i => i.naturalWidth >= 400 && !i.closest('a[href*="/p/"],a[href*="/reel/"]')).map(i => ({ s: i.currentSrc || i.src, w: i.naturalWidth, h: i.naturalHeight, alt: i.alt })))) imgs[i.s.split('?')[0]] = i; };
      await grab();
      for (let k = 0; k < 14; k++) { const n = page.locator('main').getByRole('button', { name: /Avançar|Next/ }).first(); if (!await n.count() || !await n.isVisible().catch(() => false)) break; await n.click({ timeout: 1500 }).catch(() => {}); await page.waitForTimeout(600); await grab(); }
      Object.assign(o, await page.evaluate(() => ({ time: document.querySelector('time')?.dateTime, main: document.querySelector('main')?.innerText.slice(0, 3000), poster: document.querySelector('video')?.poster, og: document.querySelector('meta[property="og:image"]')?.content })));
      o.imgs = Object.values(imgs);
    } catch (e) { o.err = String(e).slice(0, 150); }
    out.push(o);
  }
  await page.evaluate(d => { window.__d = d; }, out);
  return out.map(o => [o.g, o.time, o.imgs?.length, !!o.poster, !!o.og, o.err || ''].join(' ')).join(' ; ');
}
