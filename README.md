# Xenosaga Episode III en español para Project Zohar

**Versión 1.0 RC1** · Windows x64 · Project Zohar 0.3.1

[Descargar el ZIP para PC](https://github.com/dogratish/Xenosaga-III-Zohar-ES/releases/download/v1.0-rc1/X3_Dogratish_1.0_RC1.zip) · [Notas de la versión](https://github.com/dogratish/Xenosaga-III-Zohar-ES/releases/tag/v1.0-rc1) · [Guía de instalación](X3_Dogratish_1.0_RC1/INSTALACION.txt)

Preparé esta adaptación para poder jugar Xenosaga Episode III en español en PC con las voces en japonés. Partí de la traducción de Jin Kisaragi para la edición Undub. Recuperé los textos de interfaz que Project Zohar gestiona por separado y corregí el inicio de un subtítulo que apenas llegaba a verse.

En el ZIP incluí las herramientas para generar el mod en tu equipo a partir de tus propios discos. Las ISO originales quedan intactas.

## Requisitos

- Los dos discos de la edición estadounidense en formato ISO, con la traducción española v1.0 de Jin Kisaragi para la edición Undub ya aplicada.
- [Project Zohar 0.3.1 para Windows x64](https://github.com/OpokXeno/project-zohar/releases/tag/0.3.1), con la distribución completa en una carpeta independiente.
- Python 3.10 o posterior de 64 bits con Tcl/Tk. Hice las pruebas con Python 3.13.
- 18 GiB libres para la preparación inicial.

## Instalación

1. Extraé el [ZIP de la RC1](https://github.com/dogratish/Xenosaga-III-Zohar-ES/releases/download/v1.0-rc1/X3_Dogratish_1.0_RC1.zip) en una carpeta nueva y cerrá Zohar.
2. Ejecutá `INTEGRAR.cmd`. Elegí las dos ISO y la carpeta de Zohar 0.3.1. Si empezás desde cero, respondé **No** cuando pregunte si querés reanudar. Esperá la confirmación de los seis paquetes.
3. Ejecutá `CREAR_MOD.cmd`. Seleccioná la misma instalación de Zohar, el perfil `Perfil_X3_ES` que preparaste y una carpeta de salida independiente.
4. Abrí `ABRIR_GESTOR.cmd` con ese perfil. En **Mods → Episode III → Add a mod → Add mod pack (.zpk)** elegí `X3_Dogratish_1.0_RC1.zpk`. Dejá habilitada solo la RC1.

Si ya preparaste los dos discos con mi integrador, podés empezar en el paso 3. En la [guía de instalación](X3_Dogratish_1.0_RC1/INSTALACION.txt) explico cómo reanudar la preparación, actualizar una beta o volver atrás.

## Cómo comprobar que funciona

Con el gestor cerrado, ejecutá `COMPROBAR.cmd` y elegí el mismo perfil `Perfil_X3_ES`. Si aparece **CORRECTO**, el verificador encontró los seis paquetes y la RC1 activa. También preparé una [lista de pruebas sin spoilers](X3_Dogratish_1.0_RC1/PRUEBAS.txt) para que puedas comprobarla mientras jugás.

Podés verificar la descarga con el [SHA-256 del ZIP](SHA256SUMS.txt).

## Estado del proyecto

Conservé los 2.716 textos de subtítulos de la edición de referencia. Verifiqué las 865 tablas de la RC1 frente a la beta.2 y comprobé que las 32 muestras del ajuste de tiempo coincidieran. La prueba dirigida de la RC1 terminó sin errores, con un aviso de reserva de memoria.

Todavía me queda comprobar la sincronización con las voces durante una partida completa, revisar algunos rótulos y verificar el cambio de disco al llegar de forma natural. En Zohar 0.4.0 solo hice pruebas parciales con herramientas de la beta. Para esta RC1 usé 0.3.1.

[Qué probé y qué queda pendiente](X3_Dogratish_1.0_RC1/COBERTURA.md) · [Informe técnico](X3_Dogratish_1.0_RC1/TECNICO.md) · [Historial de cambios](CHANGELOG.md)

## Créditos

Quiero agradecerle a **Jin Kisaragi** por su traducción original al español. Agradezco al equipo de [Project Zohar](https://github.com/OpokXeno/project-zohar) por su trabajo en la versión de PC.

Soy **Dogratish**. Hice la adaptación a Project Zohar con asistencia de inteligencia artificial para las tareas técnicas y de programación. En [Créditos](X3_Dogratish_1.0_RC1/CREDITOS.txt) detallo las herramientas que usé y sus licencias.

Este es un proyecto independiente de Project Zohar. Tengo pendiente la autorización de Jin para compartir esta adaptación.
