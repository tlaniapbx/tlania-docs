// Live scenes of N2 · Agentes, pausas y formularios (21-centro-de-llamadas/03, 04, 05, 06).
// Call Center screens are sidebar pages (no PBX iframe): every locator goes against h.page.
// The lab already holds the guide's examples (agent 8001, callback 103, pause Comida, form «Encuesta de ventas"):
// they are shown and never changed. On camera: agent 8002, callback 104 and the form «Encuesta turno tarde» are
// created; limpiar (also when a segment fails) deletes them. The pause «Capacitación» is filled and cancelled: the
// screen cannot delete pauses. No PBX change, so nothing is applied.
// Selectors: tlania-docs/tools/manual-shots/specs-capacitacion/callcenter/cc-{agentes,cb,pausas,form}-*.json.
// Login: TLANIA_PASS (and optional TLANIA_URL / TLANIA_USER) from the environment.
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const e = require('../escenas-comun');
const { c, cierra } = e;

const AGENTE = '8002';
const AGENTE_NOMBRE = 'Ventas turno tarde';
const CB = '104';
const CB_NOMBRE = 'Soporte';
const FORM = 'Encuesta turno tarde';
const FORM_DESC = 'Preguntas para las llamadas de la tarde';
const PAUSA = 'Capacitación';   // filled and cancelled, never saved
const PW = String(100000 + crypto.randomInt(899999));   // throwaway, per run, digits only, typed masked, never stored
// The guide's examples already in the lab: never deleted.
const INTOCABLES = { agents: ['8001'], cb_extensions: ['103'], form: ['Encuesta de ventas'] };
const SEMBRADO = path.join(__dirname, 'build', 'sembrado.json');

const P = (h, sel, opt) => h.page.locator(sel, opt).filter({ visible: true }).first();
const menu = (h, m) => h.page.locator(`nav.tl-nav a[href$="menu=${m}"]`).filter({ visible: true }).first();
const filaNum = (h, n) => h.page.locator(`tr:has(input[name=agent_number][value="${n}"])`).first();
const filaTexto = (h, t) => h.page.locator('tr', { hasText: t }).filter({ visible: true }).last();
const ultima = (h) => h.page.locator('#tbody_fieldlist > tr:last-child');
const penultima = (h) => h.page.locator('#tbody_fieldlist > tr:nth-last-child(2)');
// Box n with its number on the right / above it. The default number sits left of the box and hides the end of the
// previous button's label in a toolbar (N1, «Guard 5 Cancelar»). Inline style, so record.js's per-frame «lr» toggle keeps it.
const numero = (h, n, css) => h.page.evaluate(([n, css]) => document.querySelectorAll('.v-box b').forEach((b) => {
  if (b.textContent === String(n)) Object.assign(b.style, css); }), [n, css]);
const cajaDerecha = async (h, n, loc) => { await h.box(n, loc); await numero(h, n, { left: 'auto', right: '-2.3vw' }); };
const cajaArriba = async (h, n, loc) => { await h.box(n, loc);
  await numero(h, n, { left: '-.2vw', top: 'auto', bottom: 'calc(100% + .25vw)', transform: 'none' }); };
// A click that loads another page keeps the video layer (subtitle, cursor).
const pulsa = (h, id, loc) => async () => { await h.clear(); await c.navega(h, id, () => h.click(loc())); await cierra(h); };
// Opens a sidebar group (Opciones de Agente, Formularios), boxes its child entry and loads it on the cue.
const grupoYhijo = (h, id, grupo, hijo, frase) => [[0, () => h.clear()],
  [0.3, async () => { await h.click(menu(h, grupo)); await h.sleep(700); }],
  [1.4, () => h.box(1, menu(h, hijo))],
  [h.cue(id, frase), pulsa(h, id, () => menu(h, hijo))]];
// Native <select>: the cursor goes to it and the value changes (the open list is not drawn in the recording).
const eligeNativo = async (h, loc, label) => { await h.moveTo(loc); await loc.selectOption({ label }); await h.sleep(300); };

