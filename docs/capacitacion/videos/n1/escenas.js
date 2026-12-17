// Live scenes of N1 · Qué es el Call Center y cómo se prepara (21-centro-de-llamadas/00, 01, 02).
// Call Center screens are sidebar pages (no PBX iframe): every locator goes against h.page.
// On camera: «Tiempo máximo de inactividad del agente» is set to 30 and the ECCP user crm-ventas is created.
// limpiar (also when a segment fails) deletes crm-ventas and puts back the inactivity value read before the take
// (build/sembrado.json). agentconsole is never touched. No PBX change, so nothing is applied.
// Selectors: tlania-docs/tools/manual-shots/specs-capacitacion/callcenter/cc-{01-menu,config-*,eccp-*}.json.
// Login: TLANIA_PASS (and optional TLANIA_URL / TLANIA_USER) from the environment.
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const e = require('../escenas-comun');
const { c, cierra } = e;

const ECCP_USER = 'crm-ventas';
const ECCP_PASS = 'Lab-' + crypto.randomBytes(6).toString('hex');   // throwaway, per run, typed masked, never stored
const CAMARA = '30';                                                  // value typed on camera
const FABRICA = '15';                                                 // factory value (guide: «Por omisión, 15»)
const INACT = 'input[name=dialer_timeout_inactivity]';
const CONEXION = 'table:has(input[name=asterisk_asthost]):not(:has(input[name=dialer_timeout_inactivity]))';
const ESTADO = 'table:has(input[name=dialer_action]):not(:has(input[name=dialer_timeout_inactivity]))';
const SEMBRADO = path.join(__dirname, 'build', 'sembrado.json');

const P = (h, sel, opt) => h.page.locator(sel, opt).filter({ visible: true }).first();
const menu = (h, m) => h.page.locator(`nav.tl-nav a[href$="menu=${m}"]`).filter({ visible: true }).first();
const exacto = (n) => new RegExp('(^|\\s)' + n.replace(/[-.]/g, '\\$&') + '(\\s|$)');
const filaUsuario = (p, n) => p.locator('tr', { has: p.locator('a[href*=edit_user]') }).filter({ hasText: exacto(n) });
// Box n with its number on the right: on a button right after another one, the left number hides the
// first button's label («Guard 5 Cancelar», take 2). Inline style, so record.js's per-frame «lr» toggle keeps it.
const cajaDerecha = async (h, n, loc) => { await h.box(n, loc);
  await h.page.evaluate((n) => document.querySelectorAll('.v-box b').forEach((b) => {
    if (b.textContent === String(n)) { b.style.left = 'auto'; b.style.right = '-2.3vw'; } }), n); };

// ---- off-camera lab tasks (lab.js n1 estado|sembrar|limpiar-camara|limpiar, and preparar/limpiar of the take) ----
const abrir = (p, m) => p.goto(c.BASE + '/index.php?menu=' + m, { waitUntil: 'networkidle' });
async function inactividad(p) { await abrir(p, 'callcenter_config'); return p.locator(INACT).inputValue(); }
async function fijarInactividad(p, v) {
  if ((await inactividad(p)) === String(v)) return;
  await p.fill(INACT, String(v));
  await Promise.all([p.waitForNavigation({ waitUntil: 'networkidle' }).catch(() => {}), p.click('input[name=save]')]);
  if ((await inactividad(p)) !== String(v)) throw new Error('inactivity not restored to ' + v);
}
async function usuarios(p) {
  await abrir(p, 'eccp_users');
  return (await p.locator('tr', { has: p.locator('a[href*=edit_user]') }).allInnerTexts()).map((t) => t.replace('[Modificar]', '').trim());
}
async function borrarUsuario(p, n) {
  if (n === 'agentconsole') throw new Error('agentconsole is never deleted');
  await abrir(p, 'eccp_users');
  const fila = filaUsuario(p, n);
  if (!(await fila.count())) return false;
  await fila.first().locator('input[name=id]').check();
  p.once('dialog', (d) => d.accept().catch(() => {}));   // «¿Está seguro de que desea eliminar este usuario?»
  await Promise.all([p.waitForNavigation({ waitUntil: 'networkidle' }).catch(() => {}), p.click('[name=delete]')]);
  if ((await usuarios(p)).includes(n)) throw new Error('could not delete ECCP user ' + n);
  return true;
}
const leer = (f) => (fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : null);

