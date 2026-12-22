# Xenosaga Episode III en español para Project Zohar

**Versión 1.0 RC1** · Windows x64 · Project Zohar 0.3.1

[Descargar el mod listo para importar](https://github.com/dogratish/Xenosaga-III-Zohar-ES/releases/download/v1.0-rc1/Xenosaga_III_Zohar_ES_v1.0-RC1_Mod.zip) · [Descargar el integrador](https://github.com/dogratish/Xenosaga-III-Zohar-ES/releases/download/v1.0-rc1/X3_Dogratish_1.0_RC1.zip) · [Notas de la versión](https://github.com/dogratish/Xenosaga-III-Zohar-ES/releases/tag/v1.0-rc1)

Adapté la traducción de Jin Kisaragi para jugar Xenosaga Episode III en español con las voces en japonés. Recuperé los textos de interfaz que Project Zohar gestiona por separado y corregí el inicio de un subtítulo que apenas llegaba a verse.

## ¿Qué archivo descargo?

Necesitás [Project Zohar 0.3.1 para Windows x64](https://github.com/OpokXeno/project-zohar/releases/tag/0.3.1) y los dos discos de la edición estadounidense con la traducción española v1.0 de Jin Kisaragi para la edición Undub ya aplicada.

| Si ya tenés… | Descarga |
|---|---|
| Ambos discos traducidos y convertidos en un perfil compatible | [Mod listo para importar](https://github.com/dogratish/Xenosaga-III-Zohar-ES/releases/download/v1.0-rc1/Xenosaga_III_Zohar_ES_v1.0-RC1_Mod.zip). Incluí el ZPK y un LEEME. |
| Las dos ISO traducidas, todavía sin convertir | [Integrador](https://github.com/dogratish/Xenosaga-III-Zohar-ES/releases/download/v1.0-rc1/X3_Dogratish_1.0_RC1.zip). Prepara el perfil para importar el ZPK. También permite generarlo en tu PC. |

## Instalar el mod en un perfil compatible

1. Extraé `Xenosaga_III_Zohar_ES_v1.0-RC1_Mod.zip`. Para importar el ZPK no necesitás Python.
2. Cerrá el juego. Si ya usabas una beta, guardá una copia del perfil y de tus partidas.
3. Abrí el gestor con el perfil de los discos traducidos. Elegí **Mods → Episode III → Add a mod → Add mod pack (.zpk)**.
4. Seleccioná `X3_Dogratish_1.0_RC1.zpk` de la carpeta que extrajiste. Si el gestor ofrece actualizar mi beta, reemplazá solo esa adaptación.
5. Dejá habilitada una sola versión de mi mod, la **1.0 RC1**. Desactivá cualquier complemento anterior de sincronía. Iniciá el juego desde el mismo perfil.

Para desactivar mi adaptación, cerrá el juego y deshabilitala desde **Mods**. En el [LEEME del mod](LEEME.txt) explico cómo volver al perfil anterior.

## Preparar los discos con el integrador

Para usar el integrador necesitás Python 3.10 o posterior de 64 bits con Tcl/Tk y 18 GiB libres. Probé el asistente con Python 3.13. Extraé `X3_Dogratish_1.0_RC1.zip` en una carpeta nueva y cerrá Zohar.

Ejecutá `INTEGRAR.cmd` y elegí las dos ISO, la carpeta de Zohar y un destino nuevo. Si empezás desde cero, elegí **No** cuando el asistente pregunte si querés reanudar. Esperá la comprobación de los seis paquetes. Después usá `ABRIR_GESTOR.cmd` con `Perfil_X3_ES` e importá el ZPK del ZIP del mod como explico arriba. Si preferís generar ese mismo archivo en tu equipo, usá `CREAR_MOD.cmd` en lugar de descargarlo.

En la [guía del integrador](X3_Dogratish_1.0_RC1/INSTALACION.txt) explico los requisitos y cómo resolver los problemas de instalación.

## Cómo comprobar que funciona

En el ZIP del integrador incluí `COMPROBAR.cmd`. Con el gestor cerrado, ejecutalo y elegí el perfil `Perfil_X3_ES` que preparaste con el integrador. El mensaje **CORRECTO** confirma que el verificador encontró los seis paquetes y la RC1 activa.

También preparé una [lista de pruebas sin spoilers](X3_Dogratish_1.0_RC1/PRUEBAS.txt) para cuando juegues. Podés verificar cualquiera de las dos descargas con las [huellas SHA-256](SHA256SUMS.txt).

## Estado del proyecto

Conservé los 2.716 textos de subtítulos de la edición de referencia. Verifiqué las 865 tablas de la RC1 frente a la beta.2 y comprobé que las 32 muestras del ajuste de tiempo coincidieran. La prueba dirigida de la RC1 terminó sin errores, con un aviso de reserva de memoria.

Todavía me queda comprobar la sincronización con las voces durante una partida completa, revisar algunos rótulos y verificar el cambio de disco al llegar de forma natural. En Zohar 0.4.0 solo hice pruebas parciales con herramientas de la beta. Para esta RC1 usé 0.3.1.

[Qué probé y qué queda pendiente](X3_Dogratish_1.0_RC1/COBERTURA.md) · [Informe técnico](X3_Dogratish_1.0_RC1/TECNICO.md) · [Historial de cambios](CHANGELOG.md)

## Créditos

Quiero agradecerle a **Jin Kisaragi** por su traducción original al español. Agradezco al equipo de [Project Zohar](https://github.com/OpokXeno/project-zohar) por su trabajo en la versión de PC.

Soy **Dogratish**. Hice la adaptación a Project Zohar con asistencia de inteligencia artificial para las tareas técnicas y de programación. En [Créditos](X3_Dogratish_1.0_RC1/CREDITOS.txt) detallo las herramientas que usé y sus licencias.

Mantengo esta adaptación como un proyecto independiente de Project Zohar.
