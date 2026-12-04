<!--
SPDX-FileCopyrightText: 2026 Evert Daniel Romero Garrido <tlaniapbx@gmail.com>
SPDX-License-Identifier: GPL-3.0-or-later
-->
# Fallas: Extras

Sigue el formato de [`../FALLAS.md`](../FALLAS.md). Estado: *corregida en rama X* (con el repositorio, la rama y el commit), *abierta* o *no reproducible*.

| id | área | página | pasos | observado | esperado | evidencia | causa sospechosa | reparación propuesta | estado |
|---|---|---|---|---|---|---|---|---|---|
| EXT-001 | Extras | `index.php?menu=meet` | Pulsar *Iniciar* (aun con la lista de correos vacía). | Se abre una ventana nueva en servidores externos de terceros (un dominio de videoconferencias y el MiroTalk público) con una sala nueva. Hace falta Internet y la reunión pasa por ese servicio. | Una sala en un servidor propio, o un aviso claro de que usa un servicio externo y que se puede desactivar. | sin imagen: la captura se quitó con el módulo | El módulo apunta a servidores públicos (*Powered by MiroTalk*). | Permitir configurar la dirección de un MiroTalk propio, avisar al usuario y mantenerlo desactivado por defecto en instalaciones sin Internet. | Resuelta quitando el módulo. Decisión del responsable del proyecto (2026-12-04): «quita el de meet no va para esta vercion». Tlania Meet se retiró de Tlania: el módulo, sus restos de licencia, la dependencia del metapaquete `tlania`, las pruebas que lo recorrían y la configuración de Let's Encrypt que copiaba la suya. **En `main`**: [tlania-extras #8](https://github.com/tlaniapbx/tlania-extras/pull/8), [tlania-extras #9](https://github.com/tlaniapbx/tlania-extras/pull/9), [tlania-release #9](https://github.com/tlaniapbx/tlania-release/pull/9), [tlania-distro #37](https://github.com/tlaniapbx/tlania-distro/pull/37), [tlaniaPBX #34](https://github.com/tlaniapbx/tlaniaPBX/pull/34), [tlania-security #18](https://github.com/tlaniapbx/tlania-security/pull/18). |
| EXT-002 | Extras | `index.php?menu=meet` | Abrir la pantalla. | Las etiquetas «Enviar emails de invitación a:» e «Id de Conferencia:» quedan tapadas en parte por sus campos. | Etiquetas completas. | sin imagen: la captura se quitó con el módulo | CSS del módulo (no investigado). | Ajustar el diseño del formulario. | No reproducible: revisado el 2026-12-04, en la imagen de evidencia lo que tapa las etiquetas son los números de la anotación, no los campos. El módulo ya no existe (véase EXT-001). |
