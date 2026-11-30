import math,sys
M={'losaA':(.93,.91,.86),'losaB':(.80,.78,.73),'azulejo':(.96,.96,.94),'rojo':(.78,.10,.10),'verde':(.10,.50,.22),'acero':(.74,.76,.79),'acero2':(.50,.52,.55),'negro':(.10,.10,.11),'goma':(.16,.17,.19),'amarillo':(.96,.76,.06),'carton':(.78,.62,.42),'carton2':(.68,.52,.33),'ladrillo':(.62,.25,.16),'fuego':(1,.48,.08),'blanco':(.97,.97,.97),'azul':(.12,.35,.65),'madera':(.55,.36,.18),'hoja':(.16,.45,.16),'pantalla':(.15,.75,.85),'crema':(.95,.88,.72),'verdeOsc':(.06,.22,.09),'ambarOsc':(.33,.24,.04),'rojoOsc':(.30,.06,.06),'verdeOn':(.25,1,.3),'ambarOn':(1,.72,.05),'rojoOn':(1,.12,.12)}
F={}; V=[]
def face(m,ps):
    i=len(V)+1; V.extend(ps); F.setdefault(m,[]).append(tuple(range(i,i+len(ps))))
def box(m,x0,x1,y0,y1,z0,z1):
    p=[(x,y,z) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)]
    for q in((0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)): face(m,[p[k] for k in q])
def cyl(m,x,y,z0,z1,r,r2=None,n=20,ax='z'):
    r2=r if r2 is None else r2
    def P(a,rr,h):
        u,v=rr*math.cos(a),rr*math.sin(a)
        return (x+u,y+v,h) if ax=='z' else ((h,x+u,y+v) if ax=='x' else (x+u,h,y+v))
    A=[2*math.pi*k/n for k in range(n)]; a=[P(t,r,z0) for t in A]; b=[P(t,r2,z1) for t in A]
    for k in range(n):
        j=(k+1)%n; q=[a[k],a[j],b[j],b[k]]; face(m,q if ax!='y' else q[::-1])
    c,d=a[::-1],b[:]
    if ax=='y': c,d=c[::-1],d[::-1]
    face(m,c); face(m,d)
# --- suelo y paredes
box('azulejo',-1.6,2.8,1.40,1.46,0,1.15); box('azulejo',-1.66,-1.6,-.2,1.46,0,1.15)
for z in(.2,.4,.6,.8): box('losaB',-1.6,2.8,1.398,1.40,z,z+.004); box('losaB',-1.6,-1.598,-.2,1.4,z,z+.004)
box('rojo',-1.6,2.8,1.394,1.40,.92,.98); box('verde',-1.6,2.8,1.394,1.40,1.04,1.09); box('rojo',-1.6,-1.594,-.2,1.4,.92,.98); box('verde',-1.6,-1.594,-.2,1.4,1.04,1.09)
# zonas pintadas
# --- cartel
FNT={'P':'11110 10001 10001 11110 10000 10000 10000','I':'11111 00100 00100 00100 00100 00100 11111','Z':'11111 00001 00010 00100 01000 10000 11111','A':'01110 10001 10001 11111 10001 10001 10001','L':'10000 10000 10000 10000 10000 10000 11111','N':'10001 11001 10101 10101 10011 10001 10001','E':'11111 10000 10000 11110 10000 10000 11111','2':'01110 10001 00001 00110 01000 10000 11111','0':'01110 10001 10011 10101 11001 10001 01110','.':'00000 00000 00000 00000 00000 01100 01100',' ':'0 0 0 0 0 0 0'}
def text(t,x,z,s,y,m,d=.02):
    for ch in t:
        for r,row in enumerate(FNT[ch].split()):
            for c,v in enumerate(row):
                if v=='1': box(m,x+c*s,x+(c+1)*s,y-d,y,z-(r+1)*s,z-r*s)
        x+=6*s if ch!=' ' else 3*s
box('negro',-.35,1.75,1.365,1.394,.50,.86); text('PIZZALINE 2.0',-.24,.80,.0265,1.365,'amarillo')
# --- bastidores de cintas
def cinta(x0,x1,y0,y1,ext=None,hueco=None):
    for y in(y0-.012,y1):
        tr=[(x0,x1)]
        if hueco and abs(y-hueco[2])<.02: tr=[(x0,hueco[0]),(hueco[1],x1)]
        for a,b in tr:
            if b-a>.01: box('acero',a,b,y,y+.012,.15,.205)
    if ext: box('goma',ext[0],ext[1],y0,y1,.18,.20)
    box('acero2',x0,x1,y0+.02,y1-.02,.15,.178)
    for x in(x0,x1): cyl('acero2',x,.18,y0,y1,.02,ax='y',n=14)
    n=max(2,int((x1-x0)/.45)+1)
    for k in range(n):
        x=x0+.05+(x1-x0-.1)*k/(n-1)
        for y in(y0+.01,y1-.04): box('acero2',x-.015,x+.015,y,y+.03,.0015,.15); box('negro',x-.025,x+.025,y-.01,y+.04,.0015,.01)
