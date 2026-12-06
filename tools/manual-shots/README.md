<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# manual-shots

Capturas de pantalla de la interfaz web de Tlania para el manual ilustrado: una especificación por página, recuadros rojos numerados sobre los elementos que explica el texto, máscaras y un registro JSON junto a cada imagen.

## Navegador elegido

Playwright para Python maneja el Chromium que trae el sistema (`executable_path=/usr/bin/chromium`); no se descarga ningún navegador. `python -I` ignora los site-packages del usuario, así que el laboratorio usa un entorno virtual fuera del repositorio: `python3 -m venv ~/tlania-lab/venv-shots && ~/tlania-lab/venv-shots/bin/pip install playwright pyyaml pillow`.

## Uso

```sh
export MANUAL_SHOTS_URL=https://<host>            # dirección del sitio (nunca se escribe en un archivo)
export MANUAL_SHOTS_PW_FILE=<archivo con la contraseña del administrador>
PY=~/tlania-lab/venv-shots/bin/python
$PY -I tools/manual-shots/shots.py check   tools/manual-shots/specs/<area>/*.json   # los selectores existen y son visibles
$PY -I tools/manual-shots/shots.py capture tools/manual-shots/specs/<area>/*.json   # escribe docs/manual/img/ui/<area>/
$PY -I tools/manual-shots/shots.py crawl   --json <archivo>                         # mapa de menús, solo navegación GET
bash tests/docs/manual_shots_test.sh
```

## Especificación (JSON o YAML)

```json
{"id": "02-dashboard", "area": "sistema", "title": "Dashboard", "url": "/index.php?menu=sysdash",
 "wait": {"selector": ".tl-dash"},
 "actions": [{"click": "#some-tab"}, {"wait_ms": 300}],
 "boxes": [{"selector": "#save", "label": "Guarda los cambios"}],
 "masks": [{"selector": ".serial", "mode": "fill"}, {"region": [10, 10, 200, 40], "mode": "blur"}],
 "full_page": false}
```

- `id` tiene la forma `NN-slug`; la imagen es `docs/manual/img/ui/<area>/<id>.png` y el registro `<id>.json`.
- `url` es una ruta, nunca un host. Las páginas de la PBX están dentro de un iframe: use `"url": "/index.php?menu=pbxadmin", "frame": "iframe#myframe", "frame_goto": "/admin/config.php?display=extensions"` y escriba los selectores tal como se ven dentro del marco.
- Los recuadros se numeran en el orden de la lista; la insignia roja se coloca tan arriba de la esquina superior izquierda del recuadro como lo permita la imagen (dentro de él solo cuando el recuadro toca el borde superior de la imagen). Agregue la explicación numerada a la página del manual en ese mismo orden.
- Acciones: `click`, `fill [selector, texto]`, `select [selector, valor]`, `press`, `wait_ms`, `scroll_to`, `set [selector, valor]`, `scroll_by`, `upload [selector, archivo]`, `drag [origen, destino]` (arrastra con el ratón), `dialog accept|dismiss` (responde el siguiente cuadro de confirmación; sin ella se cancela). Nunca envíe un formulario que haga una llamada o cambie el sistema sin una instantánea previa.
- El viewport está fijo en 1366x900; un elemento fuera de él necesita `full_page` o `scroll_to`.

## Privacidad

Antes de tomar la imagen se reescribe la página: las direcciones IPv4, las direcciones MAC y las series de 10 o más dígitos (números de teléfono) en el texto y en los valores de los campos pasan a `x.x.x.x`, `xx:xx:xx:xx:xx:xx` y `##########`, y los campos de contraseña muestran un número fijo de puntos. Una dirección IPv4 son cuatro números de 0 a 255 sin otro punto y número pegado (`1.2.3.4.5` no lo es); un número de versión de cuatro partes (`2.12.0.51`) se conserva cuando sigue a «versión», «version» o «v», o cuando está en una celda de tabla cuya columna o fila se rotula «Versión». Los campos de PIN con valor (lista de un conjunto de PIN, PIN de usuario y de administración de una conferencia, PIN de DISA, contraseña del buzón de voz y las contraseñas numéricas de colas, modo día/noche y mensajes masivos; lista `PIN_FIELDS` de `capture.py`) se cubren siempre con una máscara sólida, aunque la especificación no la pida. Las máscaras agregan rectángulos sólidos o de mosaico sobre lo que las reglas no pueden conocer (números de serie, nombres). Las imágenes se guardan sin bloques de texto PNG, EXIF, hora ni perfil de color. El registro solo contiene rutas.
