using System;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Drawing.Text;
using System.IO;
using System.Windows.Forms;

namespace Asistente
{
    // La imagen queda en el ejecutable. Se encuadra sin deformarla al dibujar la ventana.
    internal sealed class Portada : Control
    {
        private readonly Image fondo;
        private readonly Stream recurso;

        internal Portada()
        {
            DoubleBuffered = true;
            ResizeRedraw = true;
            TabStop = false;
            AccessibleName = "Xenosaga Episode " + Datos.Episodio;
            recurso = typeof(Portada).Assembly.GetManifestResourceStream("Fondo.jpg");
            fondo = Image.FromStream(recurso);
        }

        protected override void Dispose(bool disposing)
        {
            if (disposing) { fondo.Dispose(); recurso.Dispose(); }
            base.Dispose(disposing);
        }

        private static void Centrar(Graphics g, string texto, Font fuente, float y, float espacio)
        {
            using (var formato = (StringFormat)StringFormat.GenericTypographic.Clone())
            {
                formato.FormatFlags |= StringFormatFlags.MeasureTrailingSpaces;
                float ancho = (texto.Length - 1) * espacio;
                float[] medidas = new float[texto.Length];
                for (int i = 0; i < texto.Length; i++)
                {
                    medidas[i] = g.MeasureString(texto[i].ToString(), fuente, 200, formato).Width;
                    ancho += medidas[i];
                }
                float x = (416 - ancho) / 2;
                for (int i = 0; i < texto.Length; i++)
                {
                    g.DrawString(texto[i].ToString(), fuente, Brushes.White, x, y, formato);
                    x += medidas[i] + espacio;
                }
            }
        }

        protected override void OnPaint(PaintEventArgs e)
        {
            Graphics g = e.Graphics;
            g.ScaleTransform(Width / 416f, Height / 604f);
            g.InterpolationMode = InterpolationMode.HighQualityBicubic;
            g.SmoothingMode = SmoothingMode.AntiAlias;
            g.TextRenderingHint = TextRenderingHint.AntiAliasGridFit;
            float ancho = fondo.Width * 606f / fondo.Height;
            bool segundo = Datos.Episodio.Equals("II");
            float x = segundo ? -7f : 208f - ancho * 0.505f;
            g.DrawImage(fondo, x, -1, ancho, 606);
            Color baseTinta = segundo ? Color.FromArgb(8,25,54) : Color.FromArgb(17,13,52);
            using (var sombra = new LinearGradientBrush(new Rectangle(0,314,416,292),
                Color.FromArgb(0,baseTinta), Color.FromArgb(249,baseTinta), 90f))
            {
                sombra.Blend = new Blend { Positions = new[] {0f, .23f, .6f, .82f, 1f},
                    Factors = new[] {0f, .10f, .78f, .94f, 1f} };
                g.FillRectangle(sombra,0,315,416,289);
            }
            using (var titulo = new Font("Times New Roman",40,FontStyle.Regular,GraphicsUnit.Pixel))
            using (var ep = new Font("Segoe UI",13,FontStyle.Bold,GraphicsUnit.Pixel))
            using (var linea = new Pen(Color.FromArgb(178,210,228,255),1))
            {
                Centrar(g,"XENOSAGA",titulo,475,7);
                Centrar(g,"EPISODE " + Datos.Episodio,ep,533,4);
                g.DrawLine(linea, 59,542,123,542);
                g.DrawLine(linea,293,542,357,542);
            }
        }
    }

    internal sealed class BotonPlano : Button
    {
        internal bool Principal;
        internal Color Acento;
        private bool encima;
        protected override void OnMouseEnter(EventArgs e) { encima=true; Invalidate(); base.OnMouseEnter(e); }
        protected override void OnMouseLeave(EventArgs e) { encima=false; Invalidate(); base.OnMouseLeave(e); }

        internal static GraphicsPath Marco(RectangleF r, float radio)
        {
            float d = radio * 2;
            var p = new GraphicsPath();
            p.AddArc(r.Left,r.Top,d,d,180,90);
            p.AddArc(r.Right-d,r.Top,d,d,270,90);
            p.AddArc(r.Right-d,r.Bottom-d,d,d,0,90);
            p.AddArc(r.Left,r.Bottom-d,d,d,90,90);
            p.CloseFigure();
            return p;
        }

