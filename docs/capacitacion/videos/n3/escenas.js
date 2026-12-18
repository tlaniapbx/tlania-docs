// Live scenes of N3 · Campañas entrantes y salientes (21-centro-de-llamadas/07, 08).
// Call Center screens are sidebar pages (no PBX iframe): every locator goes against h.page.
// The lab already holds the guide's examples (queue 500 reserved, «Atención a clientes», «Cobranza diciembre»,
// «Encuesta de satisfacción», URL «Ficha del cliente», three numbers in No Llamar): shown, never changed.
// On camera: the incoming campaign «Atención turno tarde», the test number 5550009004 in No Llamar (added and deleted
// on camera) and the outgoing campaign «Cobranza enero» (created Inactiva, January dates, two fictitious 555 numbers,
// NEVER activated: the scenes stop if it is not Inactiva before loading numbers). limpiar (also when a segment fails)
// deletes both campaigns and the test number. The queue reservation and the external URL are filled and cancelled:
// those screens cannot delete them. Clientes is only shown (contacts cannot be deleted).
// Selectors: tlania-docs/docs/capacitacion/img/callcenter/cc-{colas,clientes,in,url,dnc,out}-*.json.
// Login: TLANIA_PASS (and optional TLANIA_URL / TLANIA_USER) from the environment.
const fs = require('fs');
const path = require('path');
const e = require('../escenas-comun');
const { c, cierra } = e;

const CIN = 'Atención turno tarde';
const COUT = 'Cobranza enero';
const DNC = '5550009004';
const GUION_IN = 'Buenos días, gracias por llamar a Oficina Ejemplo. ¿En qué le puedo ayudar?';
const GUION_OUT = 'Buenos días, le llama Oficina Ejemplo.';
const URL_EJ = 'https://crm.ejemplo.mx/cliente?telefono={__PHONE__}&agente={__AGENT_NUMBER__}';
const CSV = path.join(__dirname, 'csv', 'cobranza-enero.csv');
// The guide's examples already in the lab: never deleted.
const INTOCABLES = ['Atención a clientes', 'Cobranza diciembre', 'Encuesta de satisfacción', '5550009001', '5550009002', '5550009003'];
const SEMBRADO = path.join(__dirname, 'build', 'sembrado.json');

const P = (h, sel, opt) => h.page.locator(sel, opt).filter({ visible: true }).first();
const menu = (h, m) => h.page.locator(`nav.tl-nav a[href$="menu=${m}"]`).filter({ visible: true }).first();
const fila = (h, t) => h.page.locator('tr', { has: h.page.locator('a', { hasText: new RegExp(`^\\s*${t}\\s*$`) }) }).filter({ visible: true }).last();
const filaTexto = (h, t) => h.page.locator('tr', { hasText: t }).filter({ visible: true }).last();
const numero = (h, n, css) => h.page.evaluate(([n, css]) => document.querySelectorAll('.v-box b').forEach((b) => {
  if (b.textContent === String(n)) Object.assign(b.style, css); }), [n, css]);
const cajaDerecha = async (h, n, loc) => { await h.box(n, loc); await numero(h, n, { left: 'auto', right: '-2.3vw' }); };
const cajaArriba = async (h, n, loc) => { await h.box(n, loc);
  await numero(h, n, { left: '-.2vw', top: 'auto', bottom: 'calc(100% + .25vw)', transform: 'none' }); };
// A click that loads another page keeps the video layer (subtitle, cursor); ~1 s settle so the subtitle is steady.
// Like c.navega, but waits for 'load' instead of 'networkidle': the Call Center pages keep polling, and networkidle
// added about 2 s of silence after each click (takes 6-8, 2026-12-17).
const navega = async (h, id, action) => {
  await Promise.all([h.page.waitForNavigation({ waitUntil: 'domcontentloaded' }), action()]);
  await h.page.waitForLoadState('load').catch(() => {});
  await h.install();
  await h.page.evaluate((t) => window.vSub(t), h.seg[id].texto);
  await h.page.mouse.move(720, 470, { steps: 4 });
};
const pulsa = (h, id, loc) => async () => { await h.clear(); await navega(h, id, () => h.click(loc())); await cierra(h); };
// A link wrapped on two lines ([Cargar contactos]): its centre falls between the lines, so click its first line.
const pulsaArriba = (h, id, loc) => async () => { await h.clear(); const r = await loc().boundingBox();
  await h.page.mouse.move(r.x + r.width / 2, r.y + 8, { steps: 24 }); await h.sleep(200);
  await navega(h, id, () => h.page.mouse.click(r.x + r.width / 2, r.y + 8)); await cierra(h); };
