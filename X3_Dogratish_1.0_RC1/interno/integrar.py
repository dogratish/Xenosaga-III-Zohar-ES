"""Integración de Episode III de Dogratish. Python 3.10+ para Windows, solo biblioteca estándar."""
from pathlib import Path
import sys, json, tempfile, shutil, os, argparse, subprocess
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from discos import Disco,identificar,exigir,Problema,huella,huella_conjunto,FIJOS,M
from conversion import preparar,seleccionar_zohar,herramienta
CFG=json.loads((HERE/'referencia.json').read_text(encoding='utf8'))
ZOHAR='59cb333f99defceba0e293aecaaFA0B1F0FB1B8E41635147B30274E84DC418A8'.lower()
PACKS=('main','disc1','disc2','render','render1','render2')
TARGET='Perfil_X3_ES'
SEL='b009088243a83e467088290e105639b1be76875b1f2a99b777bb795d888f6462'

def identificar_par(iso):
    exigir(len(iso)==2 and not iso[0].samefile(iso[1]),'dos_imagenes')
    ds=[];seleccion={}
    for n,p in enumerate(sorted(iso,key=lambda p:p.stat().st_size),1):
        ref=CFG['discos'][n-1]
        rep={}
        spans=identificar(p,n,ref,rep)
        exigir(spans and rep['edicion']=='jin_1.0_undub','edicion_incorrecta')
        d=Disco(p,n,spans,ref['base']['bytes'],rep)
        exigir([len(g.ext) for g in d.grupos.values()]==[5,1],'indices_distintos')
        for g in d.grupos.values():
            for k,h in g.huellas.items():exigir(seleccion.setdefault(k,h)==h,'recursos_distintos')
        ds.append(d)
    exigir(ds[0].grupos[0].huellas==ds[1].grupos[0].huellas and not set(FIJOS)-seleccion.keys()
           and huella_conjunto(seleccion)==SEL,'recursos_distintos')
    return ds

def verificar(z,packs,names):
    firmas={}
    for name in names:
        p=packs/(name+'.zpk')
        exigir(p.is_file() and not p.is_symlink(),'paquete_ausente')
        exigir(herramienta(z,'zconv','verify',p)==0,'paquete_invalido')
        firmas[name]=huella(p)
        print('Paquete verificado',len(firmas),'de',len(names),flush=True)
    return firmas

def checkpoint(p,values):
    t=p.with_suffix('.tmp')
    with t.open('x',encoding='utf8') as f:json.dump(values,f,indent=2)
    t.replace(p)
def nuevo(base):
    exigir(base.is_dir(),'destino')
    exigir(not (base/TARGET).exists(),'perfil_existente')
    folder=Path(tempfile.mkdtemp(prefix='X3_pendiente_',dir=base))
    (folder/'data/x3').mkdir(parents=True)
    return folder

def validar_reanudacion(folder):
    exigir(folder.name.startswith('X3_pendiente_') and not (folder.parent/TARGET).exists(),'destino')
    packs=folder/'data/x3'
    exigir(set(x.name for x in folder.iterdir())=={'data','paso.json'} and
           [x.name for x in (folder/'data').iterdir()]==['x3'],'carpeta_alterada')
    for p in [folder,*folder.rglob('*')]:
        exigir(not (getattr(p.lstat(),'st_file_attributes',0)&1024),'enlace')
    estado=json.loads((folder/'paso.json').read_text(encoding='utf8'))
    exigir(estado.get('seleccion')==SEL and estado.get('port')==CFG['port'],'otra_version')
    esperado=estado.get('paquetes',{})
    exigir(set(esperado).issubset(PACKS) and {'main','disc1'}<=set(esperado),'incompleto')
    exigir({p.name for p in packs.iterdir()}=={n+'.zpk' for n in esperado},'carpeta_alterada')
    for n,h in esperado.items():
        path=packs/(n+'.zpk')
        exigir(path.stat().st_nlink==1 and huella(path)==h,'carpeta_alterada')
    return estado