        protected override void OnPaint(PaintEventArgs e)
        {
            var g=e.Graphics;
            g.Clear(BackColor);
            g.SmoothingMode=SmoothingMode.AntiAlias;
            Color relleno = Principal ? (Enabled ? (encima ? ControlPaint.Dark(Acento,.12f) : Acento)
                : Color.FromArgb(223,229,240)) : (encima && Enabled ? Color.FromArgb(231,237,252) : Color.White);
            Color borde = Principal ? relleno : (encima && Enabled ? Acento : Color.FromArgb(190,201,220));
            Color texto = Enabled ? (Principal ? Color.White : Acento) : Color.FromArgb(89,105,132);
            using (var forma=Marco(new RectangleF(.5f,.5f,Width-1.2f,Height-1.2f),Height*.17f))
            using (var brocha=new SolidBrush(relleno))
            using (var linea=new Pen(borde))
            {
                g.FillPath(brocha,forma);
                g.DrawPath(linea,forma);
            }
            TextRenderer.DrawText(g,Text,Font,ClientRectangle,texto,TextFormatFlags.HorizontalCenter |
                TextFormatFlags.VerticalCenter | TextFormatFlags.SingleLine | TextFormatFlags.NoPrefix);
            if (Focused && ShowFocusCues) ControlPaint.DrawFocusRectangle(g,Rectangle.Inflate(ClientRectangle,-5,-5),texto,relleno);
        }
    }

    internal sealed class Entrada : Panel
    {
        private readonly bool carpeta;
        private readonly TextBox campo;
        private readonly Label pista;

        internal Entrada(bool esCarpeta, TextBox texto, Action elegir)
        {
            carpeta=esCarpeta;
            campo=texto;
            DoubleBuffered=true;
            ResizeRedraw=true;
            BackColor=Color.White;
            campo.BorderStyle=BorderStyle.None;
            campo.BackColor=Color.White;
            pista=new Label { Text=carpeta ? "Dónde guardar las copias" : "Seleccioná un archivo .iso",
                ForeColor=Color.FromArgb(91,106,132), AutoSize=false, Font=texto.Font,
                TextAlign=ContentAlignment.MiddleLeft, Cursor=Cursors.Hand };
            Controls.Add(campo);
            Controls.Add(pista);
            pista.BringToFront();
            pista.Click+=delegate { elegir(); };
            Click+=delegate { elegir(); };
            campo.TextChanged+=delegate {
                campo.Visible=campo.TextLength>0;
                pista.Visible=campo.TextLength==0;
                campo.TabStop=campo.TextLength>0;
                campo.SelectionStart=campo.TextLength;
                campo.ScrollToCaret();
                Invalidate();
            };
            campo.Visible=false;
            campo.TabStop=false;
        }

        protected override void OnResize(EventArgs e)
        {
            base.OnResize(e);
            if (campo==null || pista==null) return;
            int x=Height;
            campo.SetBounds(x,(Height-campo.PreferredHeight)/2,Math.Max(1,Width-x-8),campo.PreferredHeight);
            pista.SetBounds(x-3,2,Math.Max(1,Width-x),Height-4);
        }

        protected override void OnPaint(PaintEventArgs e)
        {
            base.OnPaint(e);
            Graphics g=e.Graphics;
            g.SmoothingMode=SmoothingMode.AntiAlias;
            using(var contorno=BotonPlano.Marco(new RectangleF(.5f,.5f,Width-1.2f,Height-1.2f),Height*.17f))
            using(var trazo=new Pen(Color.FromArgb(203,212,228)))
                g.DrawPath(trazo,contorno);
            g.ScaleTransform(Height/40f,Height/40f);
            using(var lapiz=new Pen(Color.FromArgb(90,111,155),1.45f))
            {
                lapiz.LineJoin=LineJoin.Round;
                if (carpeta)
                    g.DrawPolygon(lapiz,new PointF[]{new PointF(12,13),new PointF(18,13),new PointF(21,16),
                        new PointF(29,16),new PointF(29,26),new PointF(12,26)});
                else { g.DrawEllipse(lapiz,12,12,16,16); g.DrawEllipse(lapiz,18,18,4,4); }
            }
        }
    }

    internal sealed class Progreso : ProgressBar
    {
        internal Color Acento;

        internal Progreso()
        {
            SetStyle(ControlStyles.UserPaint | ControlStyles.OptimizedDoubleBuffer |
                ControlStyles.AllPaintingInWmPaint, true);
        }

        public new int Value
        {
            get { return base.Value; }
            set { base.Value = value; Invalidate(); }
        }

        protected override void OnPaint(PaintEventArgs e)
        {
            var g = e.Graphics;
            g.Clear(Color.White);
            g.SmoothingMode = SmoothingMode.AntiAlias;
            using (var pista = BotonPlano.Marco(new RectangleF(0, 1, Width, Height-2), (Height-2)/2f))
            using (var gris = new SolidBrush(Color.FromArgb(226,232,243)))
            using (var activo = new SolidBrush(Acento))
            {
                g.FillPath(gris, pista);
                if (Value > 0)
                {
                    g.SetClip(new Rectangle(0, 0, Width * Value / Maximum, Height));
                    g.FillPath(activo, pista);
                }
            }
        }
    }
}
