# Asistente opcional para Episode III

Te recomiendo probar primero la [instalación directa](../README.md#instalación-directa). Conservé el asistente para quienes todavía encuentren el error -9 al convertir las ISO traducidas.

Preparé este asistente para mi adaptación de la traducción de Jin Kisaragi, que publico con su autorización.

Incluí el código fuente para que puedas revisar y compilar la herramienta. En Windows x64, con el compilador de .NET Framework y las bibliotecas de Windows Forms instaladas, ejecutá COMPILAR.cmd desde esta carpeta. Dejá Fondo.jpg y Aplicacion.ico junto a los archivos de código. La compilación incorpora ambos recursos y genera Preparar_ISO_Episode_III.exe. El compilador clásico puede producir ejecutables con identificadores diferentes entre compilaciones.

La aplicación trabaja localmente. Lee las ISO de origen sin permiso de escritura, comprueba el SHA-256 mientras copia e introduce los ajustes de estructura únicamente en las copias temporales. Vuelve a leer cada copia completa y la compara con la salida prevista. Publica la carpeta de destino solo cuando ambas pasan la validación. En caso de cancelación o error retira sus archivos temporales. Si se interrumpe el equipo, ignorá las carpetas parciales que empiezan por .preparando-.

En Discos.cs incluí las medidas, las huellas de referencia y las instrucciones de copia. Cada bloque procede del disco de quien usa la herramienta. No incluí imágenes ni archivos extraídos del juego en estas fuentes. Las dos ISO tienen que coincidir exactamente con las de referencia. Otros parches, ediciones, carpetas o imágenes comprimidas quedan fuera de la prueba.

## Imágenes que comprobé

| Disco | SHA-256 de entrada | SHA-256 de salida |
|---|---|---|
| 1 | 05bbfd17430abcbc61c2b017d38e2c1aedeafd28b2ab8764dc25265bea0746bc | 214830412bdf2b108055acf14da991881eb24988ac69e2853e9bd6421b70f9bc |
| 2 | 6b43ad787832d1f5379298d7ba03f779a2619d3be0acb8471e2ce41c8e2ec094 | a485a5de59d8c0d1623f6ef3b774f9b022c9a71b185bfbcffc52caac7c0a14f6 |

## Pruebas de la interfaz y la conversión

Probé la nueva interfaz en Windows con archivos de prueba. Comprobé la selección de discos, el rechazo de datos incorrectos, la cancelación y el reintento. Conservé sin cambios el código de conversión y el ZPK de la RC1.

En la revisión anterior comprobé con las ISO reales que el asistente genera las mismas copias que probé dentro del juego con la RC1. Verifiqué el reconocimiento de ambos discos, el inicio de partida, el guardado manual y automático y la carga después de reiniciar. Coincidieron las 64 muestras visuales en 4:3 y 16:9. El motor no registró errores. Los tres avisos de memoria se repitieron en los mismos puntos al desactivar el ZPK.

Probé la selección de disco con partidas preparadas. Me queda probar el cambio natural de disco, completar el recorrido y contrastar los subtítulos con las voces. Hice las pruebas de conversión con las herramientas de consola de Zohar.

SHA-256 del ejecutable distribuido en el ZIP del asistente

a356306e2e90652aef6417e80037f74e98175d2a2cb3f75902599b21c1f116c0