// ---- off-camera lab tasks (lab.js n2 estado|sembrar|limpiar-camara|limpiar, and preparar/limpiar of the take) ----
const abrir = (p, m) => p.goto(c.BASE + '/index.php?menu=' + m, { waitUntil: 'networkidle' });
const celdas = (p, fila) => p.locator(fila).evaluateAll((rs) => rs.map((r) => [...r.cells].map((td) => td.innerText.replace(/\s+/g, ' ').trim())));
async function agentes(p, m) {   // «<number> <name>» of each row
  await abrir(p, m);
  return (await p.locator('tr:has(input[name=agent_number])').evaluateAll((rs) => rs.map((r) => {
    const n = r.querySelector('input[name=agent_number]').value;
    const t = [...r.cells].map((td) => td.innerText.trim()); return n + ' ' + t[t.indexOf(n) + 1]; })));
}
async function pausas(p) { await abrir(p, 'break_administrator'); return (await celdas(p, 'tr:has(input[name=id_break])')).map((t) => `${t[1]}: ${t[3]}`); }
async function formularios(p) {
  await abrir(p, 'form_designer&cbo_estado=all');
  return (await celdas(p, 'tr:has(input[name=id][type=radio])')).map((t) => `${t[1]}: ${t[3]}`);
}
async function confirmaYenvia(p, boton) {
  p.once('dialog', (d) => d.accept().catch(() => {}));   // «¿Está seguro que desea continuar?»
  await Promise.all([p.waitForNavigation({ waitUntil: 'networkidle' }).catch(() => {}), p.click(boton)]);
}
async function borrarAgente(p, m, n) {
  if (INTOCABLES[m].includes(n)) throw new Error(`${m} ${n} belongs to the lab and is never deleted`);
  await abrir(p, m);
  const r = p.locator(`input[name=agent_number][value="${n}"]`);
  if (!(await r.count())) return false;
  await r.check();
  await confirmaYenvia(p, '[name=delete]');
  if ((await agentes(p, m)).some((x) => x.startsWith(n + ' '))) throw new Error(`could not delete ${m} ${n}`);
  return true;
}
async function borrarFormulario(p, nombre) {
  if (INTOCABLES.form.includes(nombre)) throw new Error(`form ${nombre} belongs to the lab and is never deleted`);
  let n = 0;
  for (;;) {
    await abrir(p, 'form_designer&cbo_estado=all');
    const fila = p.locator('tr:has(input[name=id][type=radio])').filter({ has: p.locator('td', { hasText: new RegExp(`^\\s*${nombre}\\s*$`) }) });
    if (!(await fila.count())) return n;
    await fila.first().locator('input[name=id]').check();
    await confirmaYenvia(p, '[name=remove]');
    if (++n > 3) throw new Error('could not delete form ' + nombre);
  }
}

const lab = {
  // What the lab had before N2 (probe of 2026-12-17): the guide's examples.
  fabrica: { agents: ['8001 Ventas turno mañana'], cb_extensions: ['103 Ventas'], break_administrator: ['Comida: Activo'],
    form_designer: ['Encuesta de ventas: Activo'] },
  async estado(p) {
    return { agents: await agentes(p, 'agents'), cb_extensions: await agentes(p, 'cb_extensions'), break_administrator: await pausas(p),
      form_designer: await formularios(p) };
  },
  // Nothing to seed: the lab already has the examples. Checks what the scenes need.
  async sembrar(p, f) {
    const cbNueva = await (async () => { await abrir(p, 'cb_extensions&action=new_agent');
      return p.locator('[name=extension] option').allInnerTexts(); })();
    if (!cbNueva.includes('PJSIP/' + CB)) throw new Error(`extension ${CB} is not offered for callback: ${cbNueva.join(', ')}`);
    if ((await pausas(p)).some((x) => x.startsWith(PAUSA + ':'))) throw new Error(`a pause ${PAUSA} exists: the scenes would show it`);
    const s = { creado: [] };
    fs.mkdirSync(path.dirname(f), { recursive: true });
    fs.writeFileSync(f, JSON.stringify(s, null, 1));
    return s;
  },
  async limpiarCamara(p) {
    const a = await borrarAgente(p, 'agents', AGENTE);
    const b = await borrarAgente(p, 'cb_extensions', CB);
    const fo = await borrarFormulario(p, FORM);
    const pa = (await pausas(p)).filter((x) => x.startsWith(PAUSA + ':'));
    console.error(`n2 limpiar: agente ${AGENTE} ${a ? 'borrado' : 'no estaba'}; callback ${CB} ${b ? 'borrada' : 'no estaba'}; ` +
      `formulario «${FORM}» ${fo ? 'borrado' : 'no estaba'}` + (pa.length ? `; AVISO: la pausa ${pa} existe y no se puede borrar` : ''));
  },
  async limpiar(p, f) {
    await lab.limpiarCamara(p);
    if (fs.existsSync(f)) fs.unlinkSync(f);
  },
};