const pulsaAceptando = (h, id, loc) => async () => { h.page.once('dialog', (d) => d.accept().catch(() => {})); await pulsa(h, id, loc)(); };
// Opens a sidebar group, boxes its child entry and loads it on the cue.
const grupoYhijo = (h, id, grupo, hijo, frase) => [[0, () => h.clear()],
  [0.3, async () => { if (!(await menu(h, hijo).count())) { await h.click(menu(h, grupo)); await h.sleep(700); } }],
  [1.4, () => h.box(1, menu(h, hijo))],
  [h.cue(id, frase), pulsa(h, id, () => menu(h, hijo))]];
// Click late in the segment, so the frame shows the boxed button with its subtitle before the page changes.
const tarde = (h, id) => h.seg[id].dur * 0.85;   // after the contact-sheet frame (80 %), early enough that the page load does not leave a 4 s silence
const eligeNativo = async (h, loc, label) => { await h.moveTo(loc); await loc.selectOption({ label }); await h.sleep(300); };
const centra = async (h, loc) => { await loc.evaluate((el) => el.scrollIntoView({ behavior: 'smooth', block: 'center', inline: 'center' })); await h.sleep(900); };
// The script editor is an iframe in design mode.
const rte = (h) => h.page.frameLocator('#rte_script').locator('body');
const escribeGuion = async (h, texto) => { await h.click(rte(h)); await h.page.keyboard.type(texto, { delay: 35 }); };
// jQuery UI datepicker: open it with its calendar button (k = 0 start, 1 end), go `meses` ahead, click the day.
const dia = (h, d) => h.page.locator('#ui-datepicker-div td[data-handler=selectDay]:not(.ui-datepicker-other-month) a').filter({ hasText: new RegExp(`^${d}$`) }).first();
const fecha = async (h, k, meses, d) => {
  await h.click(h.page.locator('img.ui-datepicker-trigger').nth(k)); await h.sleep(300);
  for (let i = 0; i < meses; i++) { await h.click(P(h, '#ui-datepicker-div .ui-datepicker-next')); await h.sleep(300); }
  await h.click(d === 'hoy' ? P(h, '#ui-datepicker-div td.ui-datepicker-today a') : dia(h, d)); await h.sleep(300);
};
const hora = async (h, cual, hh) => { await eligeNativo(h, P(h, `#hora_${cual}_HH`), hh); await eligeNativo(h, P(h, `#hora_${cual}_MM`), '00'); };
const formulario = async (h) => { await h.click(P(h, "select[name='formulario[]'] option", { hasText: 'Encuesta de ventas' })); await h.sleep(300);
  await h.click(P(h, '[name=agregar_formulario]')); await h.sleep(400); };