cinta(-.95,1.5,.15,.45,ext=(-.95,-.5)); cinta(.60,1.95,-.45,-.15,ext=(.60,.95),hueco=(1.60,1.95,-.462))
for x,y in((-.2,.47),(1.15,.47)): box('azul',x,x+.12,y,y+.08,.10,.17); cyl('azul',x+.06,.135,y+.08,y+.15,.033,ax='y')
# --- amasadora / formadora de bases
def maquina(x0,x1,y0,y1,h,boca,c,lado):
    t=.012; box(c,x0,x1,y0,y0+t,.0015,h); box(c,x0,x1,y1-t,y1,.0015,h); box(c,x0,x1,y0,y1,h-t,h); box(c,x0,x0+t,y0,y1,.0015,h)
    box(c,x1-t,x1,y0,y1,boca,h); box(c,x1-t,x1,y0,y1,.0015,.145)
    k=y0+.05
    while k<y1-.06: box('negro',x1-.004,x1,k,k+.026,boca-.006,boca); k+=.032
    box('acero2',x0-.01,x1+.01,y0-.01,y1+.01,.0015,.03)
maquina(-.98,-.55,.10,.50,.56,.25,'blanco',1); box('rojo',-.98,-.549,.095,.10,.42,.50); box('rojo',-.549,-.545,.10,.50,.42,.50); cyl('acero',-.77,.30,.56,.80,.07,.17,n=28); cyl('acero',-.77,.30,.80,.83,.175,n=28); cyl('crema',-.77,.30,.805,.835,.16,n=28)
box('negro',-.90,-.70,.088,.095,.30,.40); box('pantalla',-.88,-.72,.084,.088,.315,.385); cyl('verde',-.65,.35,.085,.095,.015,ax='y'); cyl('rojo',-.60,.35,.085,.095,.015,ax='y')
# --- formadora de cajas
maquina(.56,.95,-.52,-.08,.52,.275,'acero',1); box('azul',.56,.951,-.526,-.52,.36,.46); box('azul',.95,.955,-.52,-.08,.40,.48)
for k in range(9): box('carton' if k%2 else 'carton2',.60+.003*(k%3),.90+.003*(k%3),-.46,-.14,.52+.016*k,.535+.016*k)
for x in(.585,.915):
    for y in(-.485,-.125): box('acero2',x,x+.015,y,y+.015,.52,.72)
box('negro',.66,.86,-.534,-.526,.22,.32); box('pantalla',.68,.84,-.538,-.534,.235,.305)
# --- horno: base, chimenea, remates, brasas
box('ladrillo',.45,.90,.13,.145,.0015,.18); box('ladrillo',.45,.90,.455,.47,.0015,.18); box('negro',.46,.89,.146,.454,.0015,.14)
box('fuego',.50,.85,.118,.126,.05,.13)
for k in range(8): box('negro',.505+.045*k,.515+.045*k,.112,.130,.045,.135)
for x in(.445,.893): box('acero2',x,x+.012,.118,.13,.0015,.43); box('acero2',x,x+.012,.47,.482,.0015,.43)
box('acero2',.44,.91,.12,.48,.42,.435); box('ladrillo',.56,.80,.18,.42,.435,.50); cyl('acero',.68,.30,.50,1.02,.06,n=24); cyl('acero2',.68,.30,1.02,1.05,.09,n=24); cyl('acero2',.68,.30,1.07,1.10,.11,.02,n=24)
cyl('blanco',.68,.28,.122,.13,.04,ax='y',n=24); cyl('rojo',.68,.28,.119,.122,.012,ax='y')
# --- dispensador pepperoni
box('acero2',-.38,-.18,.00,.12,.0015,.16)
for x in(-.32,-.28,-.24): cyl('acero2',x,.085,.0,.012,.012,ax='y')
# --- pila de tapas
box('acero2',1.38,1.62,-.12,.12,.0015,.06); box('acero',1.36,1.64,-.14,.14,.06,.075)
for k in range(28): box('carton' if k%2 else 'carton2',1.364,1.636,-.136,.136,.075+.005*k,.080+.005*k)
for x in(1.352,1.638):
    for y in(-.148,.138): box('acero2',x,x+.010,y,y+.010,.0015,.205)