module.exports = {
  creados: [['agents', AGENTE], ['cb_extensions', CB], ['form_designer', FORM]],
  lab,
  async preparar(h) {
    const p = h.page;
    await p.addInitScript(c.MASK_IPS);
    await p.addInitScript(e.BLUR);
    await e.ocultarCampos(h, 'input[type=password]');
    await p.waitForLoadState('networkidle').catch(() => {});
    await c.entrar(p);
    if (await p.locator('#input_user').count()) await c.entrar(p);
    await lab.limpiarCamara(p);   // leftovers of a failed take
    await lab.sembrar(p, SEMBRADO);
    await abrir(p, 'break_administrator');   // Call Center open, Opciones de Agente folded
    await p.mouse.move(1180, 560);
  },
  async limpiar(h) { await lab.limpiar(h.page, SEMBRADO); },
  escenas: {
    // Lesson 03: agents.
    c1: (h) => grupoYhijo(h, 'c1', 'agentoptions', 'agents', 'después Agentes'),
    c2: (h) => [[0.3, () => h.box(1, P(h, 'a[href*=new_agent]'))]],
    c3: (h) => [[0.3, () => cajaArriba(h, 2, P(h, '[name=delete]'))], [h.cue('c3', 'Desconectar'), () => cajaArriba(h, 3, P(h, '[name=disconnect]'))]],
    c4: (h) => [[0, () => h.clear()], [0.3, () => cajaArriba(h, 4, P(h, "button:has-text('Mostrar Filtro')"))]],
    c5: (h) => [[0, () => h.clear()], [0.3, () => h.box(5, P(h, 'input[name=agent_number][value="8001"]'))],
      [h.cue('c5', 'La palomita'), () => h.box(6, filaNum(h, '8001').locator('img[src*=visto]'))]],
    c6: (h) => [[0, () => h.clear()], [0.3, () => h.box(7, filaNum(h, '8001').locator('td:nth-child(5)'))],
      [h.cue('c6', 'Editar'), () => cajaDerecha(h, 8, filaNum(h, '8001').locator('a[href*=edit_agent]'))]],
    d1: (h) => [[0, () => h.clear()], [0.2, () => h.box(1, P(h, 'a[href*=new_agent]'))],
      [h.cue('d1', 'Nuevo') + 0.6, pulsa(h, 'd1', () => P(h, 'a[href*=new_agent]'))]],
    d2: (h) => [[0.2, () => h.box(1, P(h, '[name=extension]'))], [h.cue('d2', 'por ejemplo'), () => h.type(P(h, '[name=extension]'), AGENTE)]],
    d3: (h) => [[0.2, () => h.box(2, P(h, '[name=description]'))], [0.8, () => h.type(P(h, '[name=description]'), AGENTE_NOMBRE)]],
    d4: (h) => [[0.2, () => h.box(3, P(h, '[name=password1]'))], [0.8, () => h.type(P(h, '[name=password1]'), PW)],
      [h.cue('d4', 'la misma'), () => h.box(4, P(h, '[name=password2]'))], [h.cue('d4', 'la misma') + 0.3, () => h.type(P(h, '[name=password2]'), PW)]],
    d5: (h) => [[0.2, () => h.box(5, P(h, '[name=eccpwd1]'))], [h.cue('d5', 'Puede dejarla'), () => h.box(6, P(h, '[name=eccpwd2]'))]],
    d6: (h) => [[0, () => h.clear()], [0.2, () => h.box(7, P(h, '[name=submit_save_agent]'))],
      [h.cue('d6', 'Cancelar'), () => cajaDerecha(h, 8, P(h, '[name=cancel]'))]],
    d7: (h) => [[0, () => h.clear()], [0.2, () => h.box(7, P(h, '[name=submit_save_agent]'))],
      [h.cue('d7', 'Guardar') + 0.4, pulsa(h, 'd7', () => P(h, '[name=submit_save_agent]'))]],
    e1: (h) => [[0.3, () => h.box(1, filaNum(h, AGENTE))]],
    e2: (h) => [[0, () => h.clear()], [0.3, () => h.box(1, filaNum(h, AGENTE).locator('td:nth-child(5)'))]],
    // Lesson 04: callback extensions.
    i1: (h) => [[0, () => h.clear()], ...e.paginaLateral(h, 'i1', '', 'cb_extensions', 'Extensiones Callback')],
    i2: (h) => [[0.3, () => h.box(1, P(h, 'a[href*=new_agent]'))], [h.cue('i2', 'Eliminar'), () => cajaArriba(h, 2, P(h, '[name=delete]'))]],
    i3: (h) => [[0, () => h.clear()], [0.3, () => cajaArriba(h, 3, P(h, '[name=disconnect]'))],
      [h.cue('i3', 'Estado'), () => h.box(4, filaNum(h, '103').locator('td:nth-child(4)'))],
      [h.cue('i3', 'Editar'), () => cajaDerecha(h, 5, filaNum(h, '103').locator('a[href*=edit_agent]'))]],
    j1: (h) => [[0, () => h.clear()], [0.2, () => h.box(1, P(h, 'a[href*=new_agent]'))],
      [h.cue('j1', 'Nueva') + 0.6, pulsa(h, 'j1', () => P(h, 'a[href*=new_agent]'))]],
    j2: (h) => [[0.2, () => h.box(1, P(h, '[name=extension]'))], [h.cue('j2', 'la 104'), () => h.moveTo(P(h, '[name=extension]'))]],
    j3: (h) => [[0.2, () => h.box(2, P(h, '[name=description]'))], [0.8, () => h.type(P(h, '[name=description]'), CB_NOMBRE)]],
    j4: (h) => [[0.2, () => h.box(3, P(h, '[name=password1]'))], [0.8, () => h.type(P(h, '[name=password1]'), PW)],
      [1.8, () => h.box(4, P(h, '[name=password2]'))], [2.1, () => h.type(P(h, '[name=password2]'), PW)]],
    j5: (h) => [[0.2, () => h.box(5, P(h, '[name=eccpwd1]'))], [0.8, () => h.box(6, P(h, '[name=eccpwd2]'))]],
    j6: (h) => [[0, () => h.clear()], [0.2, () => h.box(7, P(h, '[name=submit_save_agent]'))],
      [h.cue('j6', 'Cancelar'), () => cajaDerecha(h, 8, P(h, '[name=cancel]'))]],
    j7: (h) => [[0, () => h.clear()], [0.2, () => h.box(7, P(h, '[name=submit_save_agent]'))],
      [h.cue('j7', 'Guardar') + 0.4, pulsa(h, 'j7', () => P(h, '[name=submit_save_agent]'))]],
    k1: (h) => [[0.3, () => h.box(1, filaNum(h, CB))]],
    k2: (h) => [[0, () => h.clear()], [0.2, pulsa(h, 'k2', () => P(h, 'a[href*=new_agent]'))], [1.6, () => h.box(1, P(h, '[name=extension]'))]],
    // Lesson 05: pauses (the new one is cancelled).
    m1: (h) => [[0, () => h.clear()], ...e.paginaLateral(h, 'm1', '', 'break_administrator', 'Pausas')],
    m2: (h) => [[0.3, () => h.box(1, P(h, "a[href*='action=new']"))]],
    m3: (h) => [[0.3, () => cajaArriba(h, 2, P(h, '[name=activate]'))], [h.cue('m3', 'Desactivar'), () => cajaArriba(h, 3, P(h, '[name=deactivate]'))]],
    m4: (h) => [[0, () => h.clear()], [0.3, () => h.box(4, filaTexto(h, 'Comida').locator('input[name=id_break]'))],
      [h.cue('m4', 'Estado'), () => h.box(5, filaTexto(h, 'Comida').locator('td:nth-child(4)'))],
      [h.cue('m4', 'Editar pausa'), () => cajaDerecha(h, 6, filaTexto(h, 'Comida').locator("a[href*='action=edit']"))]],
    n1: (h) => [[0, () => h.clear()], [0.2, () => h.box(1, P(h, "a[href*='action=new']"))],
      [1.0, pulsa(h, 'n1', () => P(h, "a[href*='action=new']"))]],
    n2: (h) => [[0.2, () => h.box(1, P(h, '[name=nombre]'))], [h.cue('n2', 'por ejemplo'), () => h.type(P(h, '[name=nombre]'), PAUSA)]],
    n3: (h) => [[0.2, () => h.box(2, P(h, '[name=descripcion]'))],
      [h.cue('n3', 'por ejemplo'), () => h.type(P(h, '[name=descripcion]'), 'Curso o reunión de capacitación')]],
    n4: (h) => [[0, () => h.clear()], [0.2, () => cajaDerecha(h, 3, P(h, '[name=save]'))], [h.cue('n4', 'Cancelar'), () => h.box(4, P(h, '[name=cancel]'))]],
    n5: (h) => [[0, () => h.clear()], [0.2, () => h.box(4, P(h, '[name=cancel]'))],
      [h.cue('n5', 'pulsamos Cancelar') + 0.6, pulsa(h, 'n5', () => P(h, '[name=cancel]'))]],
    o1: (h) => [[0.3, () => h.box(1, filaTexto(h, 'Comida').locator('td:nth-child(4)'))]],
    // Lesson 06: forms.
    q1: (h) => grupoYhijo(h, 'q1', 'forms', 'form_designer', 'Diseñador de Formularios'),
    q2: (h) => [[0.3, () => h.box(1, P(h, "a[href*='action=add']"))]],
    q3: (h) => [[0.3, () => cajaArriba(h, 2, P(h, '[name=activate]'))], [0.9, () => cajaArriba(h, 3, P(h, '[name=deactivate]'))],
      [h.cue('q3', 'Eliminar'), () => cajaArriba(h, 4, P(h, '[name=remove]'))]],
    q4: (h) => [[0, () => h.clear()], [0.3, () => cajaArriba(h, 5, P(h, '#neo-table-filter-button'))]],
    q5: (h) => [[0, () => h.clear()], [0.3, () => h.box(6, filaTexto(h, 'Encuesta de ventas').locator('input[name=id]'))],
      [h.cue('q5', 'Editar'), () => cajaDerecha(h, 7, filaTexto(h, 'Encuesta de ventas').locator("a[href*='action=edit']"))]],
    r1: (h) => [[0, () => h.clear()], [0.2, () => h.box(1, P(h, "a[href*='action=add']"))],
      [1.0, pulsa(h, 'r1', () => P(h, "a[href*='action=add']"))]],
    r2: (h) => [[0.2, () => cajaDerecha(h, 1, P(h, '#form_nombre'))], [h.cue('r2', 'por ejemplo'), () => h.type(P(h, '#form_nombre'), FORM)]],
    r3: (h) => [[0.2, () => cajaDerecha(h, 2, P(h, '#form_description'))], [0.8, () => h.type(P(h, '#form_description'), FORM_DESC)]],
    r4: (h) => [[0.2, () => h.box(3, ultima(h).locator('td.formfield_name input'))],
      [h.cue('r4', 'el texto'), () => h.type(ultima(h).locator('td.formfield_name input'), 'Nombre del cliente')]],
    r5: (h) => [[0.2, () => h.box(4, ultima(h).locator('td.formfield_type select'))]],
    r6: (h) => [[0.2, () => h.box(5, ultima(h).locator('input[name=formfield_add]'))],
      [h.cue('r6', 'botón más') + 0.3, async () => { await h.click(ultima(h).locator('input[name=formfield_add]')); await h.clear(); await h.sleep(500);
        await h.box(5, ultima(h)); }]],
    r7: (h) => [[0, () => h.clear()], [0.2, () => h.box(3, ultima(h).locator('td.formfield_name input'))],
      [0.6, () => h.type(ultima(h).locator('td.formfield_name input'), 'Producto de interés')],
      [h.cue('r7', 'Tipo lista'), async () => { await h.box(4, ultima(h).locator('td.formfield_type select'));
        await eligeNativo(h, ultima(h).locator('td.formfield_type select'), 'Tipo lista');
        await h.click(ultima(h).locator('td.formfield_name input')); }]],
    r8: (h) => [[0, () => h.clear()], [0.2, () => h.box(6, ultima(h).locator('td.formfield_enumval'))],
      [0.6, async () => { for (const o of ['Paquete básico', 'Paquete empresarial']) {
        await h.type(ultima(h).locator('input[name=formfield_enumlist_newitem]'), o);
        await h.click(ultima(h).locator('input[name=formfield_additem]')); await h.sleep(300); } }]],
    r9: (h) => [[0.2, () => h.box(7, ultima(h).locator('input[name=formfield_delitem]'))]],
    s1: (h) => [[0, () => h.clear()], [0.2, () => h.box(5, ultima(h).locator('input[name=formfield_add]'))],
      [h.cue('s1', 'botón más') + 0.3, async () => { await h.click(ultima(h).locator('input[name=formfield_add]')); await h.clear(); await h.sleep(500);
        await h.box(5, penultima(h)); }]],
    s2: (h) => [[0, () => h.clear()], [0.2, () => h.box(3, ultima(h).locator('td.formfield_name input'))],
      [0.6, () => h.type(ultima(h).locator('td.formfield_name input'), 'Fecha de seguimiento')],
      [h.cue('s2', 'Tipo fecha') + 0.8, async () => { await h.box(4, ultima(h).locator('td.formfield_type select'));
        await eligeNativo(h, ultima(h).locator('td.formfield_type select'), 'Tipo fecha');
        await h.click(ultima(h).locator('input[name=formfield_add]')); await h.clear(); await h.sleep(500); await h.box(3, penultima(h)); }]],
    s3: (h) => [[0, () => h.clear()], [0.3, () => h.box(8, P(h, 'td.formfield_col_order'))],
      [h.cue('s3', 'botón menos'), () => h.box(9, h.page.locator('#tbody_fieldlist > tr:first-child input[name=formfield_del]'))]],
    s4: (h) => [[0, () => h.clear()], [0.2, () => h.box(10, P(h, 'input[name=apply_changes]'))],
      [h.cue('s4', 'Cancelar'), () => cajaDerecha(h, 11, P(h, 'input[name=cancel]'))]],
    s5: (h) => [[0, () => h.clear()], [0.2, () => h.box(10, P(h, 'input[name=apply_changes]'))],
      [h.cue('s5', 'Guardar') + 0.4, pulsa(h, 's5', () => P(h, 'input[name=apply_changes]'))]],
    t1: (h) => [[0.3, () => h.box(1, filaTexto(h, FORM))]],
    t2: (h) => [[0, () => h.clear()], ...e.paginaLateral(h, 't2', '', 'form_list', 'Vista Previa de Formularios')],
    t3: (h) => [[0.2, () => cajaDerecha(h, 1, filaTexto(h, FORM).locator('a[href*=preview]'))],
      [h.cue('t3', 'Vista previa') + 0.6, pulsa(h, 't3', () => filaTexto(h, FORM).locator('a[href*=preview]'))]],
    t4: (h) => [[0.2, () => cajaArriba(h, 1, P(h, 'table.tabForm:has(#form_nombre)'))], [h.cue('t4', 'los campos'), () => cajaArriba(h, 2, P(h, '.neo-module-content fieldset'))]],
  },
};
