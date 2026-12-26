using System;
using System.IO;
using System.ComponentModel;
using System.Runtime.InteropServices;
using System.Security.Cryptography;
using System.Threading;

namespace Asistente
{
    // Cada operación escribe metadatos, ceros o una copia de bytes de la propia ISO.
    internal sealed class Ajuste
    {
        internal readonly long Destino, Fuente;
        internal readonly int Largo;
        internal readonly byte[] Literal;

        internal Ajuste(long destino, long fuente, int largo)
        {
            Destino = destino;
            Fuente = fuente;
            Largo = largo;
        }

        internal Ajuste(long destino, byte[] literal)
        {
            Destino = destino;
            Literal = literal;
            Largo = literal.Length;
        }

        internal void Aplicar(Stream original, Stream copia)
        {
            byte[] datos = Literal ?? new byte[Largo];
            if (Literal == null && Fuente >= 0)
            {
                original.Position = Fuente;
                int pos = 0;
                while (pos < Largo)
                {
                    int leidos = original.Read(datos, pos, Largo - pos);
                    if (leidos == 0) throw new EndOfStreamException();
                    pos += leidos;
                }
            }
            copia.Position = Destino;
            copia.Write(datos, 0, datos.Length);
        }
    }

    internal sealed class Disco
    {
        internal readonly long Entrada, Salida;
        internal readonly string Antes, Despues;
        internal readonly Ajuste[] Ajustes;
        internal Disco(long entrada, long salida, string antes, string despues, Ajuste[] ajustes)
        {
            Entrada = entrada;
            Salida = salida;
            Antes = antes;
            Despues = despues;
            Ajustes = ajustes;
        }
    }

    internal static class Motor
    {
        [DllImport("kernel32.dll", CharSet = CharSet.Unicode, SetLastError = true)]
        private static extern bool GetDiskFreeSpaceEx(string ruta, out ulong disponible, out ulong total, out ulong libre);
        [DllImport("kernel32.dll", CharSet = CharSet.Unicode, SetLastError = true)]
        private static extern bool CreateDirectory(string ruta, IntPtr seguridad);

        internal static readonly string Carpeta = "Episode " + Datos.Episodio + " - ISO para Zohar";
        internal static readonly long Bytes = Datos.Discos[0].Salida + Datos.Discos[1].Salida;
        internal static string Nombre(int i) { return "Disco " + (i + 1) + " - Zohar.iso"; }

        internal static int Identificar(string ruta)
        {
            var archivo = new FileInfo(ruta);
            if (!archivo.Exists || !archivo.Extension.Equals(".iso", StringComparison.OrdinalIgnoreCase))
                throw new InvalidDataException("Elegí un archivo .iso existente para cada disco.");
            for (int i = 0; i < 2; ++i)
            {
                Disco d = Datos.Discos[i];
                if (archivo.Length == d.Entrada) return i;
                if (archivo.Length == d.Salida)
                    throw new InvalidDataException("Una ISO parece estar preparada. Usá las dos originales de Jin o importá las copias ya verificadas en Zohar.");
            }
            throw new InvalidDataException("El tamaño de una ISO no corresponde a Episode " + Datos.Episodio +
                ". Revisá que tenga aplicada la traducción de Jin para " + Datos.Edicion + ".");
        }

        internal static string[] Ordenar(string uno, string dos)
        {
            int a = Identificar(uno), b = Identificar(dos);
            if (a == b) throw new InvalidDataException("Elegiste dos veces el disco " + (a + 1) + ". Seleccioná uno de cada disco.");
            return a == 0 ? new[] { uno, dos } : new[] { dos, uno };
        }

        private static string CopiarYMedir(Stream lectura, Stream escritura, long longitud,
            Action<long> progreso, CancellationToken cancelar)
        {
            byte[] bloque = new byte[1024 * 1024];
            using (var sha = new SHA256Cng())
            {
                long pos = 0;
                while (pos < longitud)
                {
                    cancelar.ThrowIfCancellationRequested();
                    int leidos = lectura.Read(bloque, 0, (int)Math.Min(bloque.Length, longitud - pos));
                    if (leidos == 0) throw new EndOfStreamException();
                    if (escritura != null) escritura.Write(bloque, 0, leidos);
                    sha.TransformBlock(bloque, 0, leidos, bloque, 0);
                    pos += leidos;
                    progreso(pos);
                }
                if (lectura.ReadByte() != -1) throw new InvalidDataException("El tamaño cambió durante la lectura.");
                sha.TransformFinalBlock(new byte[0], 0, 0);
                return BitConverter.ToString(sha.Hash).Replace("-", "").ToLowerInvariant();
            }
        }

