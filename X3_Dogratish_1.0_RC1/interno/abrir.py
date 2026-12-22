"""Entrada opcional para quien ejecute ABRIR_GESTOR.cmd manualmente."""
from pathlib import Path
import sys,subprocess
sys.path.insert(0,str(Path(__file__).resolve().parent))
from integrar import dialogos,elegir,exigir,huella,PACKS,ZOHAR,protegido
def gestor():
    from tkinter import messagebox
    root=dialogos()
    app=elegir('Carpeta de Project Zohar 0.3.1 con zohar.exe')
    exe=app/'zohar.exe'
    exigir(huella(exe)==ZOHAR,'ejecutable_distinto')
    perfil=elegir('Elegí Perfil_X3_ES, la carpeta que contiene data')
    exigir(all((perfil/'data/x3'/(name+'.zpk')).is_file() for name in PACKS),'paquete_ausente')
    exigir((perfil/'verificado.json').is_file(),'perfil_no_preparado')
    if messagebox.askokcancel('Perfil de Episode III','Se abrirá Project Zohar con el perfil seleccionado.'):
        root.destroy()
        subprocess.Popen([str(exe),'--data-dir',str(perfil)],cwd=app)
    else:root.destroy()
if __name__=='__main__':sys.exit(protegido(gestor))
