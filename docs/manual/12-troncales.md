# Troncales: PJSIP con una pasarela FXO Grandstream GXW410x

Esta guía conecta líneas telefónicas analógicas a Tlania con una pasarela FXO Grandstream
GXW410x (GXW4104/4108, firmware 1.4.1.5 probado). Se crea una troncal PJSIP en la que la pasarela
se registra con Tlania; la misma troncal recibe y hace las llamadas. Asterisk 24 solo tiene PJSIP
(`chan_sip` no existe).

Para unir Tlania con una central Issabel y salir a la calle por ella, vea
[Troncal IAX2 por un Issabel](17-troncal-iax2-issabel.md).

Las troncales y rutas se configuran en **PBX → Configuración PBX** (*PBX → PBX Configuration*).
Los nombres de los campos se citan como en la interfaz en inglés; en español aparecen traducidos
(por ejemplo *Trunks* = «Líneas troncales», *Apply Config* = «Aplicar Cambios»).

Valores de ejemplo (reemplácelos por los suyos):

| Valor | En esta guía |
|---|---|
| IP de la pasarela | `<IP-de-la-pasarela>` |
| IP de Tlania | `<IP-del-servidor>` |
| Cuenta SIP de la pasarela | `trunk2` (cuenta 2 = línea 2) |
| DID de las entrantes | `<DID>` |

## Ruta rápida

1. Tlania: troncal `trunk2` (registro de la pasarela) con **Match (Permit)** = IP de la pasarela;
   **Aplicar Cambios** (*Apply Config*).
2. Pasarela: respaldo de sus páginas de configuración; cuenta 2 apuntando a Tlania, contraseña de
   `trunk2`; **reiniciar la pasarela**.