        internal static string Preparar(string uno, string dos, string destino,
            Action<int, string> progreso, CancellationToken cancelar)
        {
            cancelar.ThrowIfCancellationRequested();
            string[] isos = Ordenar(uno, dos);
            if (!Directory.Exists(destino)) throw new InvalidDataException("Elegí una carpeta de destino existente.");
            string raiz = Path.GetFullPath(destino);
            string final = Path.Combine(raiz, Carpeta);
            if (raiz.Length > 178) throw new InvalidDataException("Elegí una ruta de destino más corta.");
            if (Directory.Exists(final) || File.Exists(final))
                throw new InvalidDataException("Ya existe «" + Carpeta + "». Elegí otra carpeta de destino para conservar la anterior.");
            string unidad = Path.GetPathRoot(raiz);
            if (unidad.Length == 3 && new DriveInfo(unidad).DriveFormat.StartsWith("FAT", StringComparison.OrdinalIgnoreCase))
                throw new InvalidDataException("Esta unidad no admite archivos tan grandes. Elegí otra con NTFS o exFAT.");
            ulong disponible, total, libre;
            if (!GetDiskFreeSpaceEx(raiz.TrimEnd('\\') + "\\", out disponible, out total, out libre))
                throw new IOException("No pude comprobar el espacio de destino.", new Win32Exception());
            if (disponible < (ulong)Bytes + 1048576UL)
                throw new InvalidDataException("Falta espacio para las dos copias. Elegí una unidad con " + Datos.Espacio + " libres.");
            string temporal = Path.Combine(raiz, ".preparando-" + Guid.NewGuid().ToString("N"));
            if (!CreateDirectory(temporal, IntPtr.Zero)) throw new IOException("No pude crear la carpeta temporal.", new Win32Exception());
            bool terminado = false;
            string[] creados = new string[2];
            try
            {
                for (int i = 0; i < 2; ++i)
                {
                    cancelar.ThrowIfCancellationRequested();
                    var disco = Datos.Discos[i];
                    string archivo = Path.Combine(temporal, Nombre(i));
                    string texto = "Disco " + (i + 1) + " de 2";
                    int inicio = i * 50;
                    using (var origen = new FileStream(isos[i], FileMode.Open, FileAccess.Read, FileShare.Read, 65536, FileOptions.SequentialScan))
                    using (var copia = new FileStream(archivo, FileMode.CreateNew, FileAccess.ReadWrite, FileShare.None, 65536))
                    {
                        creados[i] = archivo;
                        var firma = CopiarYMedir(origen, copia, disco.Entrada, delegate(long pos) {
                            progreso(inicio + (int)(pos * 25 / disco.Entrada), texto + " · Copiando y comprobando la ISO");
                        }, cancelar);
                        if (firma != disco.Antes)
                            throw new InvalidDataException("El disco " + (i + 1) + " no coincide con la edición de Jin que probé. Revisá la edición y la integridad del parche.");
                        foreach (Ajuste ajuste in disco.Ajustes) ajuste.Aplicar(origen, copia);
                        copia.Flush(true);
                        copia.Position = 0;
                        var resultado = CopiarYMedir(copia, null, disco.Salida, delegate(long pos) {
                            progreso(inicio + 25 + (int)(pos * 25 / disco.Salida), texto + " · Verificando la copia final");
                        }, cancelar);
                        if (resultado != disco.Despues)
                            throw new InvalidDataException("Falló la comprobación de la copia del disco " + (i + 1) + ". Probá con otra unidad.");
                    }
                }
                cancelar.ThrowIfCancellationRequested();
                Directory.Move(temporal, final);
                terminado = true;
                return final;
            }
            finally
            {
                if (!terminado && Directory.Exists(temporal))
                {
                    // Solo se quitan archivos creados por este intento, nunca carpetas recursivamente.
                    if ((File.GetAttributes(temporal) & FileAttributes.ReparsePoint) != 0)
                        throw new IOException("La carpeta temporal cambió. No pude limpiar las copias parciales.");
                    foreach (string archivo in creados)
                        if (archivo != null) File.Delete(archivo);
                    Directory.Delete(temporal, false);
                }
            }
        }

        internal static string Mensaje(Exception e)
        {
            if (e is InvalidDataException) return e.Message;
            if (e is OperationCanceledException) return "Cancelado. Tus ISO siguen intactas.";
            if (e is UnauthorizedAccessException) return "No pude acceder a los archivos. Elegí una carpeta propia con permiso de escritura.";
            if (e is PathTooLongException) return "Elegí una ubicación con una ruta más corta.";
            if (e is IOException) return "Error de lectura o escritura. Comprobá el espacio, los archivos en uso y los permisos. Si quedó una carpeta .preparando, no uses esas copias.";
            return "No pude terminar. Revisá las ISO y la carpeta de destino.";
        }
    }
}