# --- empujador
box('acero2',1.70,1.83,-.10,.10,.0015,.19); cyl('azul',1.765,.2225,-.135,.10,.022,ax='y'); cyl('acero',1.765,.2225,.10,.13,.026,ax='y')
# --- mesa de acumulacion
box('acero',1.61,1.92,-1.66,-.462,.17,.185)
y=-.475
while y>-1.64: cyl('acero2',.0+y,.1925,1.63,1.90,.0075,ax='x',n=10); y-=.03
for x in(1.60,1.918): box('acero',x,x+.012,-1.66,-.462,.16,.215)
for y in(-.50,-.90,-1.30,-1.62):
    for x in(1.62,1.88): box('acero2',x,x+.03,y,y+.03,.0015,.17)
# --- ventanilla de entrega
t=.012; box('verde',1.50,1.512,-2.05,-1.66,.0015,.62); box('verde',2.02,2.032,-2.05,-1.66,.0015,.62); box('verde',1.50,2.032,-2.05,-2.038,.0015,.62); box('blanco',1.50,2.032,-2.05,-1.66,.62,.635); box('blanco',1.50,2.032,-1.672,-1.66,.285,.62); box('verde',1.50,2.032,-1.672,-1.66,.0015,.15)
box('acero',1.52,2.01,-2.03,-1.67,.185,.198)
for k in range(8): box('rojo' if k%2 else 'blanco',1.48+.0715*k,1.5515+.0715*k,-1.66,-1.56,.545-.0,.553)
# --- seguridad
def poste(x,y): box('amarillo',x-.02,x+.02,y-.02,y+.02,.0015,.75)
P=[(-1.35,1.0),(-.6,1.0),(.15,1.0),(.9,1.0),(1.65,1.0),(2.4,1.0)]
for x,y in P: poste(x,y)
for z in(.12,.40,.70): box('acero2',-1.35,2.4,.992,1.008,z,z+.015)
k=-1.30
while k<2.39: box('acero2',k,k+.004,.998,1.002,.12,.70); k+=.05
for y in(.55,.10,-.35): poste(2.4,y)
for z in(.12,.40,.70): box('acero2',2.392,2.408,-.35,1.0,z,z+.015)
k=-.33
while k<.99: box('acero2',2.398,2.402,k,k+.004,.12,.70); k+=.05
for x in(-1.25,2.35): box('amarillo',x-.02,x+.02,-.68,-.64,.0015,.50); box('negro',x-.012,x+.012,-.64,-.636,.10,.47)
# --- armario electrico, baliza
box('acero2',-1.50,-1.22,-.55,-.35,.0015,.62); box('negro',-1.46,-1.26,-.556,-.55,.45,.58); box('pantalla',-1.44,-1.28,-.559,-.556,.465,.565)
for x,c in((-1.42,'verde'),(-1.36,'rojo')): cyl(c,x,.36,-.57,-.55,.02,ax='y')
box('amarillo',-1.325,-1.255,-.562,-.55,.325,.395); cyl('rojo',-1.29,.36,-.585,-.562,.025,ax='y')
cyl('acero',-1.25,-.40,.62,.75,.008)
for k,c in enumerate(('verdeOsc','ambarOsc','rojoOsc')): cyl(c,-1.25,-.40,.75+.06*k,.805+.06*k,.028)
# --- estanteria y almacen
for x in(-1.5,-.72): box('acero2',x,x+.02,1.15,1.38,.0015,.48)
for z in(.10,.28,.46): box('madera',-1.5,-.70,1.14,1.38,z,z+.015)
for k in range(7): cyl('rojo',-1.42+.1*k,1.25,.115,.215,.036); cyl('blanco',-1.42+.1*k,1.25,.145,.185,.0365); cyl('verde',-1.42+.1*k,1.25,.295,.375,.032)
for k in range(5): box('crema',-1.46+.15*k,-1.34+.15*k,1.18,1.34,.476,.60)
for j in range(3): box('madera',1.95,2.35,1.12+.09*j,1.17+.09*j,.0015,.05)
for a in range(2):
    for b in range(3): box('crema' if (a+b)%2 else 'blanco',1.96+.19*a,2.14+.19*a,1.12,1.36,.055+.075*b,.125+.075*b)
box('negro',2.1,2.6,-2.3,-2.28,.0015,.0016) if 0 else None
out=sys.argv[1]; S=float(sys.argv[2]) if len(sys.argv)>2 else 1
with open(out+'.mtl','w') as f:
    for m,c in M.items(): f.write('newmtl %s\nKa %g %g %g\nKd %g %g %g\nKs 0.1 0.1 0.1\nNs 10\nd 1\n'%(m,*c,*c))
with open(out+'.obj','w') as f:
    f.write('mtllib %s.mtl\n'%out.replace('\\','/').split('/')[-1])
    for v in V: f.write('v %.5f %.5f %.5f\n'%(S*v[0],S*v[2],-S*v[1]))
    for m in F:
        f.write('g %s\nusemtl %s\n'%(m,m))
        for q in F[m]: f.write('f '+' '.join(map(str,q))+'\n')
print(len(V),sum(map(len,F.values())))
