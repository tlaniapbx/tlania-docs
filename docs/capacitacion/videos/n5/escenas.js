// Live scenes of N5 · Reportes, monitoreo y fallas (21-centro-de-llamadas/10, 11, 12).
// Call Center screens are sidebar pages (no PBX iframe): every locator goes against h.page.
// Read-only: the lab already holds the day of calls the guide's screenshots come from (2026-12-17: agent 8001
// «Ventas turno mañana», queue 500, campaign «Atención a clientes», pause Comida). Each report is opened with that day
// in its filter (GET parameters, the same the report's own form posts), so a take after midnight shows the same data.
// On camera only filters change (Tipo: Entrante in Detalle de Llamadas) and the export menu is opened; nothing is
// downloaded, submitted or applied. The dialer, the agent session and the services are never touched: the stopped
// dialer is the guide figure. Selectors: tlania-docs/tools/manual-shots/specs-capacitacion/callcenter/cc-{rep,mon}-*.json.
// Login: TLANIA_PASS (and optional TLANIA_URL / TLANIA_USER) from the environment.
const fs = require('fs');
const path = require('path');
const e = require('../escenas-comun');
const { c, cierra } = e;

const SEMBRADO = path.join(__dirname, 'build', 'sembrado.json');
const DIA = '17+Dec+2026';
const ISO = '2026-12-17';
// The filter of each report, as its own form sends it (form#idformgrid action).
const Q = {
  reports_break: `txt_fecha_init=${DIA}&txt_fecha_end=${DIA}`,
  calls_detail: `date_start=${DIA}&date_end=${DIA}`,
  calls_per_agent: `date_start=${DIA}&date_end=${DIA}&number=&queue=&type=`,
  login_logout: `date_start=${DIA}&date_end=${DIA}&detailtype=D&queue=`,
  agent_journey: `date_start=${DIA}&date_end=${DIA}&agent=&holdincluded=no`,
  calls_per_hour: `tipo=E&estado=T&queue=&fecha_ini=${ISO}&fecha_fin=${ISO}`,
  graphic_calls: `tipo=E&estado=T&queue=&fecha_ini=${ISO}&fecha_fin=${ISO}`,
  hold_time: `date_start=${DIA}&date_end=${DIA}&call_type=incoming&call_state=any`,
  ingoings_calls_success: `txt_fecha_init=${DIA}&txt_fecha_end=${DIA}`,
  agent_break: `date_start=${DIA}&date_end=${DIA}&detailtype=D&holdincluded=no`,
  rep_agent_information: `date_start=${DIA}&date_end=${DIA}&queue=500&agent=8001`,
  rep_trunks_used_per_hour: `filter_value=&date_from=${ISO}&date_to=${ISO}`,
};
const url = (m) => c.BASE + '/index.php?menu=' + m + (Q[m] ? '&' + Q[m] : '');

const P = (h, sel, opt) => h.page.locator(sel, opt).filter({ visible: true }).first();
const T = (h, n) => P(h, `#idformgrid table.tlania-standard-table thead th:nth-child(${n})`);
const ULTIMA = '#idformgrid table.tlania-standard-table tbody tr:last-child';
const menu = (h, m) => h.page.locator(`nav.tl-nav a[href$="menu=${m}"]`).filter({ visible: true }).first();
const numero = (h, n, css) => h.page.evaluate(([n, css]) => document.querySelectorAll('.v-box b').forEach((b) => {
  if (b.textContent === String(n)) Object.assign(b.style, css); }), [n, css]);
