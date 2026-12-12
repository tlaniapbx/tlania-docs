# AppArmor

Tlania deja AppArmor tal como lo distribuye Debian 13: habilitado, con los perfiles de serie, y
**sin ningún perfil propio** en esta beta. Ningún servicio de la central (Apache, PHP-FPM,
MariaDB, Postfix, Cyrus, Asterisk) queda confinado, así que AppArmor no debería bloquear nada de
Tlania. Algunos programas de Debian sí tienen su perfil en modo enforce (por ejemplo `chronyd`, el
servicio de hora). No lo desactive: no hace falta.

## Comprobar

```sh
cat /sys/module/apparmor/parameters/enabled            # Y
aa-status                                              # perfiles cargados; ninguno de Tlania
ps -eZ | grep -E "apache2|php-fpm|mariadbd|master|cyrmaster|asterisk"   # todos "unconfined"
journalctl -k -b | grep -i "apparmor.*DENIED"          # (sin salida)
```

En una central instalada desde la ISO (validación de la próxima 0.1.0-beta.2, todavía sin
publicar, 2026-12-05) `aa-status` mostró 108 perfiles cargados y 9 en modo enforce, todos de Debian (`man`, `chronyd`, `kea-dhcp4`,
`kea-lfc`, `lsb_release`, `nvidia_modprobe` y sus subperfiles); el único proceso confinado fue
`chronyd` (2 procesos). Ningún servicio de la central quedó confinado y no hubo ninguna línea
`DENIED`. El número exacto de perfiles puede cambiar con los paquetes de Debian instalados.

## Si aparece una denegación

Una línea `apparmor="DENIED"` en el journal del kernel que nombre un programa de Tlania es un
error de esta beta. Infórmelo en el gestor de incidencias de
[tlania-distro](https://github.com/tlaniapbx/tlania-distro/issues) con:

- la línea completa del journal (`journalctl -k -b | grep -i "apparmor.*DENIED"`);
- la salida de `aa-status`;
- qué estaba haciendo (página de la interfaz web, llamada, comando);
- la versión: `cat /etc/tlania-release`.

## En contenedores

Dentro de un contenedor sin privilegios AppArmor no está disponible (`aa-status` no existe allí).
Las comprobaciones de esta página solo tienen sentido en una máquina física o virtual.