def convertir(z,ds,folder,temp,resume=False,muestra=False):
    packs=folder/'data/x3'
    exigir(not (folder.parent/TARGET).exists(),'perfil_existente')
    if resume:validar_reanudacion(folder)
    for d in ds:
        if resume and d.num==1:continue
        print('Preparando disco',d.num,flush=True)
        with tempfile.TemporaryDirectory(dir=temp,prefix='lectura_') as tmp:
            entrada=Path(tmp)
            preparar(d,entrada,not muestra)
            exigir(herramienta(z,'zconv','identify',entrada)==0,'identificacion')
            print('Convirtiendo disco',d.num,flush=True)
            exigir(herramienta(z,'zconv','convert',entrada,packs)==0,'conversion')
        if d.num==1:
            snapshot={p.stem:huella(p) for p in packs.glob('*.zpk')}
            exigir({'main','disc1'}<=set(snapshot),'incompleto')
            checkpoint(folder/'paso.json',dict(seleccion=SEL,port=CFG['port'],paquetes=snapshot))
    result=verificar(z,packs,PACKS)
    checkpoint(folder/'verificado.json',dict(port=CFG['port'],seleccion=SEL,paquetes=result))
    return result

def integrar(iso,app,base,resume=None):
    exigir(huella(app/'zohar.exe')==ZOHAR,'ejecutable_distinto')
    exigir(not (base/TARGET).exists(),'perfil_existente')
    exigir(shutil.disk_usage(base).free >= (12 if resume else 18)*1024*M,'espacio')
    with tempfile.TemporaryDirectory(dir=base,prefix='X3_aux_') as tmp:
        temp=Path(tmp)
        z=seleccionar_zohar(app,CFG,temp)
        ds=identificar_par(iso)
        folder=resume or nuevo(base)
        print('Carpeta de preparación',folder.name)
        firmas=convertir(z,ds,folder,temp,bool(resume))
        for d,ref in zip(ds,CFG['discos']):
            exigir(huella(d.path)==ref['sha256'],'imagen_alterada')
    exigir(not (base/TARGET).exists(),'perfil_existente')
    folder.rename(base/TARGET)
    print('Perfil preparado en',TARGET,'dentro del destino elegido.')
    return firmas
def elegir(titulo,file=False):
    from tkinter import filedialog
    p=(filedialog.askopenfilename(title=titulo,filetypes=[('ISO','*.iso')]) if file
       else filedialog.askdirectory(title=titulo,mustexist=True))
    if not p:raise Problema('cancelado')
    return Path(p).absolute()
def dialogos():
    import tkinter
    root=tkinter.Tk();root.withdraw()
    return root
def main():
    ap=argparse.ArgumentParser(description='Integra dos discos de la edición española en un perfil nuevo.')
    ap.add_argument('--iso',nargs=2,type=Path)
    ap.add_argument('--zohar',type=Path)
    ap.add_argument('--destino',type=Path)
    ap.add_argument('--reanudar',type=Path)
    a=ap.parse_args()
    if a.iso:
        exigir(a.zohar and (a.destino or a.reanudar),'parametros')
        iso=[p.absolute() for p in a.iso];app=a.zohar.absolute()
        resume=a.reanudar.absolute() if a.reanudar else None
        base=resume.parent if resume else a.destino.absolute()
    else:
        root=dialogos()
        from tkinter import messagebox
        resume=None
        iso=[elegir('Elegí una de las ISO traducidas',True),elegir('Elegí la otra ISO traducida',True)]
        app=elegir('Carpeta de Project Zohar 0.3.1 con zohar.exe')
        if messagebox.askyesno('Integración','¿Querés retomar una preparación anterior con el primer disco ya convertido?'):
            resume=elegir('Carpeta X3_pendiente_ con el primer disco completo')
        base=resume.parent if resume else elegir('Destino del perfil nuevo. Reservá 18 GiB libres.')
        root.destroy()
    integrar(iso,app,base,resume)
MENSAJES={
    'espacio':'Espacio insuficiente. Reservá 18 GiB en la unidad de destino.',
    'perfil_existente':'Ya existe un perfil con ese nombre. Elegí otra carpeta de destino.',
    'herramientas_distintas':'Seleccioná la carpeta oficial completa de Zohar 0.3.1 para Windows x64.',
    'ejecutable_distinto':'El ejecutable no corresponde a la referencia de Zohar 0.3.1 para Windows x64.',
    'edicion_incorrecta':'Se necesitan las dos ISO estadounidenses Undub con la traducción v1.0 de Jin.',
    'dos_imagenes':'Elegí dos discos diferentes.',
    'carpeta_alterada':'No es un punto válido de reanudación. Usá una carpeta nueva.',
    'cancelado':'Operación cancelada.'}
def protegido(fn):
    try:fn()
    except Problema as e:
        print(MENSAJES.get(str(e),'No se completó la operación. Código '+str(e)))
        return 1
    except (Exception,KeyboardInterrupt) as e:
        print('Operación interrumpida. Revisá las carpetas, los permisos y el espacio. Código',type(e).__name__)
        return 1
    return 0
if __name__=='__main__':sys.exit(protegido(main))