const cajaDerecha = async (h, n, loc) => { await h.box(n, loc); await numero(h, n, { left: 'auto', right: '-2.3vw' }); };
// Number above the box: beside it, it would cover the field's label, which the subtitle names.
// Number left of the field's label (Fecha de inicio / Fecha de fin): above, it lands on Descargar; right, on the calendar.
const cajaIzquierda = async (h, n, loc) => { await h.box(n, loc); await numero(h, n, { left: '-10.5vw' }); };
const cajaArriba = async (h, n, loc) => { await h.box(n, loc); await numero(h, n, { left: '0', top: '-2.2vw' }); };
// Like c.navega, but waits for 'load' instead of 'networkidle': the Call Center pages keep polling (N3, takes 6-8).
const navega = async (h, id, action) => {
  await Promise.all([h.page.waitForNavigation({ waitUntil: 'domcontentloaded' }), action()]);
  await h.page.waitForLoadState('load').catch(() => {});
  await h.install();
  await h.page.evaluate((t) => window.vSub(t), h.seg[id].texto);
  await h.page.mouse.move(980, 140, { steps: 4 });   // parked on the title row: off the tables and charts
};
// The cursor goes to the sidebar entry; the page opens with the lab's day in its filter (never a click: that is today).
const abre = (h, id, m) => async () => {
  await h.clear();
  const l = menu(h, m);
  if (await l.count()) {   // hidden when its sidebar group is folded (u1 comes from Configuración)
    await l.evaluate((a) => a.scrollIntoView({ block: 'center', behavior: 'smooth' })).catch(() => {});
    await h.sleep(500);
    await h.moveTo(l);
    await h.sleep(400);
  }
  await navega(h, id, () => h.page.goto(url(m), { waitUntil: 'domcontentloaded' }));
  await cierra(h);
};
const baja = async (h, sel) => { await P(h, sel).evaluate((x) => x.scrollIntoView({ behavior: 'smooth', block: 'center' })); await h.sleep(900); };
const arriba = async (h) => { await h.page.evaluate(() => window.scrollTo({ top: 0, behavior: 'smooth' })); await h.sleep(700); };
const filtro = async (h) => { await h.click(P(h, '#neo-table-filter-button')); await h.sleep(700); await cierra(h); };

// ---- off-camera lab tasks (lab.js n5 estado|sembrar|limpiar-camara|limpiar, and preparar/limpiar of the take) ----
const abrir = (p, m) => p.goto(c.BASE + '/index.php?menu=' + m, { waitUntil: 'load' }).then(() => p.waitForTimeout(1500));
async function filas(p, m, sel) {
  await abrir(p, m);
  return p.locator(sel).evaluateAll((rs) => rs.map((r) => [...r.cells].map((td) => td.innerText.replace(/\s+/g, ' ').trim())
    .filter((t) => t && !/^\[?Editar\]?$|^❌$|^\[Modificar\]$/.test(t)).join(' ').replace(/\s*\[Editar\]|\s*❌|\s*\[Modificar\]/g, '')));
}
async function estado(p) {
  const agents = await filas(p, 'agents', 'tr:has(input[name=agent_number])');
  const cb = await filas(p, 'cb_extensions', 'tr:has(input[name=agent_number])');
  const cin = await filas(p, 'campaign_in&cbo_estado=all', 'tr:has(a[href*=edit_campaign])');
  const cout = await filas(p, 'campaign_out&cbo_estado=all', 'tr:has(a[href*=edit_campaign])');
  await abrir(p, 'callcenter_config');
  const marcador = await p.evaluate(() => ((document.body.innerText.match(/Estado actual:\s*([^\n\t]+)/) || [])[1] || '?').trim());
  return { agents, cb_extensions: cb, campaign_in: cin, campaign_out: cout, marcador: [marcador] };
}