// ---- off-camera lab tasks (lab.js n3 estado|sembrar|limpiar-camara|limpiar, and preparar/limpiar of the take) ----
const abrir = (p, m) => p.goto(c.BASE + '/index.php?menu=' + m, { waitUntil: 'networkidle' });
const celdas = (p, f) => p.locator(f).evaluateAll((rs) => rs.map((r) => [...r.cells].map((td) => td.innerText.replace(/\s+/g, ' ').trim())));
async function estado(p) {
  await abrir(p, 'queues&cbo_estado=all');
  const colas = (await celdas(p, 'tr:has(a[href*=edit_queue])')).map((t) => `${t[1]}: ${t[2]}`);
  await abrir(p, 'campaign_in&cbo_estado=all');
  const cin = (await celdas(p, 'tr:has(a[href*=edit_campaign])')).map((t) => `${t[1]}: ${t[7]}`);
  await abrir(p, 'campaign_out&cbo_estado=all');
  const cout = (await celdas(p, 'tr:has(a[href*=edit_campaign])')).map((t) => `${t[1]}: ${t[11]} (${t[7]}/${t[8]}/${t[9]})`);
  await abrir(p, 'external_url');
  const urls = (await celdas(p, 'tr:has(a[href*=edit_url])')).map((t) => `${t[3]}: ${t[0]}`);
  await abrir(p, 'dont_call_list');
  const dnc = (await celdas(p, 'tr:has(input[name="id[]"])')).map((t) => `${t[1]}: ${t[3]}`);
  return { cc_colas: colas, campaign_in: cin, campaign_out: cout, external_url: urls, dont_call_list: dnc };
}
async function confirmaYenvia(p, boton) {
  p.once('dialog', (d) => d.accept().catch(() => {}));   // «¿Está seguro…?»
  await Promise.all([p.waitForNavigation({ waitUntil: 'networkidle' }).catch(() => {}), p.click(boton)]);
}
async function borrarCampana(p, m, nombre) {
  if (INTOCABLES.includes(nombre)) throw new Error(`campaign ${nombre} belongs to the lab and is never deleted`);
  let n = 0;
  for (;;) {
    await abrir(p, m + '&cbo_estado=all');
    const f = p.locator('tr:has(a[href*=edit_campaign])').filter({ has: p.locator('a', { hasText: new RegExp(`^\\s*${nombre}\\s*$`) }) });
    if (!(await f.count())) return n;
    if (++n > 3) throw new Error(`could not delete ${m} ${nombre}`);
    await f.first().locator('input[name=id_campaign]').check();
    if ((await f.first().innerText()).includes('Activa') && !(await f.first().innerText()).includes('Inactiva')) {   // the outgoing screen deletes only inactive ones
      await p.selectOption('#status_campaing_sel', 'deactivate');
      await Promise.all([p.waitForNavigation({ waitUntil: 'networkidle' }).catch(() => {}), p.click('[name=change_status]')]);
      continue;
    }
    await confirmaYenvia(p, '[name=delete]');
  }
}
async function borrarDNC(p, num) {
  if (INTOCABLES.includes(num)) throw new Error(`number ${num} belongs to the lab and is never deleted`);
  await abrir(p, 'dont_call_list');
  const f = p.locator('tr:has(input[name="id[]"])', { hasText: num });
  if (!(await f.count())) return false;
  await f.first().locator('input[name="id[]"]').check();
  await confirmaYenvia(p, '[name=remove]');
  await abrir(p, 'dont_call_list');
  if (await p.locator('tr:has(input[name="id[]"])', { hasText: num }).count()) throw new Error('could not delete DNC ' + num);
  return true;
}
const opciones = async (p, m, sel) => { await abrir(p, m); return p.locator(sel + ' option').allInnerTexts(); };

const lab = {
  // What the lab had before N3 (n3/build/estado-antes.json, 2026-12-17): the guide's examples.
  fabrica: { cc_colas: ['500 Ventas: Activa'], campaign_in: ['Atención a clientes: Activa'],
    campaign_out: ['Encuesta de satisfacción: Inactiva (22/0/19)', 'Cobranza diciembre: Inactiva (0/0/0)'],
    external_url: ['Ficha del cliente: Sí'], dont_call_list: ['5550009001: Activo', '5550009002: Activo', '5550009003: Activo'] },
  estado,
  // Nothing to seed: the lab already has the examples. Checks what the scenes need.
  async sembrar(p, f) {
    const q = await opciones(p, 'queues&action=new_queue', '#select_queue');
    if (!q.some((x) => x.includes('501'))) throw new Error('queue 501 is not offered to reserve: ' + q.join(', '));
    const qi = await opciones(p, 'campaign_in&action=new_campaign', '#queue');
    if (!qi.some((x) => x.includes('500'))) throw new Error('queue 500 is not offered to incoming campaigns: ' + qi.join(', '));
    const fo = await p.locator("select[name='formulario[]'] option").allInnerTexts();
    if (!fo.includes('Encuesta de ventas')) throw new Error('form Encuesta de ventas is not active');
    const qo = await opciones(p, 'campaign_out&action=new_campaign', '#queue');
    if (!qo.some((x) => x.includes('501'))) throw new Error('queue 501 is not offered to outgoing campaigns');
    const tr = await p.locator('#trunk option').allInnerTexts();
    if (!tr.includes('PJSIP/trunk2')) throw new Error('trunk PJSIP/trunk2 missing: ' + tr.join(', '));
    const d = (await estado(p)).dont_call_list;
    if (!d.some((x) => x.startsWith('5550009001'))) throw new Error('5550009001 is not in No Llamar: p2 would not show a pending gap');
    if (!fs.existsSync(CSV)) throw new Error('missing ' + CSV);
    const s = { creado: [] };
    fs.mkdirSync(path.dirname(f), { recursive: true });
    fs.writeFileSync(f, JSON.stringify(s, null, 1));
    return s;
  },
  async limpiarCamara(p) {
    const a = await borrarCampana(p, 'campaign_in', CIN);
    const b = await borrarCampana(p, 'campaign_out', COUT);
    const d = await borrarDNC(p, DNC);
    console.error(`n3 limpiar: campaña entrante «${CIN}» ${a ? 'borrada' : 'no estaba'}; saliente «${COUT}» ${b ? 'borrada' : 'no estaba'}; ` +
      `No Llamar ${DNC} ${d ? 'borrado' : 'no estaba'}`);
  },
  async limpiar(p, f) {
    await lab.limpiarCamara(p);
    if (fs.existsSync(f)) fs.unlinkSync(f);
  },
};

