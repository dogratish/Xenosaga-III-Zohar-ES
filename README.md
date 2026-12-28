# Xenosaga Episode III en español para Project Zohar

[**Descargar el mod y el LEEME**](https://github.com/dogratish/Xenosaga-III-Zohar-ES/releases/download/v1.0-rc1.2/Xenosaga_III_Zohar_ES_v1.0-RC1.2_Mod.zip) · Paquete **1.0 RC1.2** · Mod **1.0 RC1**

Con la autorización de **Jin Kisaragi**, publico mi adaptación de su traducción al español de **Xenosaga Episode III** para Project Zohar.

Conservé las voces en japonés de la edición Undub. Recuperé los textos de interfaz que Project Zohar gestiona por separado y corregí el inicio de un subtítulo que apenas llegaba a verse.

## Instalación directa

Gracias a la [corrección de Project Zohar](https://github.com/OpokXeno/project-zohar/commit/28438d8c6c5e4eb69b954345a12c6db7af0b6704), te recomiendo **probar primero sin el asistente**. La corrección de Project Zohar también abarca Episode III. Todavía no probé la conversión directa con las dos ISO de Jin de este episodio.

Necesitás las dos ISO de la edición estadounidense **Undub**, ambas con la **traducción al español v1.0 de Jin Kisaragi** ya aplicada. El mod agrega los textos y ajustes específicos del port.

1. Abrí la [última versión de Project Zohar](https://github.com/OpokXeno/project-zohar/releases/latest), elegí **Episode III** y convertí directamente las dos ISO traducidas. Si ya las convertiste, usá ese mismo perfil y pasá al paso 2.
2. Descargá y extraé el [ZIP del mod](https://github.com/dogratish/Xenosaga-III-Zohar-ES/releases/download/v1.0-rc1.2/Xenosaga_III_Zohar_ES_v1.0-RC1.2_Mod.zip). Dejá el archivo `.zpk` tal como está.
3. Con el juego cerrado, entrá en **Mods → Episode III → Add a mod → Add mod pack (.zpk)** e importá `X3_Dogratish_1.0_RC1.zpk`.
4. Activá mi adaptación **1.0 RC1** y desactivá las versiones anteriores. Desactivá también cualquier complemento anterior de sincronía. Iniciá el juego desde ese perfil.

**Si ya jugás con la RC1, no hace falta reinstalar el mod ni volver a convertir los discos.** Si venís de una beta, guardá una copia del perfil y de las partidas antes de actualizar. Para volver atrás, cerrá el juego y desactivá mi adaptación en **Mods**.

## Asistente opcional para el error -9

Primero actualizá Zohar y revisá que los dos discos sean de la edición indicada y tengan aplicado el parche de Jin. Si seguís viendo el error `-9` o usás una versión anterior que rechaza las ISO, dejé el [asistente opcional para Windows x64](https://github.com/dogratish/Xenosaga-III-Zohar-ES/releases/download/v1.0-rc1.2/Xenosaga_III_Zohar_ES_v1.0-RC1.2_Asistente.zip). Ese ZIP incluye el mismo mod.

1. Extraé el ZIP del asistente. Ejecutá `Preparar_ISO_Episode_III.exe` y elegí las dos ISO traducidas.
2. Seleccioná una carpeta nueva y pulsá **Preparar copias**. Cuando aparezca **Copias verificadas**, pulsá **Abrir carpeta**.
3. En Zohar, convertí **Disco 1 - Zohar.iso** y **Disco 2 - Zohar.iso** de esa carpeta. Seguí desde el paso 3 de la instalación con el `.zpk` incluido.

El asistente conserva los originales. Requiere .NET Framework 4.5 o posterior y **8,1 GiB** libres para las copias, además del espacio que necesite Zohar.

## Pruebas anteriores con el asistente

En mis pruebas anteriores con las copias del asistente y el mod activo, comprobé el inicio de partida, el guardado manual y automático y la carga después de reiniciar. Coincidieron las 64 muestras visuales en 4:3 y 16:9. Los tres avisos de memoria también aparecieron con el mod desactivado.

Probé la selección de disco con partidas preparadas. Me queda comprobar el cambio natural de disco, completar el recorrido y contrastar los subtítulos con las voces.

[Pruebas y límites del asistente](asistente/README.md) · [Pruebas sin spoilers](documentacion/PRUEBAS.txt) · [Cobertura de la RC1](documentacion/COBERTURA.md) · [Historial](CHANGELOG.md) · [Huellas SHA-256](SHA256SUMS.txt)

## Créditos

Le agradezco a **Jin Kisaragi** por su traducción original y por darme permiso para compartir esta adaptación. Agradezco al equipo de [Project Zohar](https://github.com/OpokXeno/project-zohar) por su trabajo en la versión de PC.

Soy **Dogratish**. Hice la adaptación a Project Zohar con asistencia de inteligencia artificial para las tareas técnicas y de programación. En [Créditos](documentacion/CREDITOS.txt) detallo las herramientas que usé y sus licencias.

Mantengo esta adaptación como un proyecto independiente de Project Zohar.
