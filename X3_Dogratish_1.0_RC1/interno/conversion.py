"""Prueba local con las herramientas oficiales. Nunca ejecuta zohar.exe."""
import os, subprocess, tempfile, shutil, csv, json, re, struct
from collections import Counter

from pathlib import Path
from discos import (S,M,exigir,Problema,huella,leer,sha,indice,tomar,familia,FIJOS,NECESARIOS,
                    PATRONES,huella_conjunto)

def copiar(f,rangos,w):
    for pos,n in rangos:
        f.seek(pos)
        while n:
            b=f.read(min(n,4*M))
            exigir(b and w.write(b)==len(b),'copia_temporal')
            n-=len(b)

def reubicar(f,g):
    directorio=bytearray(g.toc);cola=bytearray()
    for pos,(off,n) in sorted(g.ext.items()):
        sector=(g.tam+len(cola))//S
        directorio[pos:pos+3]=sector.to_bytes(3,'little')
        cola.extend(leer(f,off,n))
        cola.extend(bytes((-n)%S))
    items=list(indice(directorio))
    exigir(len(items)==len(g.items),'cambio_de_indice')
    for nuevo,anterior in zip(items,g.items):
        k,a,n,j,packed=nuevo
        exigir(k==anterior[0] and nuevo[2:]==anterior[2:] and a+n<=g.tam+len(cola),'reubicacion')
        if j in g.ext:
            exigir(a>=g.tam and cola[a-g.tam:a-g.tam+n]==leer(f,*g.ext[j]),'copia_externa')
        else:exigir(a==anterior[1],'posicion_modificada')
    return directorio,cola

def completo(f,g,folder):
    toc,extra=reubicar(f,g)
    for i,(p,n) in enumerate(g.partes):
        with (folder/('ARCHIVE.%d%d'%(g.numero,i))).open('xb') as w:
            if i==0:
                w.write(toc);p+=len(toc);n-=len(toc)
            copiar(f,[(p,n)],w)
            if i==len(g.partes)-1:w.write(extra)

def tabla_reducida(items):
    # Se vuelven a emitir nombres completos. Una copia reducida solo comprueba el recorrido de texto.
    b=bytearray([0]);dirs=[];posiciones=[];lba=0
    for path,spans in items:
        partes=path.split('/');carpetas=partes[:-1]
        comun=0
        while comun<min(len(carpetas),len(dirs)) and carpetas[comun]==dirs[comun]:comun+=1
        exigir(len(carpetas)>0 and (comun<len(carpetas) or comun==len(dirs)),'orden_directorios')
        for i,carpeta in enumerate(carpetas[comun:]):
            name=carpeta.encode('ascii')
            exigir(len(name)<=59,'carpeta_larga')
            b.extend(bytes([128+len(name)+4,len(dirs)-comun if i==0 else 0,0])+name+b'\0')
        dirs=carpetas
        name=partes[-1].encode('ascii')
        exigir(len(name)<=60,'archivo_largo')
        b.extend(bytes([len(name)+3,0])+name+b'\0')
        n=sum(m for a,m in spans); posiciones.append((len(b),lba))
        b.extend(bytes(3)+struct.pack('<I',n));lba+=(n+S-1)//S
    b.append(0);b.extend(bytes(-len(b)%S));b[0]=len(b)//S
    for pos,k in posiciones:b[pos:pos+3]=(k+b[0]).to_bytes(3,'little')
    exigir([(k,n) for k,a,n,j,c in indice(b)]==[(k,sum(m for _,m in spans)) for k,spans in items],
           'indice_reducido')
    return b

def reducido(f,g,folder):
    items=[v for k,v in g.todos.items() if k in g.seleccion or (g.numero==0 and k in NECESARIOS)]
    if not items:
        opciones=[v for v in g.todos.values() if '/' in v[0] and sum(m for _,m in v[1])>0]
        exigir(opciones,'grupo_vacio')
        items=[min(opciones,key=lambda v:sum(m for _,m in v[1]))]
    items.sort(key=lambda it:tuple(it[0].split('/')[:-1])+('',it[0]))
    stem='ARCHIVE.%d'%g.numero
    (folder/(stem+'0')).write_bytes(tabla_reducida(items))
    with (folder/(stem+'1')).open('xb') as w:
        for _,spans in items:
            copiar(f,spans,w)
            w.write(bytes((-w.tell())%S))

def preparar(d,folder,full):
    with d.path.open('rb') as f:
        for key in ('SYSTEM.CNF',d.boot):
            with (folder/key).open('xb') as w:copiar(f,[d.root[key]],w)
        for g in d.grupos.values():
            (completo if full else reducido)(f,g,folder)

def seleccionar_zohar(folder,cfg,temp):
    win=os.name=='nt';ref=cfg['windows' if win else 'linux']
    if not folder:return None
    folder=folder.resolve()
    for key in ref:
        p=folder/key
        exigir(p.is_file() and huella(p)==ref[key],'herramientas_distintas')
    # En Windows solo se ejecutan copias de los binarios de referencia y sus DLL verificadas.
    if win:
        destino=temp/'bin';destino.mkdir()
        for key,digest in ref.items():
            shutil.copyfile(folder/key,destino/key)
            exigir(huella(destino/key)==digest,'copia_herramienta')
        folder=destino
    return folder

def herramienta(z,nombre,accion,*args):
    exigir((nombre,accion) in {('zconv','identify'),('zconv','convert'),('zconv','verify'),
                              ('zmod','extract')},'accion_no_admitida')
    exe=z/(nombre+('.exe' if os.name=='nt' else ''))
    # Los diagnósticos de Zohar pueden nombrar recursos. No se reenvían ni se guardan.
    r=subprocess.run([str(exe),accion,*map(str,args)],cwd=z,stdin=subprocess.DEVNULL,
                     stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=False,
                     creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
    return r.returncode

