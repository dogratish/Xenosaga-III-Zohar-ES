using System;
using System.Drawing;
using System.Threading;
using System.Threading.Tasks;
using System.Windows.Forms;
using System.IO;
using System.Reflection;

[assembly: AssemblyTitle("Preparar ISO para Project Zohar")]
[assembly: AssemblyCompany("Dogratish")]
[assembly: AssemblyVersion("1.0.1.2")]
[assembly: AssemblyInformationalVersion("1.0 RC1.2")]

namespace Asistente
{
    internal static class Programa
    {
        [STAThread]
        private static int Main(string[] args)
        {
            if (args.Length != 0)
            {
                if (args.Length != 4 || args[0] != "--preparar") return 2;
                try
                {
                    Motor.Preparar(args[1], args[2], args[3], delegate { }, CancellationToken.None);
                    return 0;
                }
                catch (InvalidDataException) { return 3; }
                catch (Exception) { return 4; }
            }
            Application.EnableVisualStyles();
            Application.SetCompatibleTextRenderingDefault(false);
            Application.Run(new Ventana());
            return 0;
        }
    }

    internal sealed class Ventana : Form
    {
        private static readonly Color Tinta = Color.FromArgb(23, 37, 68);
        private static readonly Color Azul = Datos.Episodio.Equals("II") ? Color.FromArgb(30, 82, 166) : Color.FromArgb(82, 66, 167);
        private static readonly Color Gris = Color.FromArgb(73, 89, 115);
        private readonly TextBox[] rutas = new TextBox[3];
        private readonly Button[] elegir = new Button[3];
        private readonly Button preparar, secundario;
        private readonly Label aviso, cifra;
        private readonly Progreso barra;
        private CancellationTokenSource cancelacion;
        private string resultado;

        private Label Texto(string s, int x, int y, int w, int h, float tam, Color c, bool negrita)
        {
            var l = new Label {Text = s, ForeColor = c, Bounds = new Rectangle(x,y,w,h),
                Font = new Font("Segoe UI", tam, negrita ? FontStyle.Bold : FontStyle.Regular),
                TextAlign = ContentAlignment.MiddleLeft, UseMnemonic = false};
            Controls.Add(l);
            return l;
        }

        private Button Boton(string s, int x, int y, int w, bool principal)
        {
            var b = new BotonPlano {Text = s, Bounds = new Rectangle(x,y,w,y>500 ? 44 : 40),
                Principal = principal, Acento = Azul, FlatStyle = FlatStyle.Flat, BackColor = Color.White,
                Cursor = Cursors.Hand, Font = new Font("Segoe UI",10,FontStyle.Bold)};
            Controls.Add(b);
            return b;
        }

        internal Ventana()
        {
            SuspendLayout();
            Font = new Font("Segoe UI", 10);
            AutoScaleDimensions = new SizeF(96F,96F);
            AutoScaleMode = AutoScaleMode.Dpi;
            ClientSize = new Size(948,604);
            BackColor = Color.White;
            ForeColor = Tinta;
            FormBorderStyle = FormBorderStyle.FixedSingle;
            StartPosition = FormStartPosition.CenterScreen;
            MaximizeBox = false;
            Text = "Episode " + Datos.Episodio + " en español · Dogratish · 1.0 RC1.2";
            Icon = Icon.ExtractAssociatedIcon(typeof(Ventana).Assembly.Location);
            Controls.Add(new Portada { Bounds = new Rectangle(0,0,416,604) });
            Texto("PROJECT  ZOHAR",448,22,225,22,9.5f,Azul,true);
            var id = Texto("EPISODE " + Datos.Episodio,699,22,216,22,9.5f,Azul,true);
            id.TextAlign = ContentAlignment.MiddleRight;
            Texto("Prepará tus dos ISO",445,46,467,49,23,Tinta,true);
            Texto("Usá los discos de EE. UU. con la traducción de Jin v1.0\npara " + Datos.Edicion +
                ". Los originales quedan intactos.",448,96,468,46,10.5f,Gris,false);
            for (int i = 0; i < 3; ++i)
            {
                int fila = i, y = 156 + i * 78;
                string titulo = i == 2 ? "Carpeta de destino" : (i == 0 ? "Primera ISO" : "Segunda ISO");
                Texto(titulo,448,y,444,21,10,Tinta,true);
                rutas[i] = new TextBox { AccessibleName = titulo, ReadOnly = true, ForeColor = Tinta,
                    Font = new Font("Segoe UI",10)};
                var entrada = new Entrada(i == 2, rutas[i], delegate {
                    if (elegir[fila].Enabled) Elegir(fila);
                });
                entrada.Bounds = new Rectangle(451,y+26,339,40);
                Controls.Add(entrada);
                elegir[i] = Boton(i == 2 ? "Examinar…" : "Elegir ISO…",800,y+26,114,false);
                elegir[i].AccessibleName = "Elegir " + titulo;
                elegir[i].Click += delegate { Elegir(fila); };
            }
            Texto("Reservá " + Datos.Espacio + " libres para las copias y espacio adicional para Zohar.",
                448,385,468,40,9.5f,Gris,false);
            barra = new Progreso {Bounds = new Rectangle(451,443,402,9), Acento = Azul};
            Controls.Add(barra);
            cifra = Texto("0 %",855,434,62,26,10,Azul,true);
            cifra.TextAlign = ContentAlignment.MiddleRight;
            aviso = Texto("",448,460,469,72,10,Gris,false);
            secundario = Boton("Cerrar",451,535,132,false);
            preparar = Boton("Preparar copias",593,535,321,true);
            preparar.Click += delegate { if (resultado == null) Iniciar(); else MostrarCarpeta(); };
            secundario.Click += delegate { if (cancelacion == null) Close(); else Cancelar(); };
            FormClosing += delegate(object sender, FormClosingEventArgs e)
            {
                if (cancelacion != null) { e.Cancel = true; Cancelar(); }
            };
            AcceptButton = preparar;
            CancelButton = secundario;
            Actualizar();
            ResumeLayout(false);
        }