const lab = {
  fabrica: { callcenter_config: ['Tiempo máximo de inactividad del agente: ' + FABRICA], eccp_users: ['agentconsole'] },
  async estado(p) {
    return { callcenter_config: ['Tiempo máximo de inactividad del agente: ' + await inactividad(p)], eccp_users: await usuarios(p) };
  },
  // Writes down the inactivity value before the take. A value equal to the camera one without a record means a
  // failed take left it changed: stop instead of recording 30 as the value to restore.
  async sembrar(p, f) {
    let s = leer(f);
    if (!s) {
      const v = await inactividad(p);
      if (v === CAMARA) throw new Error(`inactivity is already ${CAMARA} and there is no record of the previous value: restore it by hand`);
      s = { inactividad: v };
      fs.mkdirSync(path.dirname(f), { recursive: true });
      fs.writeFileSync(f, JSON.stringify(s, null, 1));
    }
    return s;
  },
  async limpiarCamara(p, f) {
    const borrado = await borrarUsuario(p, ECCP_USER);
    const s = leer(f);
    const v = s ? s.inactividad : ((await inactividad(p)) === CAMARA ? FABRICA : null);
    if (v !== null) await fijarInactividad(p, v);
    console.error(`n1 limpiar: ${ECCP_USER} ${borrado ? 'borrado' : 'no estaba'}; inactividad ${v === null ? 'sin cambio' : '-> ' + v}`);
  },
  async limpiar(p, f) {
    await lab.limpiarCamara(p, f);
    if (fs.existsSync(f)) fs.unlinkSync(f);
  },
};

