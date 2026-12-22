"""Comprueba la instalación, sin iniciar Zohar ni leer partidas."""
from pathlib import Path
import sys,hashlib,json,re
sys.path.insert(0,str(Path(__file__).resolve().parent))
from crear import revisar_entrega,MOD,FIRMA,PACKS,SEL,dialogos,elegir,protegido,exigir,huella,MENSAJES
MENSAJES.update(copia='Elegí el archivo de la RC1 original o volvé a crearlo.',
    activacion='Revisá en Mods de Episode III que la adaptación esté habilitada.',
    otros='Hay más mods activos o una selección diferente. Probá primero solo con la RC1.',
    instalacion='La copia instalada no coincide o hay varias copias. Revisá el gestor del perfil elegido.',
    datos='Falta un paquete de datos o cambió. Revisá la carpeta de datos del perfil.')
def comprobar(perfil,origen=None,completo=True):
    origen=origen or perfil
    p=origen/'verificado.json'
    exigir(p.is_file(),'perfil')
    v=json.loads(p.read_text(encoding='utf8'))
    exigir(v.get('seleccion')==SEL and set(v.get('paquetes',{}))==set(PACKS),'perfil')
    for i,k in enumerate(PACKS,1):
        p=origen/'data/x3'/(k+'.zpk')
        exigir(p.is_file() and (not completo or huella(p)==v['paquetes'][k]),'datos')
        print('Paquete',i,'de 6 comprobado',flush=True)
    cfg=perfil/'config/settings.toml'
    exigir(cfg.exists(),'activacion')
    # Solo se consulta la clave de activación, independientemente del resto de opciones TOML.
    texto=cfg.read_text(encoding='utf-8-sig')
    def clave(grupo):
        sec=re.search(r'(?ms)^\s*\['+re.escape(grupo)+r'\]\s*$(.*?)(?=^\s*\[|\Z)',texto)
        q=re.search(r'(?m)^\s*x3\s*=\s*"([^"]*)"',sec[1]) if sec else None
        return q[1] if q else ''
    active=clave('files.mods')
    exigir('dogratish.x3.es' in active,'activacion')
    exigir(active.strip()=='dogratish.x3.es','otros')
    if origen!=perfil or clave('files.data'):
        exigir(clave('files.data') and Path(clave('files.data').replace('\\\\','\\')).resolve()==(origen/'data/x3').resolve(),'datos')
    mods=list((perfil/'mods/x3').glob('*.zpk'))
    exigir(sum(huella(q) in (FIRMA,'468b4b8072c1dfc2a959cc1de8d8bf5cd92c54b458c4abb7d2d2cfebd0bbe5e5') for q in mods)==1,'instalacion')
    print('CORRECTO. RC1 habilitada y seis paquetes comprobados. No se abrió el juego.')
def main():
    revisar_entrega()
    root=dialogos()
    perfil=elegir('Seleccioná el perfil donde instalaste la RC1')
    root.destroy()
    comprobar(perfil)
if __name__=='__main__':sys.exit(protegido(main))