        private void Elegir(int fila)
        {
            if (fila == 2)
            {
                using (var dialogo = new FolderBrowserDialog {Description = "Elegí dónde crear la carpeta de copias"})
                {
                    if (dialogo.ShowDialog(this) != DialogResult.OK) return;
                    rutas[2].Text = dialogo.SelectedPath;
                }
            }
            else
            {
                using (var dialogo = new OpenFileDialog {Title = "Elegí una o ambas ISO de Episode " + Datos.Episodio,
                    Filter = "Imágenes ISO (*.iso)|*.iso", Multiselect = true, RestoreDirectory = true})
                {
                    if (dialogo.ShowDialog(this) != DialogResult.OK) return;
                    if (dialogo.FileNames.Length > 2) { Error("Elegí solo dos archivos."); return; }
                    if (dialogo.FileNames.Length == 2)
                    {
                        rutas[0].Text = dialogo.FileNames[0];
                        rutas[1].Text = dialogo.FileNames[1];
                    }
                    else rutas[fila].Text = dialogo.FileName;
                }
            }
            Actualizar();
        }

        private void Error(string s) { aviso.Text = s; aviso.ForeColor = Color.FromArgb(163,43,50); }
        private void Actualizar()
        {
            preparar.Enabled = false;
            aviso.ForeColor = Gris;
            aviso.Text = "Podés seleccionar ambas ISO juntas, en cualquier orden.";
            if (rutas[0].TextLength == 0 || rutas[1].TextLength == 0) return;
            try { Motor.Ordenar(rutas[0].Text, rutas[1].Text); }
            catch (Exception e) { Error(Motor.Mensaje(e)); return; }
            if (rutas[2].TextLength == 0) { aviso.Text = "Elegí dónde guardar las copias."; return; }
            aviso.Text = "Voy a crear la carpeta «" + Motor.Carpeta + "» en el destino elegido y verificar las dos copias.";
            preparar.Enabled = true;
        }

        private void Cancelar()
        {
            cancelacion.Cancel();
            secundario.Enabled = false;
            aviso.Text = "Cancelando y retirando las copias parciales…";
        }

        private async void Iniciar()
        {
            if (cancelacion != null) return;
            string uno = rutas[0].Text, dos = rutas[1].Text, destino = rutas[2].Text;
            cancelacion = new CancellationTokenSource();
            CancellationToken token = cancelacion.Token;
            foreach (Button b in elegir) b.Enabled = false;
            preparar.Enabled = false;
            secundario.Text = "Cancelar";
            aviso.ForeColor = Gris;
            aviso.Text = "Comprobando el destino…";
            barra.Value = 0;
            cifra.Text = "0 %";
            int ultimo = -1;
            try
            {
                resultado = await Task.Run(delegate {
                    return Motor.Preparar(uno, dos, destino, delegate(int pc, string mensaje) {
                        if (ultimo == pc) return;
                        ultimo = pc;
                        BeginInvoke((Action)delegate {
                            if (token.IsCancellationRequested || cancelacion == null || cancelacion.Token != token) return;
                            barra.Value = pc;
                            cifra.Text = pc + " %";
                            aviso.Text = mensaje;
                        });
                    }, token);
                });
                barra.Value = 100;
                cifra.Text = "100 %";
                aviso.ForeColor = Color.FromArgb(12,108,82);
                aviso.Text = "Copias verificadas. Convertí los dos discos en Zohar.\nDespués, importá " + Datos.Mod + " desde Mods.";
                preparar.Text = "Abrir carpeta";
            }
            catch (Exception e)
            {
                barra.Value = 0;
                cifra.Text = "0 %";
                Error(Motor.Mensaje(e));
            }
            finally
            {
                cancelacion.Dispose();
                cancelacion = null;
                foreach (Button b in elegir) b.Enabled = resultado == null;
                preparar.Enabled = true;
                secundario.Text = "Cerrar";
                secundario.Enabled = true;
            }
        }

        private void MostrarCarpeta()
        {
            try
            {
                if (!Directory.Exists(resultado)) throw new DirectoryNotFoundException();
                System.Diagnostics.Process.Start(Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.Windows), "explorer.exe"), "\"" + resultado + "\"");
            }
            catch (Exception) { Error("Buscá la carpeta «" + Motor.Carpeta + "» dentro del destino que elegiste."); }
        }
    }
}
