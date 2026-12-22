"""Lectura de dos ISO de Episode III. Las rutas internas no son rutas de salida."""
import bisect, hashlib, re, struct, zlib
from collections import Counter, defaultdict
from pathlib import Path

S=2048
M=1024**2
DIR=Path(__file__).resolve().parent
BOOT={1:'SLUS_213.89',2:'SLUS_214.17'}
class Problema(Exception): pass
def exigir(ok,codigo):
    if not ok: raise Problema(codigo)
def sha(b):return hashlib.sha256(b).hexdigest()
def leer(f,p,n):
    exigir(p>=0 and 0<=n<=64*M,'limite_de_lectura')
    f.seek(p); b=f.read(n)
    exigir(len(b)==n,'lectura_incompleta')
    return b
def u32(b,p):return struct.unpack_from('<I',b,p)[0]

def mapa(base,n,d):
    b=(base/('mapa%d.bin'%n)).read_bytes()
    exigir(sha(b)==d['mapa'],'mapa_alterado')
    b=zlib.decompress(b)
    k=u32(b,0)
    exigir(k==d['ventanas'],'cantidad_ventanas')
    valores=struct.unpack_from('>%dI'%k,b,4)
    tramos=list(struct.iter_unpack('<QI',b[4+4*k:]))
    exigir(tramos and tramos[-1][0]+tramos[-1][1]==d['bytes'],'mapa_incompleto')
    return valores,([a for a,m in tramos],[a+m for a,m in tramos])
def toca(intervalos,a,tam):
    if not tam:return False
    inicios,fines=intervalos
    return bisect.bisect_left(inicios,a+tam)>bisect.bisect_right(fines,a)

def huella(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(4*M),b''): h.update(b)
    return h.hexdigest()
