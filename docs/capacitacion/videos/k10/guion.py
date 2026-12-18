"""K10 · Receta: centro de atención (lesson 19-recetas/10). Recipe shape, figures only: no live central, the lab is not used.
Unlike K1-K9, K10 is a video of its own. Each step names the video that teaches it (series N for the Call Center, C4a for
the queues). The figure is the guide's agent console with a call (the phone number is already masked in it)."""
import sys; sys.path.insert(0, 'herramientas')
from narracion_base import Leccion

GUIA = '../tlania-docs/docs/capacitacion/img/callcenter/'
L = Leccion('k10', 'K10', 'K10 · Receta: centro de atención', imagenes=[GUIA + 'cc-cons-04-llamada.png'],
            decir={'Call Center': 'col center', 'A8001,0': 'a ocho mil uno coma cero', 'CSV': 'ce ese ve',
                   'N1': 'ene uno', 'N2': 'ene dos', 'N3': 'ene tres', 'N4': 'ene cuatro', 'N5': 'ene cinco',
                   'C4a': 'ce cuatro a', 'K4': 'ka cuatro', 'K7': 'ka siete', 'L1': 'ele uno'})
L.out['voz']['motor'] = 'local'      # local voice only (Kelyn, seed 42)
L.out['pantalla'].pop('url', None)   # nothing is recorded: never open a central
# The guide's screenshot is a whole page: crop the sidebar, header and footer so the console and its boxes 1-8 read larger.
from PIL import Image
Image.open(L.dir / 'img' / 'cc-cons-04-llamada.png').crop((272, 180, 1342, 975)).save(L.dir / 'img' / 'cc-cons-04-consola.png')
FIG = 'img/cc-cons-04-consola.png'
T = 'Centro de atención'

L.portada(T, 'Una cola con agentes y una campaña de salida, de principio a fin.')
L.hola([('Atender a los clientes en una cola', 'contesta'), ('Llamarlos con una campaña', 'campaña'), ('Cómo comprobarlo', 'comprobarlo')],
       'Hola, soy Tania. Hoy, una receta: un centro de atención que contesta a los clientes en una cola, los llama con una campaña, y cómo comprobarlo.')

LOGRA = L.card('01', 'Receta · Call Center', T, L.T, 'Qué logra')
L.seg('b1', 'El agente 8001, Ventas turno mañana, contesta a los clientes con la campaña Atención a clientes, en la cola 500 Ventas.', LOGRA)
L.seg('b2', 'Cuando la central marca la lista de Cobranza diciembre, en la cola 501, le pasa al mismo agente cada llamada que contestan.', LOGRA)
L.seg('b3', 'El supervisor lo sigue todo en vivo y en los reportes.', LOGRA)

ANTES = [('Extensión 103 con teléfono · K7', '103'), ('Troncal a la calle · K4', 'troncal'), ('La lista de clientes en CSV', 'CSV')]
L.lista('e1', 'Antes de empezar: la extensión 103, con un teléfono conectado. Es el teléfono del agente; vea el video K7.', 'Antes de empezar', 'Lo que necesita', ANTES, 0, '01', L.T)
L.lista('e2', 'Una troncal para marcar a la calle, como en la receta del video K4.', 'Antes de empezar', 'Lo que necesita', ANTES, 1, '01', L.T)
L.lista('e3', 'Y en un archivo CSV, la lista de clientes a llamar.', 'Antes de empezar', 'Lo que necesita', ANTES, 2, '01', L.T)

P1 = [('Marcador en marcha · N1', 'marcador'), ('Agente 8001 · N2', 'agente 8001'), ('Colas 500 y 501, A8001,0 · C4a y N3', 'colas'),
      ('Pausa Comida · N2', 'pausa'), ('El formulario · N2', 'formulario')]
F1 = ['1. Revise que el marcador esté en marcha, como en el video N1.',
      '2. Dé de alta al agente 8001, como en el video N2.',
      '3. Cree las colas 500 Ventas y 501 Cobranza, con el agente fijo A8001,0. Videos C4a y N3.',
      '4. Cree la pausa Comida. Está en el video N2.',
      '5. Cree el formulario que llenará el agente, también en el video N2.']
