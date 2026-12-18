# Guion: K10 · Receta: centro de atención

Video narrado por Tania (voz local «Kelyn», semilla 42), con subtítulos. Fuente: la guía
<https://www.tlaniapbx.com/guias/K10-receta-centro-de-atencion.pdf>, que se arma con la lección
`tlania-docs/docs/capacitacion/19-recetas/10-centro-de-atencion.md` (página de la guía:
`docs/capacitacion/guias/K10-receta-centro-de-atencion.md`). Los subtítulos repiten las frases de la
lección, recortadas; no se agregan pasos.

- **Forma:** receta (`herramientas/receta.py` y sus piezas): tarjeta «Qué logra», «Antes de empezar»,
  los nueve pasos resaltados uno por segmento (cada uno nombra el video que lo enseña), la figura
  «Cómo se ve al terminar» y las comprobaciones. No se graba la central: solo tarjetas y la figura de
  la guía. No se usa el laboratorio.
- **Estilo:** serie K igual que K1, K4 y K7 (acento `#17735E`, cenefa `cenefa_piramides_02`).
- **A diferencia de K1–K9**, K10 es un video propio (no comparte video con otras recetas).
- **Videos que enseñan cada paso:** N1 «Qué es el Call Center y cómo se prepara», N2 «Agentes, pausas y
  formularios», N3 «Campañas entrantes y salientes», N4 «La consola del agente», N5 «Reportes, monitoreo
  y fallas»; las colas, C4a «Grupos de timbrado y colas»; el teléfono, K7 (receta Conectar un
  teléfono); la troncal, K4 (receta Llamar a celulares).
- **Figura:** `img/callcenter/cc-cons-04-llamada.png` (Consola de Agente con una llamada, recuadros 1 a 8;
  el número de teléfono ya viene tapado).
- **Leyenda:** `T` = tarjeta, `F` = figura de la guía.

| # | T/F | Qué se ve | Subtítulo |
|---|---|---|---|
| a1 | T | Portada | Recetas: centro de atención. |
| a2 | T | Hola, soy Tania (3 puntos) | Hola, soy Tania. Hoy, una receta: un centro de atención que contesta a los clientes en una cola, los llama con una campaña, y cómo comprobarlo. |
| b1 | T | 01 · Qué logra | El agente 8001, Ventas turno mañana, contesta a los clientes con la campaña Atención a clientes, en la cola 500 Ventas. |
| b2 | T | 01 · Qué logra | Cuando la central marca la lista de Cobranza diciembre, en la cola 501, le pasa al mismo agente cada llamada que contestan. |
| b3 | T | 01 · Qué logra | El supervisor lo sigue todo en vivo y en los reportes. |
| e1–e3 | T | Antes de empezar (lista, punto resaltado) | La extensión 103 con su teléfono (K7) · una troncal para marcar a la calle (K4) · la lista de clientes en un archivo CSV. |
| p1–p5 | T | Los pasos 1 a 5 (Preparar) | Marcador en marcha (N1) · agente 8001 (N2) · colas 500 y 501 con A8001,0 (C4a y N3) · pausa Comida (N2) · formulario (N2). |
| p6–p9 | T | Los pasos 6 a 9 (Campañas y consola) | Atención a clientes en la cola 500 reservada (N3) · Cobranza diciembre en la 501 (N3) · consola con la 103 (N4) · Monitoreo de Agentes y Detalle de Llamadas (N5). |
| k1 | T | Consejo | Use una cola distinta para cada campaña: una cola reservada para llamadas entrantes no se puede usar en una campaña saliente. |
| f1–f3 | F | Consola de Agente con una llamada | 1 Estado · 2 Información · 3 Guion · 4 Formulario · 5 Colgar · 6 Poner en espera · 7 Transferir · 8 Guardar datos. |
| c1–c3 | T | Cómo comprobar (lista) | Llamada a la cola 500 con Atención a clientes · Cobranza diciembre en la consola · Detalle de Llamadas: Entrante en 500 y Saliente en 501, Exitosa. |
| c4 | T | Importante | Si una llamada llega sin campaña, guion ni formulario, revise el horario de la campaña. |
| r1–r3 | T | Resumen | Una cola por campaña · el agente en la consola con la 103 · el supervisor en el monitoreo y los reportes. |
| z1, z2 | T | Próximo video (L1 · Diagnóstico) y colección | — |

El texto exacto de cada segmento está en `herramientas/guiones/k10.py`.