def identificar(p,n,d,rep,base=DIR):
    size=p.stat().st_size
    rep.update(disco=n,bytes=size,edicion='desconocida')
    if size not in (d['bytes'],d['base']['bytes']):return
    ad,intervalos=mapa(base,n,d)
    h=hashlib.sha256();crc=0;ok=0;cuenta=0
    with p.open('rb') as f:
        for i,b in enumerate(iter(lambda:f.read(8*M),b'')):
            h.update(b); crc=zlib.crc32(b,crc)
            cuenta+=1
            if i<len(ad) and zlib.adler32(b)==ad[i]:ok+=1
            if i%80==0: print('  Disco',n,'-',(i*8*M*100)//size,'%',flush=True)
    digest=h.hexdigest()
    if size==d['base']['bytes'] and digest==d['base']['sha256']:
        rep['edicion']='undub_sin_parche';return
    rep.update(sha256_coincide=digest==d['sha256'],crc32_coincide=('%08x'%crc)==d['crc32'],
               ventanas_coincidentes=ok,ventanas_esperadas=len(ad))
    if rep['sha256_coincide'] and rep['crc32_coincide']:
        rep['edicion']='jin_1.0_undub'
        exigir(ok==cuenta==len(ad),'ventanas_no_coinciden')
        return intervalos

def raiz(f,size):
    for sec in range(16,48):
        p=leer(f,sec*S,S)
        exigir(p[1:6]==b'CD001' and p[0]!=255,'iso9660')
        if p[0]==1:break
    else:raise Problema('descriptor_primario')
    exigir(p[128:130]==b'\0\x08','sector_distinto')
    pos=u32(p,158)*S;tam=u32(p,166)
    exigir(0<tam<=M and pos+tam<=size,'raiz_invalida')
    b=leer(f,pos,tam);i=0;out={}
    while i<tam:
        m=b[i]
        if not m:i+=S-i%S;continue
        exigir(m>=34 and i+m<=tam and b[i+32]+33<=m,'registro_iso')
        if not b[i+25]&2:
            name=b[i+33:i+33+b[i+32]].split(b';')[0].decode('ascii','replace').upper().rstrip('.')
            at=u32(b,i+2)*S;ln=u32(b,i+10)
            exigir(name not in out and at+ln<=size and not b[i+25]&128,'archivo_iso')
            out[name]=(at,ln)
        i+=m
    return out

def ampliar(old,rec):
    exigir(rec,'nombre_vacio')
    c=rec[0]
    if not c:
        exigir(0 in rec[1:],'nombre_truncado')
        return rec[1:].split(b'\0')[0]
    start=len(old)-1-(c>>4); n=c&15
    exigir(start>=0 and n+1<=len(rec),'delta_nombre')
    return (old[:start]+rec[1:n+1]+old[start+n:]).split(b'\0')[0]

def indice(b):
    exigir(len(b)>0 and len(b)==b[0]*S,'indice_truncado')
    i=1;dirs=[];old=b''
    while i<len(b) and b[i]:
        flags=b[i];j=i+(flags&63)
        exigir(i<j<=len(b),'registro_toc')
        if flags&128:
            exigir(j-i>=3,'directorio_truncado')
            up=b[i+1]
            exigir(up<=len(dirs),'profundidad_toc')
            if up:old=dirs[-up];del dirs[-up:]
            dirs.append(ampliar(old,b[i+2:j]))
            exigir(len(dirs)<=16,'profundidad_maxima')
            old=b'';i=j
        else:
            tail=10 if flags&64 else 7
            exigir(j+tail<=len(b),'archivo_truncado')
            old=ampliar(old,b[i+1:j])
            path=b'/'.join(dirs+[old]).decode('ascii','replace').replace('\\','/')
            exigir(len(path)<256 and '..' not in path.split('/'),'ruta_invalida')
            yield path,int.from_bytes(b[j:j+3],'little')*S,u32(b,j+3),j,bool(flags&64)
            i=j+tail

FIJOS={'mnu/us/'+k:cat for cat,ns in {
 'sistema':'menutext.txd devchk.txd discchg.txd synopsis.txd',
 'base':'dbc.bin dbc2.bin njdbcommon.bin',
 'interfaz':'njbtltext.bin segmentfiledata.bin njdatatext.bin mvtext.bin',
 'fuentes':'font0.bin font1.bin'}.items() for k in ns.split()}
FIJOS.update({'mnu/pse/us/ep1.mes':'narracion','mnu/pse/us/ep2.mes':'narracion','mg1/us/message.dat':'puzzle'})
PATRONES=['cf/us/*.sb','bat/us/*.sb','evt/us/*.txt','mov/us/*.txt','mov/us/bat/*.txt',*FIJOS]
def familia(p):
    p=p.lower()
    if p in FIJOS:return FIJOS[p]
    if re.fullmatch('(cf|bat)/us/[^/]+[.]sb',p):return 'guiones' if p.startswith('cf') else 'combate'
    if re.fullmatch('(evt/us|mov/us(/bat)?)/[^/]+[.]txt',p):return 'subtitulos'
    return None
LIMITES={'menutext.txd':16384,'synopsis.txd':0x1fe00,'dbc.bin':0x80000,'dbc2.bin':0x80000,
 'njdbcommon.bin':0x800,'njbtltext.bin':2048,'segmentfiledata.bin':10240,'njdatatext.bin':0x8000,'mvtext.bin':0xc800}
NECESARIOS={'mnu/us/font1.bin','mnu/us/menutext.txd','mnu/us/devchk.txd','snd/dat/master.dap',
             'mnu/credit.bin','mnu/us/titleobj.xtx','mnu/us/title1.png','mov/titlebg1.sfd'}
SUSTITUIDOS=(422,602,603,605,606,608,650,651,652,653,654,655,656,657,660,662,663,664,665,666,826)
def fuente(b):
    r={'bytes':len(b)}
    if len(b)!=0x78c00:return r
    r['marcas_libres']=not any(v&3 for v in b[960*480:0x78000])
    for op,base in [('normal',0),('proporcional',576)]:
        n=0
        for v in 'áéíóúüñÁÉÍÓÚÜÑ¡¿'.encode('cp1252'):
            ini=(base+v+128)*480
            n+=int(any(t&3 for t in b[ini:ini+480]))
        r[op+'_con_tinta_de_16']=n
    return r
def sistema(b):
    if len(b)<4 or not 0<u32(b,0)<len(b)//4:return {'estructura':False}
    k=u32(b,0); offsets=struct.unpack_from('<%dI'%k,b,4)
    validos=sum(i<k and 4*k+4<=offsets[i]<len(b) and b.find(b'\0',offsets[i])>=0 for i in SUSTITUIDOS)
    return {'entradas':k,'mensajes_sustituidos_por_pc_localizados':validos}

class Grupo:
    def __init__(self,f,partes,numero,intervalos,total,fin_base,rep):
        self.numero=numero; self.partes=partes; self.base=partes[0][0]
        self.tam=sum(n for a,n in partes)
        exigir(all(n%S==0 and n>0 for a,n in partes),'tamano_pieza')
        continuo=all(a+m==b for (a,m),(b,n) in zip(partes,partes[1:]))
        self.toc=leer(f,self.base,leer(f,self.base,1)[0]*S)
        exigir(len(self.toc)<=partes[0][1],'directorio_extendido')
        self.items=list(indice(self.toc));self.ext={};self.lecturas={}
        self.seleccion={};self.huellas={};self.todos={}
        resumen=Counter();tocados=Counter();exterior=Counter();fallos=Counter()
        rep.update(grupo=numero,archivos=len(self.items),piezas=len(partes),contiguo=continuo,
                   sectores=[(a//S,n//S) for a,n in partes],recursos=resumen,con_indicios_del_parche=tocados,
                   fuera_del_grupo=exterior,fuera_de_limite_pc=fallos)
        rep['fuentes']=[];otros=Counter();rep['otras_extensiones_con_indicios']=otros
        rep['referencias_externas']=[];rep['paquetizados']=0
        for ruta,off,n,pos,packed in self.items:
            k=ruta.lower();cat=familia(k)
            exigir(off>=len(self.toc),'sector_de_directorio')
            if packed:rep['paquetizados']+=1
            if off+n>self.tam:
                a=self.base+off
                exterior[cat or 'otros']+=1
                rep['referencias_externas'].append(dict(categoria=cat or 'otros',sector=off//S,
                  relativo_al_final_original=a-fin_base,bytes=n,dentro_de_iso=a+n<=total))
                exigir(continuo and 0<n<=8*M and a+n<=total and a>=fin_base and toca(intervalos,a,n),
                       'referencia_externa_no_confirmada')
                self.ext[pos]=(a,n)
                spans=[(a,n)]
            else:
                spans=[];resto=n;desde=off
                for a,m in partes:
                    if desde>=m:desde-=m;continue
                    t=min(resto,m-desde)
                    spans.append((a+desde,t));resto-=t;desde=0
                    if not resto:break
                exigir(resto==0,'lectura_de_piezas')
            self.todos[k]=(ruta,spans)
            cambio=any(toca(intervalos,a,m) for a,m in spans)
            if not cat:
                if cambio:
                    suf=k.rsplit('.',1)[-1]
                    otros[suf if suf in ('bin','ovl','xtx','sb','xep','png','sfd','adx','txd','dat','txt','mes','jpg','chr') else 'otros']+=1
                continue
            exigir(k not in self.seleccion and n<=16*M,'recurso_ambiguo')
            self.seleccion[k]=(ruta,spans)
            resumen[cat]+=1
            if cambio:tocados[cat]+=1
            top={'guiones':0x14000,'combate':0x10000}.get(cat,LIMITES.get(k.split('/')[-1]))
            if top and n>top:fallos[cat]+=1
            b=tomar(f,spans)
            self.huellas[k]=sha(b)
            if cat=='fuentes':rep['fuentes'].append(fuente(b))
            if k=='mnu/us/menutext.txd':rep['sistema']=sistema(b)
        rep['directorio_sha256']=sha(self.toc)
        rep['seleccion_sha256']=huella_conjunto(self.huellas)
        rep['referencias_externas_total']=len(self.ext)
        if numero==0:rep['arranque_encontrados']=len(NECESARIOS.intersection(self.todos))

def tomar(f,spans):return b''.join(leer(f,p,n) for p,n in spans)
def huella_conjunto(h):return sha(''.join(k+'='+h[k]+'\n' for k in sorted(h)).encode())

class Disco:
    def __init__(self,path,n,intervalos,base,rep):
        self.path=path;self.num=n;self.grupos={};self.boot=BOOT[n]
        self.total=path.stat().st_size
        with path.open('rb') as f:
            root=raiz(f,self.total);self.root=root
            exigir('SYSTEM.CNF' in root and self.boot in root,'serie_de_disco')
            exigir(self.boot.encode() in leer(f,*root['SYSTEM.CNF']).upper(),'arranque')
            rep['arranque_tocado']=toca(intervalos,*root[self.boot])
            rep['arranque_sha256']=sha(leer(f,*root[self.boot]))
            rep['overlays_raiz_con_indicios']=sum(toca(intervalos,*v) for k,v in root.items() if k.endswith('.OVL'))
            piezas=defaultdict(dict)
            for k,par in root.items():
                m=re.fullmatch(r'(.+)[.]([0-9])([0-9])',k)
                if m and k!=self.boot:piezas[m[1]][int(m[2]+m[3])]=par
            exigir(piezas,'sin_contenedores')
            self.pref=max(piezas,key=lambda stem:len(piezas[stem]))
            partes=piezas[self.pref]
            rep['grupos']=[]
            for g in (0,n):
                ids=sorted(i for i in partes if i//10==g)
                exigir(len(ids)>=1 and ids==list(range(g*10,g*10+len(ids))),'piezas_no_consecutivas')
                item={};rep['grupos'].append(item)
                self.grupos[g]=Grupo(f,[partes[i] for i in ids],g,intervalos,self.total,base,item)