module.exports = {
  creados: [['campaign_in', CIN], ['campaign_out', COUT], ['dont_call_list', DNC]],
  lab,
  async preparar(h) {
    const p = h.page;
    await p.addInitScript(c.MASK_IPS);
    await p.addInitScript(e.BLUR);
    await p.waitForLoadState('networkidle').catch(() => {});
    await c.entrar(p);
    if (await p.locator('#input_user').count()) await c.entrar(p);
    await lab.limpiarCamara(p);   // leftovers of a failed take
    await lab.sembrar(p, SEMBRADO);
    await abrir(p, 'break_administrator');   // Call Center open, Llamadas Entrantes folded
    await p.mouse.move(1180, 560);
  },
  async limpiar(h) { await lab.limpiar(h.page, SEMBRADO); },
  escenas: {
    // Lesson 07, step 1: reserve the queue (filled and cancelled).
    c1: (h) => grupoYhijo(h, 'c1', 'ingoing_calls', 'queues', 'Colas'),
    c2: (h) => [[0.3, () => h.box(1, P(h, "button:has-text('Seleccionar una cola')"))],
      [h.cue('c2', '2 y 3'), () => cajaArriba(h, 2, P(h, '#status_queue_sel'))], [h.cue('c2', '2 y 3') + 0.6, () => cajaArriba(h, 3, P(h, '[name=change_status]'))]],
    c4: (h) => [[0, () => h.clear()], [0.3, () => h.box(4, filaTexto(h, '500 Ventas').locator('input[name=id]'))],
      [h.cue('c4', 'Estado'), () => h.box(5, filaTexto(h, '500 Ventas').locator('td:nth-child(3)'))],
      [h.cue('c4', 'Editar'), () => cajaDerecha(h, 6, filaTexto(h, '500 Ventas').locator("a[href*='edit_queue']"))]],
    d1: (h) => [[0, () => h.clear()], [0.2, () => h.box(1, P(h, "button:has-text('Seleccionar una cola')"))],
      [h.cue('d1', 'Seleccionar') + 0.6, pulsa(h, 'd1', () => P(h, "button:has-text('Seleccionar una cola')"))]],
    d2: (h) => [[0.2, () => cajaDerecha(h, 1, P(h, '#select_queue'))], [h.cue('d2', 'aquí'), () => h.moveTo(P(h, '#select_queue'))]],
    d3: (h) => [[0.2, () => h.box(2, P(h, '#rte_script'))], [0.6, () => escribeGuion(h, GUION_IN)]],
    d4: (h) => [[0, () => h.clear()], [0.2, () => h.box(2, P(h, '#toolbar2_rte_script'))],
      [h.cue('d4', 'Enlace'), () => h.moveTo(P(h, '#toolbar2_rte_script img[title="Insertar enlace"]'))],
      [h.cue('d4', 'tabla'), () => h.moveTo(P(h, '#toolbar2_rte_script img[title="Insertar tabla"]'))]],
    d6: (h) => [[0, () => h.clear()], [0.2, () => cajaDerecha(h, 3, P(h, '[name=save]'))], [h.cue('d6', 'Cancelar'), () => h.box(4, P(h, '[name=cancel]'))]],
    d7: (h) => [[0, () => h.clear()], [0.2, () => h.box(4, P(h, '[name=cancel]'))],
      [h.cue('d7', 'pulsamos Cancelar') + 0.6, pulsa(h, 'd7', () => P(h, '[name=cancel]'))]],
    // Step 2: customers (shown only).
    e1: (h) => [[0, () => h.clear()], ...e.paginaLateral(h, 'e1', '', 'client', 'abra')],
    e3: (h) => [[0.3, () => h.box(4, P(h, `td:text-is('"Teléfono","Cédula/RFC","Nombre","Apellido"')`))]],
    e4: (h) => [[0, () => h.clear()], [0.2, () => cajaDerecha(h, 2, P(h, 'input[name=fileCRM]'))],
      [h.cue('e4', 'Subir'), () => h.box(3, P(h, '[name=cargar_datos]'))], [h.cue('e4', 'Descargar'), () => cajaDerecha(h, 5, P(h, "a[href*='csvdownload']"))]],
    // Step 3: the incoming campaign.
    f1: (h) => [[0, () => h.clear()], ...e.paginaLateral(h, 'f1', '', 'campaign_in', 'abra')],
    f2: (h) => [[0.3, () => h.box(1, P(h, "button:has-text('Crear nueva campaña')"))],
      [h.cue('f2', '2 y 3'), async () => { await cajaArriba(h, 2, P(h, '#status_campaing_sel')); await cajaArriba(h, 3, P(h, '[name=change_status]')); }],
      [h.cue('f2', 'Eliminar'), () => cajaArriba(h, 4, P(h, '[name=delete]'))]],
    f3: (h) => [[0, () => h.clear()], [0.3, () => h.box(5, fila(h, 'Atención a clientes').locator('input[name=id_campaign]'))],
      [h.cue('f3', 'Pulse'), () => cajaDerecha(h, 6, fila(h, 'Atención a clientes').locator('a[href*=edit_campaign]'))]],
    g1: (h) => [[0, () => h.clear()], [0.2, () => h.box(1, P(h, "button:has-text('Crear nueva campaña')"))],
      [h.cue('g1', 'Crear') + 0.6, pulsa(h, 'g1', () => P(h, "button:has-text('Crear nueva campaña')"))]],
    g2: (h) => [[0.2, () => cajaDerecha(h, 1, P(h, '#nombre'))], [0.5, () => h.type(P(h, '#nombre'), CIN)]],
    g3: (h) => [[0.2, () => cajaArriba(h, 2, h.page.locator('td:has(> input[data-tlania-date])').nth(0))], [0.6, () => fecha(h, 0, 0, 'hoy')],
      [h.cue('g3', 'Fin') + 0.3, async () => { await cajaArriba(h, 3, h.page.locator('td:has(> input[data-tlania-date])').nth(1)); await fecha(h, 1, 1, 29); }]],
    g5: (h) => [[0, () => h.clear()], [0.2, () => cajaArriba(h, 4, P(h, 'td:has(> #hora_ini_HH)'))], [0.5, () => hora(h, 'ini', '14')],
      [h.cue('g5', '5. Hora'), async () => { await h.box(5, P(h, 'td:has(> #hora_fin_HH)')); await hora(h, 'fin', '20'); }]],
    g6: (h) => [[0, () => h.clear()], [0.05, () => centra(h, P(h, "select[name='formularios_elegidos[]']"))], [1.0, () => cajaArriba(h, 6, P(h, "select[name='formulario[]']"))], [h.cue('g6', 'marque'), () => formulario(h)],
      [h.cue('g6', '7.'), () => h.box(7, P(h, '[name=agregar_formulario]'))], [h.cue('g6', '8.'), () => cajaDerecha(h, 8, P(h, "select[name='formularios_elegidos[]']"))]],
    g8: (h) => [[0, () => h.clear()], [0.2, () => cajaDerecha(h, 9, P(h, '#external_url'))]],
    g9: (h) => [[0, () => h.clear()], [0.1, () => centra(h, P(h, '#queue'))], [1.1, () => cajaDerecha(h, 10, P(h, '#queue'))]],
    g10: (h) => [[0, () => h.clear()], [0.1, () => centra(h, P(h, '#rte_script'))], [1.1, () => h.box(11, P(h, '#rte_script'))], [1.5, () => escribeGuion(h, GUION_IN)]],
    g12: (h) => [[0, () => h.clear()], [0.1, () => centra(h, P(h, '[name=save]'))], [1.1, () => h.box(12, P(h, '[name=save]'))],
      [h.cue('g12', '13.'), () => cajaDerecha(h, 13, P(h, '[name=cancel]'))],
      [h.cue('g12', 'Pulse Guardar') + 0.3, async () => { await h.clear(); await h.box(12, P(h, '[name=save]')); await h.sleep(200); await pulsa(h, 'g12', () => P(h, '[name=save]'))(); }]],
    h1: (h) => [[0.3, () => h.box(1, fila(h, CIN))]],
    h2: (h) => [[0, () => h.clear()], ...e.paginaLateral(h, 'h2', '', 'queues', 'Colas'),
      [h.cue('h2', 'con el estado') + 0.4, () => h.box(1, filaTexto(h, '500 Ventas').locator('td:nth-child(3)'))],
      [h.cue('h2', 'Para recibir'), () => h.box(2, menu(h, 'agent_console'))]],
    // Lesson 08, step 1: external URL (filled and cancelled).
    j1: (h) => [[0, () => h.clear()], [0.3, async () => { await h.click(menu(h, 'outgoing_calls')); await h.sleep(700); }],
      [1.4, () => h.box(1, menu(h, 'external_url'))], [h.cue('j1', 'Abra') + 2.2, pulsa(h, 'j1', () => menu(h, 'external_url'))]],
    j3: (h) => [[0.3, () => h.box(1, P(h, "button:has-text('Nueva URL')"))],
      [h.cue('j3', 'Plantilla'), () => h.box(2, P(h, 'td', { hasText: 'crm.ejemplo.mx' }))],
      [h.cue('j3', 'Editar'), () => cajaDerecha(h, 3, P(h, "a[href*='edit_url']"))]],
    k1: (h) => [[0, () => h.clear()], [0.2, () => h.box(1, P(h, "button:has-text('Nueva URL')"))],
      [h.cue('k1', 'Nueva') + 0.6, pulsa(h, 'k1', () => P(h, "button:has-text('Nueva URL')"))]],
    k2: (h) => [[0.2, () => h.box(1, P(h, '#urltemplate'))], [0.5, async () => { await h.click(P(h, '#urltemplate')); await P(h, '#urltemplate').pressSequentially(URL_EJ, { delay: 30 }); }]],
    k4: (h) => [[0.2, () => h.box(2, P(h, '#description'))], [0.5, () => h.type(P(h, '#description'), 'Ficha del cliente')]],
    k5: (h) => [[0.2, () => cajaDerecha(h, 3, P(h, '#opentype'))], [h.cue('k5', 'marco') , () => eligeNativo(h, P(h, '#opentype'), 'Marco incrustado')]],
    k7: (h) => [[0, () => h.clear()], [0.2, () => h.box(4, P(h, '[name=save]'))], [h.cue('k7', 'Cancelar'), () => cajaDerecha(h, 5, P(h, '[name=cancel]'))],
      [h.cue('k7', 'Cancelar') + 1.2, pulsa(h, 'k7', () => P(h, '[name=cancel]'))]],
    // Step 2: No Llamar (the test number is added and deleted on camera).
    l1: (h) => [[0, () => h.clear()], ...e.paginaLateral(h, 'l1', '', 'dont_call_list', 'Lista de No Llamar')],
    l2: (h) => [[0.3, () => h.box(1, menu(h, 'dont_call_list'))]],
    l3: (h) => [[0, () => h.clear()], [0.2, () => h.box(1, P(h, "button:has-text('Agregar')"))],
      [h.cue('l3', 'Agregar') + 0.4, pulsa(h, 'l3', () => P(h, "button:has-text('Agregar')"))]],
    l4: (h) => [[0.2, () => h.box(1, P(h, 'label[for=new_accion1]'))],
      [h.cue('l4', '2. Agregar'), async () => { await cajaDerecha(h, 2, P(h, 'label[for=new_accion2]')); await h.click(P(h, 'label[for=new_accion2]')); }]],
    l5: (h) => [[0, () => h.clear()], [0.2, () => h.box(3, P(h, '[name=txt_new_number]'))], [0.5, () => h.type(P(h, '[name=txt_new_number]'), DNC)]],
    l6: (h) => [[0, () => h.clear()], [0.2, () => h.box(4, P(h, '[name=apply_changes]'))],
      [tarde(h, 'l6'), pulsa(h, 'l6', () => P(h, '[name=apply_changes]'))]],
    l7: (h) => [[0.2, () => h.box(1, P(h, '#message_error'))], [h.cue('l7', 'Pulse Cancelar'), () => cajaDerecha(h, 2, P(h, '[name=cancel]'))],
      [tarde(h, 'l7'), pulsa(h, 'l7', () => P(h, '[name=cancel]'))]],
    l8: (h) => [[0.3, () => h.box(3, filaTexto(h, DNC))], [h.cue('l8', '1. Agregar'), () => h.box(1, P(h, "button:has-text('Agregar')"))],
      [h.cue('l8', '2. Eliminar'), () => cajaDerecha(h, 2, P(h, '[name=remove]'))]],
    l9: (h) => [[0, () => h.clear()], [0.2, async () => { await h.box(3, filaTexto(h, DNC)); await h.click(filaTexto(h, DNC).locator('input[name="id[]"]')); }],
      [h.cue('l9', 'pulse Eliminar'), () => cajaDerecha(h, 2, P(h, '[name=remove]'))],
      [tarde(h, 'l9'), pulsaAceptando(h, 'l9', () => P(h, '[name=remove]'))]],
    l10: (h) => [[0.3, () => h.box(1, P(h, 'table:has(input[name="id[]"])'))]],
    // Step 3: the outgoing campaign (created Inactiva, never activated).
    m1: (h) => [[0, () => h.clear()], ...e.paginaLateral(h, 'm1', '', 'campaign_out', 'Abra')],
    m2: (h) => [[0, () => h.clear()], [0.2, () => h.box(1, P(h, "button:has-text('Crear nueva campaña')"))],
      [h.cue('m2', 'Crear') + 0.6, pulsa(h, 'm2', () => P(h, "button:has-text('Crear nueva campaña')"))]],
    m3: (h) => [[0.2, () => cajaDerecha(h, 1, P(h, '#nombre'))], [0.5, () => h.type(P(h, '#nombre'), COUT)]],
    m4: (h) => [[0, () => h.clear()], [0.4, async () => { await fecha(h, 0, 1, 4); await fecha(h, 1, 1, 29); }]],
    m5: (h) => [[0, () => h.clear()], [0.4, () => hora(h, 'ini', '09')],
      [1.6, () => hora(h, 'fin', '18')]],
    m6: (h) => [[0.2, () => cajaDerecha(h, 2, P(h, "select[name='formularios_elegidos[]']"))], [0.6, () => formulario(h)]],
    m7: (h) => [[0, () => h.clear()], [0.1, () => centra(h, P(h, '#trunk'))], [1.1, () => cajaDerecha(h, 3, P(h, '#trunk'))],
      [h.cue('m7', 'por ejemplo'), () => eligeNativo(h, P(h, '#trunk'), 'PJSIP/trunk2')]],
    m8: (h) => [[0, () => h.clear()], [0.2, () => cajaArriba(h, 4, P(h, '#max_canales'))], [h.cue('m8', 'Contexto'), () => h.moveTo(P(h, '#context'))]],
    m9: (h) => [[0, () => h.clear()], [0.1, () => centra(h, P(h, '#queue'))], [1.1, () => cajaDerecha(h, 5, P(h, '#queue'))]],
    m10: (h) => [[0, () => h.clear()], [0.2, () => cajaDerecha(h, 6, P(h, '#reintentos'))], [0.5, () => h.type(P(h, '#reintentos'), '3')]],
    m11: (h) => [[0, () => h.clear()], [0.1, () => centra(h, P(h, '#rte_script'))], [1.1, () => h.box(7, P(h, '#rte_script'))], [1.4, () => escribeGuion(h, GUION_OUT)]],
    m12: (h) => [[0, () => h.clear()], [0.1, () => centra(h, P(h, '[name=save]'))], [1.0, () => h.box(8, P(h, '[name=save]'))],
      [tarde(h, 'm12'), pulsa(h, 'm12', () => P(h, '[name=save]'))]],
    m13: (h) => [[0.2, async () => { const t = await fila(h, COUT).innerText();
      if (!/Inactiva/.test(t)) throw new Error('the new outgoing campaign is not Inactiva: stop before loading numbers');
      const l = fila(h, COUT).locator('td:nth-child(12)'); await centra(h, l); await h.box(1, l); }]],
    // Step 4: load the two fictitious 555 numbers (the campaign stays Inactiva).
    n1: (h) => [[0, () => h.clear()], [0.2, async () => { const l = fila(h, COUT).locator('a[href*=load_contacts]'); await centra(h, l); await cajaDerecha(h, 1, l); }],
      [tarde(h, 'n1'), pulsaArriba(h, 'n1', () => fila(h, COUT).locator('a[href*=load_contacts]'))]],
    n2: (h) => [[0.2, () => h.box(1, P(h, 'select[name=encoding]'))]],
    n3: (h) => [[0, () => h.clear()], [0.2, () => h.box(2, P(h, 'input[name=phonefile]'))],
      [0.8, async () => { await h.moveTo(P(h, 'input[name=phonefile]')); await P(h, 'input[name=phonefile]').setInputFiles(CSV); }]],
    n5: (h) => [[0, () => h.clear()], [0.2, () => h.box(3, P(h, '[name=save]'))], [1.0, pulsa(h, 'n5', () => P(h, '[name=save]'))]],
    // Step 5: the list (nothing is activated).
    o1: (h) => [[0, async () => { await h.clear(); await h.page.locator('form.tlania-standard-formgrid').evaluate((f) => f.scrollTo({ left: 0, behavior: 'smooth' })).catch(() => {}); }],
      [0.4, () => h.box(1, P(h, "button:has-text('Crear nueva campaña')"))],
      [h.cue('o1', '2 y 3'), async () => { await cajaArriba(h, 2, P(h, '#status_campaing_sel')); await cajaArriba(h, 3, P(h, '[name=change_status]')); }]],
    o2: (h) => [[0, () => h.clear()], [0.3, () => cajaArriba(h, 4, P(h, '[name=purge_pending]'))]],
    o3: (h) => [[0, () => h.clear()], [0.3, () => cajaArriba(h, 5, P(h, '[name=delete]'))]],
    o4: (h) => [[0, () => h.clear()], [0.2, async () => { const l = fila(h, COUT).locator('a[href*=load_contacts]'); await centra(h, l); await cajaDerecha(h, 6, l); }],
      [h.cue('o4', 'Datos CSV'), async () => { await h.clear(); await cajaDerecha(h, 6, fila(h, COUT).locator('td:nth-child(13)')); }]],
    p1: (h) => [[0, async () => { await h.clear(); await h.page.locator('form.tlania-standard-formgrid').evaluate((f) => f.scrollTo({ left: 0, behavior: 'smooth' })).catch(() => {}); await h.sleep(800); }],
      [0.9, () => cajaArriba(h, 1, fila(h, COUT).locator('td:nth-child(6)'))], [h.cue('p1', 'su cola'), () => cajaArriba(h, 2, fila(h, COUT).locator('td:nth-child(7)'))],
      [h.cue('p1', 'el número'), () => cajaArriba(h, 3, fila(h, COUT).locator('td:nth-child(8)'))]],
    p2: (h) => [[0, () => h.clear()], [0.3, () => cajaArriba(h, 1, fila(h, COUT).locator('td:nth-child(9)'))],
      [h.cue('p2', 'Total'), () => cajaArriba(h, 2, fila(h, COUT).locator('td:nth-child(8)'))]],
    p3: (h) => [[0, () => h.clear()], [0.3, async () => { const l = fila(h, COUT).locator('td:nth-child(12)'); await centra(h, l); await h.box(1, l); }]],
  },
};
