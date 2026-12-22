# Informe técnico de 1.0 RC1

El lector de Zohar rechaza las dos imágenes parcheadas al encontrar referencias externas a los límites de los grupos originales. El integrador comprueba la edición, prepara un disco por vez en una carpeta temporal, reubica las referencias externas en la copia y verifica los seis paquetes convertidos. Las imágenes permanecen intactas. La preparación requiere el integrador incluso si el mod ya está disponible.

El ZIP contiene el integrador, las fuentes diferenciales de la interfaz y el generador del mod. La herramienta oficial zmod extrae localmente la tabla que coincide con una huella determinada. Se sustituye un dígito de inicio y se comprueba la huella resultante. El texto, los cierres escritos y las otras marcas se conservan. La sustitución del archivo completo es necesaria porque la importación CSV trata los tiempos como contexto. Otro mod que sustituya el mismo archivo podría interferir.

El mod usa el identificador dogratish.x3.es. Se validaron la fuente y el archivo final con zmod y se comparó la extracción efectiva de la RC1 con beta.2. Coincidieron 1.788 archivos de la selección, incluidas las 865 tablas de texto. En una copia del perfil RC1 se montaron los dos discos y se midieron 822 cuadros en Zohar. Coincidieron las 32 muestras de referencia de la corrección. Hubo un aviso y cero errores registrados en esa ejecución.

En beta.2 se comprobaron instalación, reemplazo, reversión y retirada. La prueba dirigida de presentación en 4:3 y 16:9 midió márgenes mínimos de cuatro píxeles horizontales y tres inferiores para la tinta clara. Las muestras no cubren todo el contorno ni todas las pantallas. Una pasada preliminar de beta.2 tuvo tres demoras graves de GPU que no reaparecieron en las quince válidas. La versión beta.1 tuvo pruebas de guardado y carga en perfiles de laboratorio. La partida completa y la transición natural siguen abiertas.

El verificador de instalación contrasta los archivos del ZIP y los datos convertidos con sus listas, y la copia instalada con la huella de la RC1. El nombre visible es 1.0 RC1 y la versión interna es 1.0.0-rc.1.

SHA-256 del mod generado localmente

`a40b7477df0ce1b457cb0c775f001874036e2ca6e95a51c8597beb56731bde3b`

La preparación se ensayó con Python 3.13 x64. Las dependencias de generación se limitan a Python con Tcl/Tk, la edición indicada y las herramientas oficiales de Zohar. Se incluyen el código y los avisos de licencia correspondientes.

Actualicé la descripción que muestra el gestor. La huella del ZPK cambió, pero comprobé que los archivos extraídos coinciden con los de la primera RC1. El verificador reconoce las dos presentaciones. Si ya tenés la RC1 instalada, podés seguir usándola.
