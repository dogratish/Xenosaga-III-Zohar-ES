"""Construye el mod a partir de la edición local verificada. No se conecta a Internet."""
from pathlib import Path
import json,sys,os,tempfile,shutil,subprocess,hashlib
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from integrar import CFG,PACKS,ZOHAR,SEL,dialogos,elegir,protegido,exigir,huella,seleccionar_zohar,MENSAJES
MOD='X3_Dogratish_1.0_RC1.zpk'
FIRMA='468b4b8072c1dfc2a959cc1de8d8bf5cd92c54b458c4abb7d2d2cfebd0bbe5e5'
BASE='35351d050d1431d87592547f2dbd0b632da24ae3a3f674b97db6c260434aa0c2'
FINAL='50269a87ffe5f331bbf75a38bc23ee82ea329a7b69c0258147a6c4e4911555e2'
MENSAJES.update(perfil='Elegí la raíz del perfil creado con INTEGRAR, la carpeta que contiene data.',
    tabla='La edición o la tabla de tiempos difiere. Revisá las ISO y usá el perfil preparado con esta herramienta.',
    comprobacion='Falló la comprobación. Conservá la instalación anterior y revisá las versiones.',
    existente='Hay un archivo diferente en el destino. Elegí otra carpeta.',
    salida='Elegí una carpeta de salida fuera del perfil y de la instalación de Zohar.',
    archivos='Faltan archivos o fueron modificados. Volvé a extraer el ZIP completo en otra carpeta.')
def revisar_entrega():
    raiz=HERE.parent
    for l in (raiz/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines():
        h,n=l.split('  ',1)
        p=raiz/n
        exigir(p.resolve().is_relative_to(raiz) and p.is_file() and huella(p)==h,'archivos')
def ajustar(datos):
    exigir(hashlib.sha256(datos).hexdigest()==BASE and datos.count(b'00:25:17')==1,'tabla')
    salida=datos.replace(b'00:25:17',b'00:24:17')
    exigir(hashlib.sha256(salida).hexdigest()==FINAL,'tabla')
    return salida
def crear(app,perfil,destino,completo=True):
    app=app.resolve();perfil=perfil.resolve();destino=destino.resolve()
    exigir(not any(destino.is_relative_to(p) for p in (app,perfil)) and destino.is_dir(),'salida')
    exigir(huella(app/'zohar.exe')==ZOHAR,'ejecutable_distinto')
    listado=perfil/'verificado.json'
    exigir(listado.is_file(),'perfil')
    info=json.loads(listado.read_text(encoding='utf8'))
    packs=perfil/'data/x3'
    exigir(info.get('seleccion')==SEL and all((packs/(k+'.zpk')).is_file() for k in PACKS),'perfil')
    out=destino/MOD
    exigir(not out.is_symlink() and (not out.exists() or (out.is_file() and huella(out)==FIRMA)),'existente')
    if completo:
        for i,k in enumerate(PACKS,1):
            print('Comprobando datos locales',i,'de 6',flush=True)
            exigir(huella(packs/(k+'.zpk'))==info['paquetes'][k],'comprobacion')
    with tempfile.TemporaryDirectory(dir=destino,prefix='Preparando_') as tmp:
        t=Path(tmp)
        z=seleccionar_zohar(app,CFG,t)
        (t/'mods').mkdir()
        def mod(op,*args):
            exigir(op in ['extract','check','pack'],'comprobacion')
            cmd=[z/'zmod.exe',op,'--game','x3','--data-dir',t/'datos','--mods-folder',t/'mods',
                 '--pack',packs/'main.zpk','--project-pack',z/'x3.project.zpk',*args]
            ret=subprocess.run(cmd,cwd=z,stdin=subprocess.DEVNULL,capture_output=True,creationflags=subprocess.CREATE_NO_WINDOW)
            b=(ret.stdout+ret.stderr).lower()
            exigir(ret.returncode==0 and b'error:' not in b and b'warning:' not in b and
                   (op!='check' or b'0 errors, 0 conflicts' in b),'comprobacion')
        print('Comprobando la edición y preparando el mod...',flush=True)
        mod('extract','--quiet','--raw',t/'lectura','evt/us/*.txt')
        origen=t/'lectura/files'
        opciones=[p for p in origen.rglob('*.txt') if huella(p)==BASE]
        exigir(len(opciones)==1,'tabla')
        p=opciones[0]
        src=t/'fuente'
        for n in ('mod.toml','text/menus.csv','text/puzzle.csv'):
            q=src/n
            q.parent.mkdir(exist_ok=True,parents=True)
            shutil.copyfile(HERE/'fuente'/n,q)
        r=src/'files'/p.relative_to(origen)
        r.parent.mkdir(parents=True)
        r.write_bytes(ajustar(p.read_bytes()))
        mod('check',src)
        mod('pack',src,t/MOD)
        mod('check',t/MOD)
        h=huella(t/MOD)
        exigir(h==FIRMA,'comprobacion')
        if not out.exists():(t/MOD).rename(out)
        exigir(huella(out)==h,'comprobacion')
    print('RC1 comprobada. Archivo en el destino elegido',MOD,flush=True)
    return out
def main():
    revisar_entrega()
    root=dialogos()
    app=elegir('Carpeta oficial de Zohar 0.3.1 para Windows x64')
    perfil=elegir('Perfil_X3_ES que contiene data y verificado.json')
    destino=elegir('Destino para el mod, fuera de la instalación y del perfil')
    root.destroy()
    crear(app,perfil,destino)
if __name__=='__main__':sys.exit(protegido(main))
