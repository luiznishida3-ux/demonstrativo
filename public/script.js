const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const limita = (v, a, b) => Math.min(b, Math.max(a, v));
const calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* Entradas e contagem da nota */
function conta(el) {
  const fim = +el.dataset.conta, t0 = performance.now();
  const passo = t => {
    const p = Math.min((t - t0) / 1600, 1);
    el.textContent = (fim * (1 - (1 - p) ** 4)).toFixed(1).replace('.', ',');
    if (p < 1) requestAnimationFrame(passo);
  };
  requestAnimationFrame(passo);
}
const entrada = new IntersectionObserver(es => es.forEach(({ isIntersecting, target }) => {
  if (!isIntersecting) return;
  entrada.unobserve(target);
  target.classList.add('visto');
  if (!calmo) target.querySelectorAll('[data-conta]').forEach(conta);
}), { rootMargin: '0px 0px -10% 0px' });
$$('.sobe').forEach(el => entrada.observe(el));

if (!calmo) {
  const passagem = $('.passagem'), abertura = $('.abertura'), placa = $('.placa'), letras = $('.letras');
  const itens = $$('.item').map(el => ({ el, z: +el.dataset.z, depois: +el.dataset.depois || 0 }));
  const fundo = -Math.min(...itens.map(i => i.z));
  const prismas = $$('.prisma');
  let antes = 0, cam = 0, mx = 0, my = 0, rx = 0, ry = 0, rodando = false;

  // Some ao passar pela câmera e surge aos poucos no fundo
  const visivel = d => limita((d + 1500) / 700, 0, 1) * limita((620 - d) / 260, 0, 1);

  function quadro(agora) {
    // Inércia por tempo, igual em telas de 60 ou 120 Hz e em aparelhos lentos
    const dt = Math.min(agora - antes, 100), k = 1 - Math.exp(-dt / 110);
    antes = agora;
    const r = passagem.getBoundingClientRect();
    const p = limita(-r.top / (r.height - innerHeight), 0, 1);
    // 0,92: a sala de atendimento fica parada um instante antes de a seção acabar
    const alvo = fundo * Math.min(p / .92, 1);
    cam += (alvo - cam) * k; rx += (my - rx) * k; ry += (mx - ry) * k;
    const parou = Math.abs(alvo - cam) < .5 && Math.abs(mx - ry) < .02 && Math.abs(my - rx) < .02;
    if (parou) { cam = alvo; rx = my; ry = mx; }

    if (r.bottom > 0) {
      for (const { el, z, depois } of itens) {
        // No celular a fachada espera o texto de abertura sair
        const d = z + cam, o = visivel(d) * (depois && innerWidth < 900 ? limita((cam - depois) / 160, 0, 1) : 1);
        el.style.setProperty('--prof', d.toFixed(1) + 'px');
        el.style.opacity = o; el.style.visibility = o ? 'visible' : 'hidden';
        el.classList.toggle('perto', cam > 60 && d > -620 && d < 1);
      }
      const o = limita((640 - cam) / 240, 0, 1);
      placa.style.setProperty('--prof', cam.toFixed(1) + 'px');
      placa.style.opacity = o; placa.style.visibility = o ? 'visible' : 'hidden';
      letras.style.setProperty('--ry', (-20 + ry * 16 + cam * .07).toFixed(2) + 'deg');
      letras.style.setProperty('--rx', (6 - rx * 10).toFixed(2) + 'deg');
      const a = limita(1 - cam / 260, 0, 1);
      abertura.style.setProperty('--ab', a);
      abertura.style.setProperty('--aby', (-cam * .12).toFixed(1) + 'px');
      abertura.style.visibility = a ? 'visible' : 'hidden';
    }
    const caixas = prismas.map(e => e.getBoundingClientRect());
    caixas.forEach((c, i) => {
      if (c.bottom < -200 || c.top > innerHeight + 200) return;
      prismas[i].style.setProperty('--g', limita((c.top + c.height / 2) / innerHeight * 1.5 - .85, 0, 1).toFixed(3));
    });
    rodando = !parou;
    if (rodando) requestAnimationFrame(quadro);
  }
  const pede = () => { if (!rodando) { rodando = true; antes = performance.now() - 16; requestAnimationFrame(quadro); } };
  addEventListener('scroll', pede, { passive: true });
  addEventListener('resize', pede);
  if (matchMedia('(hover: hover)').matches) {
    $('.palco').addEventListener('pointermove', e => { mx = e.clientX / innerWidth * 2 - 1; my = e.clientY / innerHeight * 2 - 1; pede(); });
    $$('.retrato').forEach(el => {
      el.addEventListener('pointermove', e => {
        const b = el.getBoundingClientRect();
        el.style.setProperty('--ty', ((e.clientX - b.left) / b.width - .5) * 14 + 'deg');
        el.style.setProperty('--tx', (.5 - (e.clientY - b.top) / b.height) * 10 + 'deg');
      });
      el.addEventListener('pointerleave', () => { el.style.removeProperty('--tx'); el.style.removeProperty('--ty'); });
    });
  }
  pede();
}
