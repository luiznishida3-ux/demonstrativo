// Número com DDI e DDD, só dígitos (ex.: 55 + 19 + número). Vazio, o WhatsApp abre com a mensagem e pede o contato.
const WHATSAPP = '';
const MENSAGEM = 'Olá! Conheci a Her Clinic Concept pelo site e gostaria de agendar um horário.';

const $$ = s => [...document.querySelectorAll(s)];
const calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;
const limita = (v, a, b) => Math.min(b, Math.max(a, v));

$$('[data-whatsapp]').forEach(a => {
  a.href = `https://wa.me/${WHATSAPP}?text=${encodeURIComponent(MENSAGEM)}`;
  a.target = '_blank';
  a.rel = 'noopener';
});

/* ---------- Entradas e contagem ---------- */
function conta(el) {
  const fim = +el.dataset.conta, inicio = performance.now();
  // Reserva a largura final para o layout não pular durante a contagem
  el.style.minWidth = el.offsetWidth + 'px';
  const passo = agora => {
    const p = Math.min((agora - inicio) / 1600, 1);
    el.textContent = Math.round(fim * (1 - (1 - p) ** 4));
    if (p < 1) requestAnimationFrame(passo);
  };
  requestAnimationFrame(passo);
}

const entrada = new IntersectionObserver(itens => itens.forEach(({ isIntersecting, target }) => {
  if (!isIntersecting) return;
  entrada.unobserve(target);
  target.classList.add('visto');
  if (!calmo) target.querySelectorAll('[data-conta]').forEach(conta);
}), { rootMargin: '0px 0px -12% 0px' });
$$('.sobe').forEach(el => entrada.observe(el));

// O texto da cena some antes de subir para a parte clara do vídeo
const cenas = $$('.cena');
const ativa = new IntersectionObserver(itens => itens.forEach(({ isIntersecting, target }) =>
  target.parentElement.classList.toggle('ativa', isIntersecting)), { rootMargin: innerWidth < 900 ? '-38% 0px -8% 0px' : '-6% 0px -6% 0px' });
cenas.forEach(c => ativa.observe(c.querySelector('.texto')));

/* ---------- Vídeo guiado pela rolagem ---------- */
const TOTAL = 77;
const canvas = document.getElementById('filme'), ctx = canvas.getContext('2d');
const quadros = Array(TOTAL);
const alvos = cenas.map(c => +c.dataset.frame);
let atual = alvos[0], desenhado = -1, rodando = false;

function carrega(i) {
  return new Promise(ok => {
    if (quadros[i]) return ok();
    const img = quadros[i] = new Image();
    img.onload = () => { pede(); ok(); };
    img.onerror = ok;
    img.src = `assets/frames/${String(i).padStart(3, '0')}.webp`;
  });
}
const pronto = i => quadros[i]?.complete && quadros[i].naturalWidth;

// Primeiro as telas principais, depois de 8 em 8, 4 em 4... para rolar bem já no começo
async function carregaTudo() {
  await Promise.all(alvos.map(carrega));
  if (calmo || navigator.connection?.saveData) return;
  for (const salto of [8, 4, 2, 1]) {
    const lote = [];
    for (let i = 0; i < TOTAL; i += salto) lote.push(carrega(i));
    await Promise.all(lote);
  }
}

function alvoAgora() {
  const meio = innerHeight / 2;
  // Distância de cada cena até o ponto em que ela está "em cartaz"
  const pos = cenas.map(c => {
    const r = c.querySelector('.texto').getBoundingClientRect();
    return r.top + r.height / 2 - (innerWidth < 900 ? innerHeight * .75 : meio);
  });
  let i = pos.findLastIndex(p => p <= 0);
  if (i < 0) return alvos[0];
  if (i === pos.length - 1) return alvos[i];
  const p = -pos[i] / (pos[i + 1] - pos[i]);
  if (calmo) return alvos[p < .5 ? i : i + 1];
  return alvos[i] + (alvos[i + 1] - alvos[i]) * p * p * (3 - 2 * p);
}

function desenha(i) {
  // Usa o quadro carregado mais próximo
  for (let d = 0; d < TOTAL; d++) {
    const j = pronto(i - d) ? i - d : pronto(i + d) ? i + d : -1;
    if (j < 0) continue;
    if (j !== desenhado) ctx.drawImage(quadros[desenhado = j], 0, 0, canvas.width, canvas.height);
    return;
  }
}

/* ---------- Parallax ---------- */
const fotos = calmo ? [] : $$('.foto');
function parallax() {
  const medidas = fotos.map(f => f.getBoundingClientRect());
  medidas.forEach((r, i) => {
    if (r.bottom < 0 || r.top > innerHeight) return;
    const p = limita((r.top + r.height / 2) / innerHeight, 0, 1);
    fotos[i].style.setProperty('--desloca', `${(-12 * p).toFixed(2)}%`);
  });
}

function quadro() {
  const alvo = alvoAgora();
  atual += (alvo - atual) * (calmo ? 1 : .16);
  if (Math.abs(alvo - atual) < .1) atual = alvo;
  desenha(Math.round(atual));
  parallax();
  rodando = atual !== alvo;
  if (rodando) requestAnimationFrame(quadro);
}
function pede() {
  if (rodando) return;
  rodando = true;
  requestAnimationFrame(quadro);
}
addEventListener('scroll', pede, { passive: true });
addEventListener('resize', pede);
pede();
carregaTudo();
