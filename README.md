# Xenosaga Episode III en español para Project Zohar

**Paquete 1.0 RC1.2** · Windows x64 · Mod 1.0 RC1

[Descargar el asistente con el mod](https://github.com/dogratish/Xenosaga-III-Zohar-ES/releases/download/v1.0-rc1.2/Xenosaga_III_Zohar_ES_v1.0-RC1.2_Asistente.zip) · [Todas las descargas](https://github.com/dogratish/Xenosaga-III-Zohar-ES/releases/tag/v1.0-rc1.2) · [Guía en texto](LEEME.txt)

Con la autorización de **Jin Kisaragi**, publico mi adaptación de su traducción al español de **Xenosaga Episode III** para Project Zohar.

Conservé las voces en japonés de la edición Undub. Recuperé los textos de interfaz que Project Zohar gestiona por separado y corregí el inicio de un subtítulo que apenas llegaba a verse.

Personalicé el asistente de Episode III con un fondo y un ícono propios. Los integré en el ejecutable y organicé los controles para que las rutas y el progreso se lean con claridad. **Si ya jugás con la RC1, podés conservar tu instalación.**

## ¿Qué archivo descargo?

Si empezás con las ISO de Jin, **descargá solo el ZIP del asistente**. Ahí incluí también el ZPK y las instrucciones.

Necesitás [Project Zohar para Windows x64](https://github.com/OpokXeno/project-zohar/releases) y los dos discos de la edición estadounidense con la traducción española v1.0 de Jin Kisaragi para la edición Undub ya aplicada.

| Tu situación | Descarga |
|---|---|
| Tengo las dos ISO de Jin o aparece el error -9 | [Asistente y mod en un ZIP](https://github.com/dogratish/Xenosaga-III-Zohar-ES/releases/download/v1.0-rc1.2/Xenosaga_III_Zohar_ES_v1.0-RC1.2_Asistente.zip) |
| Ya convertí los dos discos traducidos en un perfil compatible | [Solo el mod con su LEEME](https://github.com/dogratish/Xenosaga-III-Zohar-ES/releases/download/v1.0-rc1.2/Xenosaga_III_Zohar_ES_v1.0-RC1.2_Mod.zip) |

## Preparar las dos ISO e instalar el mod

1. Extraé el [ZIP del asistente](https://github.com/dogratish/Xenosaga-III-Zohar-ES/releases/download/v1.0-rc1.2/Xenosaga_III_Zohar_ES_v1.0-RC1.2_Asistente.zip) completo y ejecutá Preparar_ISO_Episode_III.exe.
2. Elegí las dos ISO de Jin en cualquier orden. Seleccioná una carpeta de destino y pulsá **Preparar copias**.
3. Cuando aparezca **Copias verificadas**, pulsá **Abrir carpeta**.
4. Abrí Episode III en Project Zohar. En un perfil nuevo, seleccioná **Disco 1 - Zohar.iso** y **Disco 2 - Zohar.iso** de la carpeta **Episode III - ISO para Zohar**. Esperá a que termine la conversión.
5. En **Mods → Episode III → Add a mod → Add mod pack (.zpk)**, importá **X3_Dogratish_1.0_RC1.zpk** del ZIP que extrajiste en el primer paso. Dejá activa solo mi adaptación 1.0 RC1. Desactivá también cualquier complemento anterior de sincronía.

El asistente funciona localmente en Windows x64 con .NET Framework 4.5 o posterior. Reservá **8,1 GiB** para las copias, además del espacio que necesite Zohar.

## Si ya tenés un perfil compatible

Si venís de una beta, guardá una copia del perfil y las partidas. Extraé el ZIP del mod, cerrá el juego y seguí el paso 5 desde el gestor de ese perfil. Para volver atrás, cerrá el juego y desactivá la adaptación desde **Mods**.

## Si aparece el error -9

Volvé a elegir los discos desde la carpeta que creó el asistente. Si no reconoce los archivos, comprobá que tengas la edición indicada y la traducción aplicada en ambos discos. El asistente lee las ISO de origen, crea copias independientes y comprueba sus huellas SHA-256. Si el destino ya existe, elegí otra carpeta. Conservá los originales.

## Qué comprobé

Probé la nueva interfaz en Windows con archivos de prueba. Comprobé la selección de discos, el rechazo de datos incorrectos, la cancelación y el reintento. Conservé sin cambios el código de conversión y el ZPK de la RC1.

En la revisión anterior comprobé con las ISO reales que el asistente genera las mismas copias que probé dentro del juego con la RC1. Verifiqué el reconocimiento de ambos discos, el inicio de partida, el guardado manual y automático y la carga después de reiniciar. Coincidieron las 64 muestras visuales en 4:3 y 16:9. El motor no registró errores. Los tres avisos de memoria se repitieron en los mismos puntos al desactivar el ZPK.

Probé la selección de disco con partidas preparadas. Me queda probar el cambio natural de disco, completar el recorrido y contrastar los subtítulos con las voces. Hice las pruebas de conversión con las herramientas de consola de Zohar.

[Pruebas y límites del asistente](asistente/README.md) · [Pruebas sin spoilers](documentacion/PRUEBAS.txt) · [Cobertura de la RC1](documentacion/COBERTURA.md) · [Historial](CHANGELOG.md) · [Huellas SHA-256](SHA256SUMS.txt)

## Créditos

Le agradezco a **Jin Kisaragi** por su traducción original y por darme permiso para compartir esta adaptación. Agradezco al equipo de [Project Zohar](https://github.com/OpokXeno/project-zohar) por su trabajo en la versión de PC.

Soy **Dogratish**. Hice la adaptación a Project Zohar con asistencia de inteligencia artificial para las tareas técnicas y de programación. En [Créditos](documentacion/CREDITOS.txt) detallo las herramientas que usé y sus licencias.

Mantengo esta adaptación como un proyecto independiente de Project Zohar.