const lab = {
  // What the lab had before N5 (n5/build/estado-antes.json and .err, 2026-12-17).
  fabrica: {
    agents: ['8001 Ventas turno mañana Desconectado'], cb_extensions: ['103 Ventas Desconectado'],
    campaign_in: ["Atención a clientes 2026-12-16 - 2027-03-15 08:00:00 - 19:00:00 500 35 N/A Activa [Datos CSV]"],
    campaign_out: ["Encuesta de satisfacción 2026-12-16 - 2027-01-31 00:00:00 - 23:59:59 2 (Por plan de marcado) 500 22 0 19 33 Inactiva [Cargar contactos] [Datos CSV]", "Cobranza diciembre 2026-12-17 - 2027-01-31 09:00:00 - 18:00:00 3 PJSIP/trunk2 501 0 0 0 17 Inactiva [Cargar contactos] [Datos CSV]"],
    marcador: ['En ejecución'],
  },
  estado,
  // Nothing to seed: the lab already has the guide's day of calls. Checks what the scenes need.
  async sembrar(p, f) {
    const s0 = await estado(p);
    if (s0.marcador[0] !== 'En ejecución') throw new Error('the dialer is not running: ' + s0.marcador[0]);
    await abrir(p, 'calls_per_agent&' + Q.calls_per_agent);
    const total = await p.locator(ULTIMA).first().innerText();
    if (!/Total/.test(total)) throw new Error('no calls on ' + ISO + ' in Llamadas por Agente: ' + total);
    const s = { creado: [] };
    fs.mkdirSync(path.dirname(f), { recursive: true });
    fs.writeFileSync(f, JSON.stringify(s, null, 1));
    return s;
  },
  async limpiarCamara(p) {
    const s = await estado(p);
    const dentro = [...s.agents, ...s.cb_extensions].filter((x) => !/Desconectado$/.test(x));
    console.error('n5 limpiar: nada que borrar (solo se leen reportes y se cambian filtros)'
      + (dentro.length ? `; AVISO: con sesión: ${dentro.join(', ')}` : '') + (s.marcador[0] !== 'En ejecución' ? `; AVISO: marcador ${s.marcador[0]}` : ''));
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
    await lab.sembrar(p, SEMBRADO);   // checks the dialer runs and the day has calls
    await p.goto(url('reports_break'), { waitUntil: 'load' });   // Call Center › Reportes unfolded
    await p.waitForTimeout(1200);
    await p.mouse.move(1180, 560);
  },
  async limpiar(h) {
    await lab.limpiar(h.page, SEMBRADO);
  },
  escenas: {
    // The menu.
    c1: (h) => [[0, () => h.clear()], [0.3, () => h.box(1, menu(h, 'reports_ingoing_call'))]],
    c2: (h) => [[0, () => h.clear()], [0.2, async () => { const l = menu(h, 'rep_agents_monitoring');
      await l.evaluate((a) => a.scrollIntoView({ block: 'center', behavior: 'smooth' })); await h.sleep(700); await h.box(1, l); }]],
    // Step 1: filter Detalle de Llamadas.
    d1: (h) => [[0, abre(h, 'd1', 'calls_detail')]],
    d2: (h) => [[0, () => h.clear()], [0.3, () => h.box(1, P(h, '#neo-table-filter-button'))], [1.2, () => filtro(h)]],
    d3: (h) => [[0, () => h.clear()], [0.3, () => cajaIzquierda(h, 2, P(h, '#neo-table-header-filterrow input[name=date_start] + input'))],
      [h.cue('d3', 'Fecha de fin'), () => cajaIzquierda(h, 2, P(h, '#neo-table-header-filterrow input[name=date_end] + input'))]],
    d4: (h) => [[0, () => h.clear()], [0.3, () => h.box(3, P(h, '#calltype'))],
      [h.cue('d4', 'Al cambiarlo'), async () => { const l = P(h, '#calltype'); await h.moveTo(l);
        await h.clear(); await navega(h, 'd4', () => l.selectOption('incoming')); await cierra(h); await h.sleep(500);
        await filtro(h); await h.box(3, P(h, '#calltype')); }]],
    d5: (h) => [[0, () => h.clear()], [0.3, () => h.box(4, P(h, '#neo-table-header-filterrow select[name=agent]'))]],
    d6: (h) => [[0, () => h.clear()], [0.3, () => h.box(5, P(h, '#neo-table-header-filterrow select[name=status]'))]],
    d7: (h) => [[0, () => h.clear()], [0.3, () => h.box(6, P(h, '.neo-table-filter-controls'))]],
    d8: (h) => [[0, () => h.clear()], [0.3, () => h.box(2, P(h, '#neo-table-header-filterrow input[name=filter]'))],
      [h.cue('d8', 'El encabezado'), async () => { await h.clear(); await h.box(6, P(h, '#idformgrid table.tlania-standard-table thead tr:first-child')); }]],
    // Step 2: the export menu (opened, nothing downloaded).
    e1: (h) => [[0, async () => { await h.clear(); await filtro(h); }], [0.9, () => h.box(1, P(h, '#export_button'))],
      [h.cue('e1', 'abre'), async () => { await h.click(P(h, '#export_button')); await h.sleep(500); await h.box(1, P(h, '#export_button')); }]],
    e2: (h) => [[0.2, () => cajaDerecha(h, 2, P(h, '#subMenuExport #CSV'))], [h.cue('e2', '3.'), () => cajaDerecha(h, 3, P(h, '#subMenuExport #Spread_Sheet'))],
      [h.cue('e2', '4.'), () => cajaDerecha(h, 4, P(h, '#subMenuExport #PDF'))]],
    e3: () => [],
    // Step 3 to 5: calls per agent, session time, pauses.
    f1: (h) => [[0, abre(h, 'f1', 'calls_per_agent')], [h.cue('f1', '1.'), () => h.box(1, T(h, 3))]],
    f2: (h) => [[0, () => h.clear()], [0.3, () => h.box(2, P(h, ULTIMA))], [h.cue('f2', '3.'), () => h.box(3, P(h, '#chart-container-inbound'))]],
    g1: (h) => [[0, abre(h, 'g1', 'login_logout')], [h.cue('g1', '1.'), async () => { await filtro(h); await cajaArriba(h, 1, P(h, '#idformgrid select[name=queue]')); }],
      [h.cue('g1', '2.'), () => cajaArriba(h, 2, P(h, '#idformgrid select[name=detailtype]'))]],
    g2: (h) => [[0, () => h.clear()], [0.3, () => cajaDerecha(h, 3, P(h, '#idformgrid input[name=filter], #idformgrid input[type=submit][value=Consultar]'))],
      [h.cue('g2', '4.'), async () => { await h.clear(); await baja(h, ULTIMA); await h.box(4, P(h, ULTIMA)); }]],
    h1: (h) => [[0, abre(h, 'h1', 'reports_break')], [h.cue('h1', '1.'), () => h.box(1, T(h, 5))], [h.cue('h1', '2.'), () => h.box(2, P(h, ULTIMA))]],
    // Step 6: one campaign live (the campaign is only shown in its list).
    i1: (h) => [[0, abre(h, 'i1', 'campaign_monitoring')], [h.cue('i1', '1.'), async () => { await h.sleep(800); await cajaDerecha(h, 1, P(h, '#campaignMonitoringApplication select')); }]],
    i2: (h) => [[0, () => h.clear()], [0.3, () => h.box(2, P(h, '#campaignMonitoringApplication .flex-container'))]],
    // Step 7: the agent's journey.
    j1: (h) => [[0, abre(h, 'j1', 'agent_journey')], [h.cue('j1', '1.'), async () => { await filtro(h); await cajaArriba(h, 1, P(h, '#neo-table-header-filterrow select[name=agent]')); }],
      [h.cue('j1', '2.'), () => cajaArriba(h, 2, P(h, '#neo-table-header-filterrow select[name=holdincluded]'))]],
    j2: (h) => [[0, async () => { await h.clear(); await filtro(h); }], [0.9, () => h.box(3, P(h, '#idformgrid table.tlania-standard-table thead'))]],
    // Steps 8 to 14, one screen each.
    k1: (h) => [[0, abre(h, 'k1', 'calls_per_hour')], [h.cue('k1', '1.'), () => h.box(1, T(h, 1))], [h.cue('k1', '2.'), () => h.box(2, T(h, 2))],
      [h.cue('k1', '3.'), () => h.box(3, T(h, 3))]],
    k2: (h) => [[0, abre(h, 'k2', 'graphic_calls')], [h.cue('k2', 'una barra'), async () => { await h.box(1, P(h, '#graphic-calls-chart')); await h.moveTo(menu(h, 'graphic_calls')); }]],   // cursor off the chart: no tooltip
    k3: (h) => [[0, abre(h, 'k3', 'hold_time')], [h.cue('k3', '1.'), () => h.box(1, T(h, 2))]],
    k4: (h) => [[0, () => h.clear()], [0.3, () => h.box(2, T(h, 9))], [h.cue('k4', '3.'), () => h.box(3, T(h, 10))]],
    k5: (h) => [[0, abre(h, 'k5', 'ingoings_calls_success')], [h.cue('k5', '1.'), () => h.box(1, T(h, 2))], [h.cue('k5', '2.'), () => h.box(2, T(h, 3))]],
    k6: (h) => [[0.3, () => h.box(3, T(h, 4))]],
    k7: (h) => [[0, abre(h, 'k7', 'agent_break')], [h.cue('k7', '1.'), () => h.box(1, T(h, 3))], [h.cue('k7', '2.'), () => h.box(2, T(h, 4))],
      [h.cue('k7', 'Hasta'), () => h.box(3, T(h, 6))]],
    k8: (h) => [[0, abre(h, 'k8', 'rep_agent_information')],   // scrolled up so «Llamadas entrantes» clears the 3-line subtitle
      [1.0, async () => { await h.page.evaluate(() => window.scrollBy({ top: 220, behavior: 'smooth' })); await h.sleep(700); }],
      [h.cue('k8', '1.'), () => h.box(1, P(h, '#idformgrid table.tlania-standard-table tbody tr', { hasText: 'DATOS DE CONEXIÓN' }))],
      [h.cue('k8', '2.'), () => h.box(2, P(h, '#idformgrid table.tlania-standard-table tbody tr', { hasText: 'Tiempo de conexión' }))],
      [h.cue('k8', '3.'), () => h.box(3, P(h, '#idformgrid table.tlania-standard-table tbody tr', { hasText: 'LLAMADAS ENTRANTES' }))]],
    k9: (h) => [[0, abre(h, 'k9', 'rep_trunks_used_per_hour')], [h.cue('k9', '1.'), () => h.box(1, T(h, 1))], [h.cue('k9', '2.'), () => h.box(2, T(h, 2))],
      [h.cue('k9', 'Contestadas'), () => h.box(3, T(h, 4))]],
    // Lesson 2: the live monitors (whatever the dialer has now; no number is quoted).
    n1: (h) => [[0, abre(h, 'n1', 'rep_agents_monitoring')], [h.cue('n1', '1.'), () => h.box(1, P(h, '#shiftFilterPanel'))]],
    n2: (h) => [[0, () => h.clear()], [0.3, () => h.box(2, P(h, 'td:has(> span#queue-500-member-agent-8001-statuslabel)'))]],
    n3: (h) => [[0, () => h.clear()], [0.3, () => cajaDerecha(h, 3, P(h, 'td:has(> span#queue-500-member-agent-8001-num_calls)'))]],
    n4: (h) => [[0, () => h.clear()], [0.3, () => h.box(4, P(h, "#idformgrid table.tlania-standard-table tr:has(td:has-text('TOTAL')) > td:first-child"))]],
    o1: (h) => [[0, abre(h, 'o1', 'rep_incoming_calls_monitoring')], [h.cue('o1', '1.'), () => h.box(1, P(h, 'td:has(> span#queue-500-onqueue)'))],
      [h.cue('o1', '2.'), () => h.box(2, P(h, 'td:has(> span#queue-500-abandoned)'))]],
    o2: (h) => [[0, () => h.clear()], [0.3, () => h.box(3, P(h, 'td:has(> span#queue-500-success)'))], [h.cue('o2', '4.'), () => h.box(4, P(h, 'td:has(> span#queue-500-total)'))]],
    p1: (h) => [[0, abre(h, 'p1', 'rep_incoming_campaigns_panel')], [h.cue('p1', '1.'), () => h.box(1, P(h, '#shiftFilterPanel'))],
      [h.cue('p1', '2.'), () => h.box(2, P(h, '#statsTable'))]],
    p2: (h) => [[0, () => h.clear()], [0.3, () => h.box(3, P(h, '#activeCallsContainer'))], [h.cue('p2', '4.'), () => h.box(4, P(h, '#agentsContainer'))]],
    p3: (h) => [[0, () => h.clear()], [0.3, () => h.box(2, P(h, '#statsTable'))]],
    p4: (h) => [[0, abre(h, 'p4', 'rep_outgoing_campaigns_panel')], [h.cue('p4', 'Llamadas activas'), () => h.box(3, P(h, '#outgoingActiveCallsContainer'))]],
    // Lesson 3: the dialer's state (shown; Detener is never pressed) and the monitor without an error.
    s3: (h) => [[0, abre(h, 's3', 'callcenter_config')], [h.cue('s3', 'Aquí'), async () => { await baja(h, 'input[name=dialer_action]');
      await h.box(1, h.page.locator('tr', { hasText: 'Estado actual' }).filter({ visible: true }).last()); }]],
    s4: (h) => [[0, () => h.clear()], [0.3, () => cajaDerecha(h, 1, P(h, 'input[name=dialer_action]'))]],
    u1: (h) => [[0, abre(h, 'u1', 'rep_agents_monitoring')], [h.cue('u1', 'Monitoreo de Agentes'), async () => { const l = P(h, '#idformgrid table.tlania-standard-table'); await l.waitFor({ timeout: 15000 }); await h.box(1, l); }]],
  },
};