module.exports = {
  creados: [['eccp_users', ECCP_USER]],
  lab,
  async preparar(h) {
    const p = h.page;
    await p.addInitScript(c.MASK_IPS);
    await p.addInitScript(e.BLUR);
    await e.ocultarCampos(h, 'input[name=asterisk_asthost], input[type=password]');
    await p.waitForLoadState('networkidle').catch(() => {});
    await c.entrar(p);
    if (await p.locator('#input_user').count()) await c.entrar(p);
    await lab.sembrar(p, SEMBRADO);
    await lab.limpiarCamara(p, SEMBRADO);   // leftovers of a failed take
    await abrir(p, 'callcenter_config');
    await p.mouse.move(1180, 360);   // blank area right of the fields, not on one
  },
  async limpiar(h) { await lab.limpiar(h.page, SEMBRADO); },
  escenas: {
    // Lesson 00: the menu (the Configuración page stays behind).
    c1: (h) => [[0.3, () => h.box(1, menu(h, 'call_center'))]],
    c2: (h) => [[0, () => h.clear()], [0.3, () => h.box(1, menu(h, 'agent_console'))]],
    c3: (h) => [[0.3, () => h.box(2, menu(h, 'outgoing_calls'))], [h.cue('c3', 'Llamadas Entrantes'), () => h.box(3, menu(h, 'ingoing_calls'))]],
    c4: (h) => [[0.3, () => h.box(4, menu(h, 'agentoptions'))], [h.cue('c4', 'Pausas'), () => h.box(5, menu(h, 'break_administrator'))]],
    c5: (h) => [[0.3, () => h.box(6, menu(h, 'forms'))], [h.cue('c5', 'Reportes'), () => h.box(7, menu(h, 'reports_ingoing_call'))]],
    c6: (h) => [[0.3, () => h.box(8, menu(h, 'callcenter_config'))]],
    // Lesson 01: configuration.
    e1: (h) => [[0, () => h.clear()], ...e.paginaLateral(h, 'e1', 'Configuración', 'callcenter_config', 'Configuración.')],
    e2: (h) => [[0.2, () => h.box(1, P(h, INACT))], [h.cue('e2', 'escriba'), () => h.type(P(h, INACT), CAMARA)]],
    e3: (h) => [[0.2, () => h.box(2, P(h, 'input[name=save]'))],
      [h.cue('e3', 'Guardar'), async () => { await h.clear(); await c.navega(h, 'e3', () => h.click(P(h, 'input[name=save]'))); await cierra(h); }],
      [h.cue('e3', 'valor nuevo'), () => h.box(1, P(h, INACT))]],
    e4: (h) => [[0.2, () => h.box(1, P(h, INACT))]],
    f1: (h) => [[0, () => h.clear()], ...e.paginaLateral(h, 'f1', 'Configuración', 'callcenter_config', 'Configuración.')],
    f2: (h) => [[0.2, () => h.box(1, P(h, INACT))]],
    f3: (h) => [[0, () => h.clear()], [0.2, () => h.box(1, P(h, ESTADO))]],
    // Lesson 02: ECCP users.
    i1: (h) => [[0, () => h.clear()], [0.3, async () => { await h.click(menu(h, 'agentoptions')); await h.sleep(700); }],
      [1.4, () => h.box(1, menu(h, 'eccp_users'))],
      [h.cue('i1', 'Usuarios ECCP'), async () => { await h.clear(); await c.navega(h, 'i1', () => h.click(menu(h, 'eccp_users'))); await cierra(h); }]],
    i2: (h) => [[0.3, () => h.box(1, filaUsuario(h.page, 'agentconsole').first())]],
    j1: (h) => [[0, () => h.clear()], [0.2, () => h.box(1, P(h, 'a[href*=new_user]'))],
      [h.cue('j1', 'Nuevo') + 0.6, async () => { await h.clear(); await c.navega(h, 'j1', () => h.click(P(h, 'a[href*=new_user]'))); await cierra(h); }]],
    j2: (h) => [[0.2, () => h.box(1, P(h, 'input[name=username]'))], [0.8, () => h.type(P(h, 'input[name=username]'), ECCP_USER)]],
    j3: (h) => [[0.2, () => h.box(2, P(h, 'input[name=password1]'))], [0.8, () => h.type(P(h, 'input[name=password1]'), ECCP_PASS)],
      [h.cue('j3', 'otra vez'), () => h.box(3, P(h, 'input[name=password2]'))], [h.cue('j3', 'otra vez') + 0.4, () => h.type(P(h, 'input[name=password2]'), ECCP_PASS)]],
    j4: (h) => [[0, () => h.clear()], [0.2, () => h.box(4, P(h, 'input[name=submit_save]'))], [h.cue('j4', 'Cancelar regresa'), () => cajaDerecha(h, 5, P(h, 'input[name=cancel]'))]],
    j5: (h) => [[0, () => h.clear()], [0.2, () => h.box(1, P(h, 'input[name=submit_save]'))],
      [h.cue('j5', 'Guardar') + 0.6, async () => { await h.clear(); await c.navega(h, 'j5', () => h.click(P(h, 'input[name=submit_save]'))); await cierra(h); }]],
    j6: (h) => [[0.3, () => h.box(1, filaUsuario(h.page, ECCP_USER).first())]],
    j7: (h) => [[0, () => h.clear()], [h.cue('j7', 'Modificar'), () => h.box(1, filaUsuario(h.page, ECCP_USER).first().locator('a[href*=edit_user]'))]],
    j8: (h) => [[0, () => h.clear()], [0.3, () => h.box(1, filaUsuario(h.page, ECCP_USER).first().locator('input[name=id]'))],
      [h.cue('j8', 'Eliminar'), () => cajaDerecha(h, 2, P(h, '[name=delete]'))]],
  },
};
