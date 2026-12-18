// Live scenes of N4 · La consola del agente (21-centro-de-llamadas/09).
// Call Center screens are sidebar pages (no PBX iframe): every locator goes against h.page.
// The lab already holds the guide's examples (agent 8001 «Ventas turno mañana», callback 103 «Ventas», pause Comida,
// queue 500, campaign «Atención a clientes»): shown, never changed.
// On camera only the login form is filled (agent 8001, extension 103, a masked password) and the callback form is
// shown; Ingresar is NEVER pressed: a login makes the central call extension 103, and the lab has no phone on it.
// The in-session screens (idle, pause, call, transfer, schedule) and the queue's dynamic member are the guide figures.
// Nothing is created, so limpiar only checks that 8001 and 103 stay «Desconectado».
// Selectors: tlania-docs/tools/manual-shots/specs-capacitacion/callcenter/cc-cons-*.json.
// Login: TLANIA_PASS (and optional TLANIA_URL / TLANIA_USER) from the environment.
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const e = require('../escenas-comun');
const { c, cierra } = e;

const PW = String(1000 + crypto.randomInt(8999));   // never the agent's: a per-run throwaway, typed masked, never submitted
const SEMBRADO = path.join(__dirname, 'build', 'sembrado.json');

const P = (h, sel, opt) => h.page.locator(sel, opt).filter({ visible: true }).first();
const menu = (h, m) => h.page.locator(`nav.tl-nav a[href$="menu=${m}"]`).filter({ visible: true }).first();
const numero = (h, n, css) => h.page.evaluate(([n, css]) => document.querySelectorAll('.v-box b').forEach((b) => {
  if (b.textContent === String(n)) Object.assign(b.style, css); }), [n, css]);
const cajaDerecha = async (h, n, loc) => { await h.box(n, loc); await numero(h, n, { left: 'auto', right: '-2.3vw' }); };
// Like c.navega, but waits for 'load' instead of 'networkidle': the Call Center pages keep polling (N3, takes 6-8).
const navega = async (h, id, action) => {
  await Promise.all([h.page.waitForNavigation({ waitUntil: 'domcontentloaded' }), action()]);
  await h.page.waitForLoadState('load').catch(() => {});
  await h.install();
  await h.page.evaluate((t) => window.vSub(t), h.seg[id].texto);
  await h.page.mouse.move(720, 470, { steps: 4 });
};
const pulsa = (h, id, loc) => async () => { await h.clear(); await navega(h, id, () => h.click(loc())); await cierra(h); };
const eligeNativo = async (h, loc, label) => { await h.moveTo(loc); await loc.selectOption({ label }); await h.sleep(300); };


// Opens the console from the sidebar (Call Center is unfolded by preparar).
const lateral = (h, id, m, frase) => [[0, () => h.clear()], [0.3, () => h.box(1, menu(h, m))],
  [h.cue(id, frase), pulsa(h, id, () => menu(h, m))]];
// The login form ends under a three-line subtitle: give the page room below and scroll it up on camera.
const subeFormulario = async (h) => { await h.page.evaluate(() => { document.querySelector('#neo-contentbox').style.marginBottom = '320px';
  window.scrollTo({ top: 200, behavior: 'smooth' }); }); await h.sleep(900); };
const tecleaOculto = async (h, sel) => { const l = P(h, sel); await h.click(l); await l.pressSequentially(PW, { delay: 140 }); };

// ---- off-camera lab tasks (lab.js n4 estado|sembrar|limpiar-camara|limpiar, and preparar/limpiar of the take) ----
const abrir = (p, m) => p.goto(c.BASE + '/index.php?menu=' + m, { waitUntil: 'load' }).then(() => p.waitForTimeout(1200));
async function filas(p, m, sel) {
  await abrir(p, m);
  return p.locator(sel).evaluateAll((rs) => rs.map((r) => [...r.cells].map((td) => td.innerText.replace(/\s+/g, ' ').trim())
    .filter((t) => t && !/^\[?Editar\]?$|^❌$|^\[Modificar\]$/.test(t)).join(' ').replace(/\s*\[Editar\]|\s*❌|\s*\[Modificar\]/g, '')));
}
async function estado(p) {
  return { agents: await filas(p, 'agents', 'tr:has(input[name=agent_number])'),
    cb_extensions: await filas(p, 'cb_extensions', 'tr:has(input[name=agent_number])'),
    eccp_users: await filas(p, 'eccp_users', 'tr:has(a)').then((r) => r.filter((x) => x && !/^NOMBRE/.test(x))) };
}

