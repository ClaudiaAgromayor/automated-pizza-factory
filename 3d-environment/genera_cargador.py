import math,sys
M={'losaA':(.93,.91,.86),'losaB':(.80,.78,.73),'azulejo':(.96,.96,.94),'rojo':(.78,.10,.10),'verde':(.10,.50,.22),'acero':(.74,.76,.79),'acero2':(.50,.52,.55),'negro':(.10,.10,.11),'goma':(.16,.17,.19),'amarillo':(.96,.76,.06),'carton':(.78,.62,.42),'carton2':(.68,.52,.33),'ladrillo':(.62,.25,.16),'fuego':(1,.48,.08),'blanco':(.97,.97,.97),'azul':(.12,.35,.65),'madera':(.55,.36,.18),'hoja':(.16,.45,.16),'pantalla':(.15,.75,.85),'crema':(.95,.88,.72),'pep':(.80,.12,.12),'pep2':(.62,.08,.08)}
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
for k in range(10): cyl('pep' if k%2 else 'pep2',-0.32,.06,.2+.003*k,.203+.003*k,.0148,n=24)
box('acero',-0.3405,-0.3375,0.0585,0.0615,.2,.229)
box('acero',-0.3025,-0.2995,0.0585,0.0615,.2,.229)
box('acero',-0.3215,-0.3185,0.0775,0.0805,.2,.229)
for k in range(10): cyl('pep' if k%2 else 'pep2',-0.28,.06,.2+.003*k,.203+.003*k,.0148,n=24)
box('acero',-0.3005,-0.2975,0.0585,0.0615,.2,.229)
box('acero',-0.2625,-0.2595,0.0585,0.0615,.2,.229)
box('acero',-0.2815,-0.2785,0.0775,0.0805,.2,.229)
for k in range(10): cyl('pep' if k%2 else 'pep2',-0.24,.06,.2+.003*k,.203+.003*k,.0148,n=24)
box('acero',-0.2605,-0.2575,0.0585,0.0615,.2,.229)
box('acero',-0.2225,-0.2195,0.0585,0.0615,.2,.229)
box('acero',-0.2415,-0.2385,0.0775,0.0805,.2,.229)
box('acero2',-.345,-.215,.035,.085,.247,.25) if 0 else None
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
