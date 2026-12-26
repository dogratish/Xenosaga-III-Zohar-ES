# Asistente para Episode III

Incluí el código fuente para que puedas revisar y compilar la herramienta. En Windows x64, con el compilador de .NET Framework y las bibliotecas de Windows Forms instaladas, ejecutá COMPILAR.cmd desde esta carpeta. La compilación genera Preparar_ISO_Episode_III.exe. El compilador clásico puede producir ejecutables con identificadores diferentes entre compilaciones.

La aplicación trabaja localmente. Lee las ISO de origen sin permiso de escritura, comprueba el SHA-256 mientras copia e introduce los ajustes de estructura únicamente en las copias temporales. Vuelve a leer cada copia completa y la compara con la salida prevista. Publica la carpeta de destino solo cuando ambas pasan la validación. En caso de cancelación o error retira sus archivos temporales. Si se interrumpe el equipo, ignorá las carpetas parciales que empiezan por .preparando-.

En Discos.cs incluí las medidas, las huellas de referencia y las instrucciones de copia. Cada bloque procede del disco de quien usa la herramienta. No incluí imágenes ni archivos extraídos del juego en estas fuentes. Las dos ISO tienen que coincidir exactamente con las de referencia. Otros parches, ediciones, carpetas o imágenes comprimidas quedan fuera de la prueba.

## Imágenes que comprobé

| Disco | SHA-256 de entrada | SHA-256 de salida |
|---|---|---|
| 1 | 05bbfd17430abcbc61c2b017d38e2c1aedeafd28b2ab8764dc25265bea0746bc | 214830412bdf2b108055acf14da991881eb24988ac69e2853e9bd6421b70f9bc |
| 2 | 6b43ad787832d1f5379298d7ba03f779a2619d3be0acb8471e2ce41c8e2ec094 | a485a5de59d8c0d1623f6ef3b774f9b022c9a71b185bfbcffc52caac7c0a14f6 |

Probé el ejecutable con las dos ISO reales en orden inverso. Comparé por separado cada resultado con la huella prevista y comprobé que el conversor oficial identificara los discos. Verifiqué el rechazo de discos repetidos y de un destino ocupado. En la interfaz también ensayé la cancelación, el reintento y el rechazo de datos alterados con archivos de prueba.

Comprobé que el asistente genera las dos copias exactas que probé dentro del juego con la RC1. Verifiqué el reconocimiento de ambos discos, el inicio de partida, el guardado manual y automático y la carga después de reiniciar. Coincidieron las 64 muestras visuales en 4:3 y 16:9. El motor no registró errores. Los tres avisos de memoria se repitieron en los mismos puntos al desactivar el ZPK.

La selección de disco se ensayó con partidas preparadas. Me queda probar el cambio natural de disco, completar el recorrido y contrastar los subtítulos con las voces. Hice las pruebas de conversión con las herramientas de consola de Zohar.

SHA-256 del ejecutable distribuido en el ZIP del asistente

4c771624c272414b9a313803c6f5043ad68eec9b41e0d4cbd0beafd38abcdb5c