3. Pasarela: entrantes de la línea a la cuenta 2.
4. Tlania: ruta entrante para `<DID>` y ruta saliente por `trunk2`.
5. Probar con la prueba de eco (`*43`) en ambos sentidos.
6. Pasarela: tonos de ocupado y desconexión, para que Tlania cuelgue cuando cuelga la otra persona
   ([sección 6](#6-colgado-de-la-línea-analógica)).

## 1. Troncal `trunk2` (la pasarela se registra)

**Conectividad → Líneas troncales → Añadir línea troncal PJSIP** (*Connectivity → Trunks → Add
PJSIP Trunk*):

| Campo | Valor |
|---|---|
| Trunk Name / Channel ID | `trunk2` |
| Authentication / Registration | `Inbound` / `Receive` |
| Username / Secret | `trunk2` / una contraseña propia |
| Context | `from-pstn` |
| DTMF Mode | `rfc4733` |
| RTP Symmetric / Rewrite Contact | `yes` / `yes` |
| Direct Media | `no` |
| Codecs | ulaw, alaw, gsm |
| Qualify Frequency | `60` |
| From User / From Domain | `trunk2` / `<IP-de-la-pasarela>` |
| SIP Server | (vacío: la pasarela se registra) |
| **Match (Permit)** | `<IP-de-la-pasarela>` |

**Match (Permit) es obligatorio para las entrantes:** las INVITE de la pasarela llegan con
`From: <sip:unknown@...>` (el número de quien llama), no con `trunk2`. Sin Match, PJSIP no las
asocia a la troncal y responde `401 Unauthorized` sin fin.

El campo `identify` que genera Match requiere la corrección de la falla PBZ-024 (tlaniaPBX #56);
compruébelo con `pjsip show identify trunk2` ([sección 5](#5-verificar)).

## 2. Llamadas salientes

Con la pasarela registrada, `trunk2` también marca: Tlania envía la llamada al contacto desde el
que la pasarela se registró. Así se hizo la llamada real de validación (2026-12-05): ruta
`Por_pasarela` → `PJSIP/trunk2`, contestada y registrada en el CDR. No hace falta otra troncal.

Si la pasarela no está registrada, `trunk2` no tiene contacto y no puede marcar ("Could not create
dialog to invalid URI"). Solo si necesita marcar sin depender del registro, cree una segunda
troncal PJSIP (por ejemplo `gw-salida`; no se usó en la validación):

| Campo | Valor |
|---|---|
| Authentication / Registration | `none` / `none` |
| SIP Server | `<IP-de-la-pasarela>` |
| Context, DTMF, codecs | como la troncal de entrada |

En ese caso úsela en **Conectividad → Rutas salientes** (*Connectivity → Outbound Routes*) en lugar
de `trunk2`.

## 3. Pasarela GXW410x

En la interfaz web de la pasarela:

| Página | Campo | Valor |
|---|---|---|
| Accounts → Account 2 | `P402` SIP Server | `<IP-del-servidor>` |
| Accounts → Account 2 | `P403` Outbound Proxy | `<IP-del-servidor>` |
| Accounts → SIP User ID | `P3121` Authenticate Password (cuenta 2) | la contraseña de `trunk2` |
| Settings → Channels Settings → Unconditional Call Forward to VoIP | `P3306` SIP Server | `ch2:p2;` para la línea 2 (las demás líneas conservan su valor; por ejemplo `ch1:p1;ch2:p2;ch3-4:p1;`) |
| Settings → Channels Settings → Unconditional Call Forward to VoIP | `P3607` User ID | el `<DID>` al que llegan las entrantes |

Cuidados:

- **La pasarela no aplica los cambios de una cuenta SIP hasta reiniciarse** (Maintenance →
  Reboot); sin reinicio no envía ningún REGISTER. El reinicio corta todas sus líneas unos 30 s.
- En la página de usuarios están las contraseñas de las cuatro cuentas y se muestran vacías:
  envíe solo los campos que cambia, o borrará las de las otras cuentas.
- Cada cuenta escucha en su propio puerto: 5060 = cuenta 1, 5062 = cuenta 2, 5064, 5066...
- **Antes de cambiarla**, haga un respaldo de las páginas de configuración de la pasarela (guarde
  cada página desde el navegador o anote sus valores) para poder dejarla como estaba.

## 4. Rutas

- **Conectividad → Rutas entrantes** (*Inbound Routes*): DID `<DID>`, destino el que corresponda
  (para la prueba, el código de función de la prueba de eco, `*43`).
- **Conectividad → Rutas salientes** (*Outbound Routes*): el patrón de marcado de su país (México:
  `NXXXXXXXXX`), troncal `trunk2`. En la validación, la ruta se llamó `Por_pasarela`.

## 5. Verificar

```sh
asterisk -rx "pjsip show endpoint trunk2" | grep -E "context|allow|direct_media"
asterisk -rx "pjsip show aor trunk2" | grep max_contacts      # 1
asterisk -rx "pjsip show identify trunk2"                     # match : <IP-de-la-pasarela>/255.255.255.255
asterisk -rx "pjsip show contacts"                            # trunk2/sip:trunk2@<IP-de-la-pasarela>:5062  Avail
asterisk -rx "pjsip show channelstats"                        # durante una llamada: paquetes y pérdidas
```

### Prueba de audio en ambos sentidos

`Playback` cuelga al terminar el mensaje; para probar la troncal use un contexto de eco en
`/etc/asterisk/extensions_custom.conf` (archivo del administrador, Tlania no lo reemplaza):

```ini
; Two-way audio check through a trunk (echo test, 60 s max, recorded)
[tlania-test-echo]
exten => s,1,Answer()
 same => n,Set(TIMEOUT(absolute)=60)
 same => n,MixMonitor(/var/spool/asterisk/monitor/test-echo-${UNIQUEID}.wav)
 same => n,Playback(demo-echotest)
 same => n,Echo()
 same => n,Hangup()
```

```sh
asterisk -rx "dialplan reload"
asterisk -rx "channel originate PJSIP/trunk2/sip:<número>@<IP-de-la-pasarela>:5062 extension s@tlania-test-echo"
```

El teléfono llamado debe oír las instrucciones y su propia voz. Una llamada entrante al `<DID>`
con destino `*43` prueba el otro sentido.

## 6. Colgado de la línea analógica

En una línea FXO la compañía no envía una señal de colgado: cuando la otra persona cuelga, la
línea solo manda el tono de ocupado (Telmex, México: 480 + 620 Hz). Si la pasarela no lo reconoce,
el canal `PJSIP/trunk2-…` sigue abierto en Tlania hasta que se cuelga del lado de la oficina.

Configure solo lo de la cuenta y el puerto de Tlania (aquí, cuenta 2): los demás puertos pueden
ser de otra central. Los tonos y la desconexión de la página FXO (`config_o8.htm`) valen para
todos los puertos; acuérdelos con quien administra esa otra central.

**Call Progress Tones.** En el firmware 1.4.1.5 la cadencia `c=on/off` va en **unidades de 10 ms**,
no en milisegundos: `c=500/500` son 5 s sonando y 5 s en silencio, y la pasarela nunca reconoce el
tono. Conserve las frecuencias y los volúmenes y cambie solo la cadencia:

| Código | Cadencia probada |
|---|---|
| `P3001` (tono de llamada, *Ringback*) | `c=200/400` |
| `P3002` (ocupado, *Busy*) | `c=50/50` |
| `P3003` (reorden, *Reorder*) | `c=25/25` |

Ejemplo: `f1=480@<volumen>,f2=620@<volumen>,c=50/50;`. Si omite `f2`, la pasarela conserva la
frecuencia anterior; para quitarla escriba `f2=0@<volumen>`.

**Desconexión:**

| Campo | Código | Valor |
|---|---|---|
| Enable Tone Disconnect | `P3605` | `Yes` |
| Current Disconnect | `P3603` / `P3604` | `Yes`, 100 ms |
| Polarity Reversal | `P3606` | `No` |
| Call Supervision | `P3629` | `No` |
| Silence Suppression | `P3402` | `Yes` |
| Silence Timeout | `P3202` | 60 s |

Los cambios valen hasta reiniciar la pasarela.

**Prueba.** Llame a un teléfono externo, conteste, hable y cuelgue del lado externo. Tlania debe
cerrar el canal sola en segundos:

```sh
asterisk -rx "core show channels"    # PJSIP/trunk2-… desaparece tras colgar del lado externo
```

Resultado en el laboratorio (2026-12-04): al colgar la otra persona, el canal se cerró solo unos
11 s después de contestar; la prueba de eco se oyó clara en ambos sentidos, sin cortes.

## Equivalencias chan_sip → PJSIP

Para pasar una troncal `chan_sip` de Issabel 5:

| chan_sip | Campo de la troncal PJSIP |
|---|---|
| `type=friend` + la pasarela se registra | Authentication `Inbound`, Registration `Receive` |
| `username`, `secret` | Username, Secret |
| `context=from-pstn` | Context `from-pstn` |
| `dtmfmode=rfc2833` | DTMF Mode `rfc4733` (mismo método) |
| `nat=yes` | RTP Symmetric `yes`, Rewrite Contact `yes` |
| `directmedia=no` / `canreinvite=no` | Direct Media `no` |
| `allow=ulaw&alaw&gsm` | Codecs ulaw, alaw, gsm |
| `qualify=yes` | Qualify Frequency `60` |
| `fromuser` / `fromdomain` | From User / From Domain |
| `insecure=port,invite` + `host=` | Match (Permit) = IP de la pasarela |