const lab = {
  // What the lab had before N4 (n4/build/estado-antes.json, 2026-12-17).
  fabrica: { agents: ['8001 Ventas turno mañana Desconectado'], cb_extensions: ['103 Ventas Desconectado'], eccp_users: ['agentconsole'] },
  estado,
  // Nothing to seed: the lab already has the examples. Checks what the scenes need and that nobody is logged in.
  async sembrar(p, f) {
    const s0 = await estado(p);
    if (!s0.agents.includes('8001 Ventas turno mañana Desconectado')) throw new Error('agent 8001 is missing or logged in: ' + s0.agents.join(', '));
    if (!s0.cb_extensions.includes('103 Ventas Desconectado')) throw new Error('callback 103 is missing or logged in: ' + s0.cb_extensions.join(', '));
    await abrir(p, 'agent_console');
    const ag = await p.locator('#input_agent_user option').allInnerTexts();
    if (!ag.some((x) => x.includes('Agent/8001'))) throw new Error('Agent/8001 not offered in the console: ' + ag.join(', '));
    const s = { creado: [] };
    fs.mkdirSync(path.dirname(f), { recursive: true });
    fs.writeFileSync(f, JSON.stringify(s, null, 1));
    return s;
  },
  async limpiarCamara(p) {
    const s = await estado(p);
    const dentro = [...s.agents, ...s.cb_extensions].filter((x) => !/Desconectado$/.test(x));
    console.error('n4 limpiar: nada que borrar (la consola no se envía en cámara)' + (dentro.length ? `; AVISO: con sesión: ${dentro.join(', ')}` : ''));
  },
  async limpiar(p, f) {
    await lab.limpiarCamara(p);
    if (fs.existsSync(f)) fs.unlinkSync(f);
  },
};

module.exports = {
  creados: [],
  lab,
  async preparar(h) {
    const p = h.page;
    await p.addInitScript(c.MASK_IPS);
    await p.addInitScript(e.BLUR);
    await e.ocultarCampos(h, 'input[type=password],input[name=asterisk_asthost]');   // the dialer page shows the Asterisk host
    await p.waitForLoadState('load').catch(() => {});
    await c.entrar(p);
    if (await p.locator('#input_user').count()) await c.entrar(p);
    await lab.sembrar(p, SEMBRADO);   // checks 8001 and 103 are logged out
    await abrir(p, 'break_administrator');   // Call Center unfolded
    await p.mouse.move(1180, 560);
  },
  async limpiar(h) {
    await h.page.goto(c.BASE + '/index.php?menu=break_administrator', { waitUntil: 'load' }).catch(() => {});   // leave the unsent form
    await lab.limpiar(h.page, SEMBRADO);
  },
  escenas: {
    // Step 1: the login form (filled, never sent).
    c1: (h) => lateral(h, 'c1', 'agent_console', 'Consola'),
    c2: (h) => [[0, () => h.clear()], [0.3, () => cajaDerecha(h, 1, P(h, '#input_agent_user'))],
      [h.cue('c2', 'por ejemplo'), () => eligeNativo(h, P(h, '#input_agent_user'), 'Agent/8001 - Ventas turno mañana')]],
    c3: (h) => [[0, () => h.clear()], [0.3, () => cajaDerecha(h, 2, P(h, '#input_extension'))],
      [h.cue('c3', 'por ejemplo'), () => eligeNativo(h, P(h, '#input_extension'), 'PJSIP/103')]],
    c4: (h) => [[0, () => h.clear()], [0.3, () => cajaDerecha(h, 3, P(h, '#input_agent_password'))], [0.7, () => tecleaOculto(h, '#input_agent_password')]],
    c5: (h) => [[0, () => h.clear()], [0.3, () => cajaDerecha(h, 4, P(h, '#input_callback'))]],
    c6: (h) => [[0, () => h.clear()], [0.1, () => subeFormulario(h)], [1.1, () => cajaDerecha(h, 5, P(h, '#submit_agent_login'))]],
    c7: (h) => [[0, () => h.clear()], [0.3, () => h.moveTo(P(h, '#input_agent_password'))],
      [h.cue('c7', 'Aquí'), async () => { await cajaDerecha(h, 5, P(h, '#submit_agent_login')); }]],
    // Step 5: the dialer's Detener/Iniciar (shown, never pressed), then the callback form (shown, never sent).
    h4: (h) => [[0, () => h.clear()], [0.1, async () => { await navega(h, 'h4', () => h.page.goto(c.BASE + '/index.php?menu=callcenter_config')); await cierra(h); }],
      [1.3, () => h.box(1, menu(h, 'callcenter_config'))], [h.cue('h4', 'pulse Detener'), async () => { await h.clear(); await cajaDerecha(h, 1, P(h, 'input[name=dialer_action]')); }]],
    h5: (h) => [[0, () => h.clear()], [0.1, async () => { await navega(h, 'h5', () => h.click(menu(h, 'agent_console'))); await cierra(h); }],
      [h.cue('h5', '1.'), () => cajaDerecha(h, 1, P(h, '#input_callback'))],
      [h.cue('h5', 'Márquela'), async () => { await h.click(P(h, '#input_callback')); await h.sleep(600); await h.clear(); await cajaDerecha(h, 1, P(h, '#input_callback')); }]],
    h6: (h) => [[0, () => h.clear()], [0.3, () => cajaDerecha(h, 2, P(h, '#input_extension_callback'))],
      [h.cue('h6', 'por ejemplo'), async () => { const l = P(h, '#input_extension_callback'); await h.moveTo(l); await l.selectOption({ index: 0 }); await h.sleep(300); }],
      [h.cue('h6', '3.'), async () => { await cajaDerecha(h, 3, P(h, '#input_password_callback')); await tecleaOculto(h, '#input_password_callback'); }]],
    h7: (h) => [[0, () => h.clear()], [0.3, () => cajaDerecha(h, 4, P(h, '#submit_agent_login'))]],
    h8: (h) => [[0, () => h.clear()], [0.3, () => cajaDerecha(h, 2, P(h, '#input_extension_callback'))]],
  },
};