for k, f in enumerate(F1):
    L.lista(f'p{k + 1}', f, 'Los pasos 1 a 5', 'Preparar el Call Center', P1, k, '02', L.P)
P2 = [('Campaña Atención a clientes · N3', 'Atención a clientes'), ('Campaña Cobranza diciembre · N3', 'Cobranza diciembre'),
      ('El agente en la consola · N4', 'consola'), ('Monitoreo y reportes · N5', 'Monitoreo')]
F2 = ['6. Reserve la cola 500 y cree la campaña entrante Atención a clientes. Video N3.',
      '7. Campaña saliente Cobranza diciembre en la cola 501: cargue los números y actívela. Video N3.',
      '8. El agente inicia sesión en la consola con la extensión 103 y atiende las llamadas. Video N4.',
      '9. El supervisor abre Monitoreo de Agentes y, al final del día, Detalle de Llamadas. Video N5.']
for k, f in enumerate(F2):
    L.lista(f'p{k + 6}', f, 'Los pasos 6 a 9', 'Campañas y consola', P2, k, '03', L.P)
L.seg('k1', 'Use una cola distinta para cada campaña: una cola reservada para llamadas entrantes no se puede usar en una campaña saliente.',
      L.card('03', 'Consejo', 'Una cola para cada campaña', L.T, 'Entrante en la 500, saliente en la 501.'))

L.seg('f0', 'Así se ve al terminar: la consola del agente con una llamada.', L.card('04', 'Cómo se ve al terminar', 'Consola de Agente', L.P))
L.fig('f1', 'Uno, el estado: Conectado a la llamada, con su tiempo. Dos, Información: la campaña, el número y los datos del cliente.', FIG)
L.fig('f2', 'Tres, el guion que el agente lee al cliente. Cuatro, el formulario que llena durante la llamada.', FIG)
L.fig('f3', 'Cinco a ocho: Colgar, Poner en espera, Transferir a otra extensión, y Guardar datos del formulario.', FIG)

CK = [('Cola 500: Atención a clientes', 'cola 500'), ('Cobranza diciembre en la consola', 'Cobranza diciembre'), ('Detalle de Llamadas: las dos, Exitosa', 'Detalle de Llamadas')]
L.lista('c1', 'Con el agente en la consola, llame a la cola 500 desde otra extensión: en Información aparece Atención a clientes.', 'Comprobar', 'Cómo comprobar que funciona', CK, 0, '05', L.P)
L.lista('c2', 'En el horario de Cobranza diciembre, cuando contestan, la consola muestra la campaña con el número y el nombre del cliente.', 'Comprobar', 'Cómo comprobar que funciona', CK, 1, '05', L.P)
L.lista('c3', 'En Detalle de Llamadas: una Entrante en la cola 500 y una Saliente en la 501, del agente 8001, las dos Exitosa.', 'Comprobar', 'Cómo comprobar que funciona', CK, 2, '05', L.P)
L.seg('c4', 'Si una llamada llega sin campaña, guion ni formulario, revise el horario: fuera de él, la llamada entra a la cola, pero sin campaña.',
      L.card('05', 'Importante', 'Revise el horario de la campaña', L.T, 'Fuera del horario, la llamada entra sin campaña.'))

RES = [('Una cola para cada campaña', 'cola'), ('El agente: consola con la 103', 'agente'), ('El supervisor: monitoreo y reportes', 'supervisor')]
L.lista('r1', 'Resumen. Una cola para cada campaña: la 500 entrante y la 501 saliente.', 'Resumen', 'Lo que vimos', RES, 0, '06', L.P)
L.lista('r2', 'El agente atiende en la consola, con la extensión 103.', 'Resumen', 'Lo que vimos', RES, 1, '06', L.P)
L.lista('r3', 'Y el supervisor lo sigue en el monitoreo y en los reportes.', 'Resumen', 'Lo que vimos', RES, 2, '06', L.P)
L.cierre('L1 · Diagnóstico', 'Dónde mirar cuando algo falla.', 'el diagnóstico para el técnico')
L.guardar()
