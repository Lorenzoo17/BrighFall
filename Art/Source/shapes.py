"""Primitive low-poly tonde. Tutto in assi Unity (y su, z avanti), nello spazio locale del pezzo."""
import bpy, bmesh, math, random
from mathutils import Vector, Matrix
from unityanim import M, euler
from mathutils import Quaternion

# nome: (colore sRGB, lucidita' 0-1)
PALETTE = {
 'skin':('#FFD0A4',.45),'blush':('#FF9C8C',.4),'black':('#1D1A26',.85),'white':('#FFFFFF',.7),'mouth':('#A8483F',.4),
 'hair':('#9A4A2A',.45),'hair_hi':('#B9602F',.45),
 'tunic':('#3D86D8',.35),'tunic_dk':('#2C66B4',.35),'cream':('#FFF0CF',.35),'scarf':('#FFC02E',.35),'scarf_dk':('#F09A1E',.35),
 'pants':('#4A4A78',.3),'leather':('#8A5330',.45),'leather_dk':('#643A25',.45),'gold':('#FFC84A',.8),
 'steel':('#DCE8F2',.85),'steel_dk':('#A9BCD0',.85),'gem':('#48E0D0',.95),
 'fur':('#7C5BC0',.3),'fur_dk':('#4F3A8E',.3),'fur_lt':('#C9B2EC',.3),'horn':('#FFE9C2',.6),'eye':('#FFE14A',.9),'nose':('#33244F',.8),
 'wood':('#C98A4B',.35),'wood_lt':('#E3AC68',.35),'wood_dk':('#96602F',.35),'iron':('#7F8AA0',.7),
 'stone':('#B9B6C6',.25),'stone_lt':('#D3D0DC',.25),'stone_dk':('#8F8BA2',.25),'grass':('#7CCB4E',.2),'grass_dk':('#6ABB43',.2),
 'leaf':('#4FA93C',.3),'earth':('#B9814F',.2),'earth_dk':('#94623B',.2),
 'potion':('#F2364F',.95),'potion_lt':('#FF7C86',.95),'glass':('#DDF3F5',.95),'cork':('#D9A566',.2),
 'petal':('#FF8FB4',.35),
}
NAMES = list(PALETTE); COLS = 8

def sq(c,e): return math.copysign(abs(c)**e, c)
def ell(c, r, seg=20, rings=12, e=1.0, e2=None, rotdeg=None):
    """(super)ellissoide; e<1 = piu' squadrato"""
    e2 = e if e2 is None else e2; V=[(0,r[1],0)]; F=[]
    for i in range(1,rings):
        p=math.pi*i/rings; y=sq(math.cos(p),e2); s=sq(math.sin(p),e2)
        for j in range(seg):
            a=2*math.pi*j/seg; V.append((r[0]*s*sq(math.cos(a),e), r[1]*y, r[2]*s*sq(math.sin(a),e)))
    V.append((0,-r[1],0)); n=len(V)-1
    for j in range(seg):
        k=(j+1)%seg; F.append((0,1+j,1+k))
        for i in range(rings-2): a=1+i*seg; F.append((a+j,a+seg+j,a+seg+k,a+k))
        a=1+(rings-2)*seg; F.append((a+j,n,a+k))
    return xf((V,F), c, rotdeg)
def xf(g, c=(0,0,0), rotdeg=None, s=(1,1,1)):
    V,F=g; c=Vector(c)
    q=None
    if rotdeg: x,y,z,w=euler(rotdeg); q=Quaternion((w,x,y,z))
    out=[]
    for v in V:
        v=Vector((v[0]*s[0],v[1]*s[1],v[2]*s[2]))
        if q: v=q@v
        out.append(tuple(v+c))
    return out,F
def bez(pts, n):
    """Catmull-Rom attraverso i punti"""
    P=[Vector(p) for p in pts]
    if len(P)==2: return [P[0].lerp(P[1],i/n) for i in range(n+1)]
    Q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; out=[]; m=len(P)-1
    for i in range(n+1):
        t=i/n*m; k=min(int(t),m-1); u=t-k; a,b,c,d=Q[k:k+4]
        out.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return out
def tube(pts, radii, seg=10, n=8, flat=1.0, up=(0,1,0)):
    """tubo con estremi tondi; radii interpolati; flat schiaccia lungo 'up'"""
    C=bez(pts,n); m=len(radii)-1; V=[]; F=[]; rings=[]
    def rad(t): k=min(int(t*m),m-1) if m else 0; return radii[k]+(radii[min(k+1,m)]-radii[k])*(t*m-k)
    T=[(C[min(i+1,n)]-C[max(i-1,0)]).normalized() for i in range(n+1)]
    up=Vector(up)
    if abs(up.dot(T[0]))>.9: up=Vector((1,0,0)) if abs(T[0].x)<.9 else Vector((0,0,1))
    N=(up-T[0]*up.dot(T[0])).normalized()
    st=[]
    for i in range(n+1):
        N=(N-T[i]*N.dot(T[i])).normalized(); st.append((C[i],T[i],N.copy(),rad(i/n)))
    c,t,nn,r=st[0]; cap0=[(c-t*r*math.sin(a),t,nn,r*math.cos(a)) for a in (1.15,.6)]
    c,t,nn,r=st[-1]; cap1=[(c+t*r*math.sin(a),t,nn,r*math.cos(a)) for a in (.6,1.15)]
    tip0=st[0][0]-st[0][1]*st[0][3]; tip1=st[-1][0]+st[-1][1]*st[-1][3]
    st=cap0+st+cap1
    for c,t,nn,r in st:
        b=t.cross(nn)
        for j in range(seg):
            a=2*math.pi*j/seg; V.append(tuple(c+nn*(r*flat*math.cos(a))+b*(r*math.sin(a))))
    k=len(st)
    for i in range(k-1):
        for j in range(seg): q=(j+1)%seg; F.append((i*seg+j,i*seg+q,(i+1)*seg+q,(i+1)*seg+j))
    V+= [tuple(tip0),tuple(tip1)]
    for j in range(seg): q=(j+1)%seg; F.append((len(V)-2,q,j)); F.append((len(V)-1,(k-1)*seg+j,(k-1)*seg+q))
    return V,F
def lathe(prof, seg=24, sz=1.0, c=(0,0,0), rotdeg=None):
    """profilo [(raggio,y)] dal basso in alto, ruotato attorno a y"""
    V=[];F=[]
    for r,y in prof:
        for j in range(seg): a=2*math.pi*j/seg; V.append((r*math.cos(a),y,r*sz*math.sin(a)))
    k=len(prof)
    for i in range(k-1):
        for j in range(seg): q=(j+1)%seg; F.append((i*seg+j,i*seg+q,(i+1)*seg+q,(i+1)*seg+j))
    F.append(tuple(range(seg))); F.append(tuple(range((k-1)*seg,k*seg)))
    return xf((V,F),c,rotdeg)
def torus(R, r, c=(0,0,0), seg=24, sg=8, sz=1.0, sy=1.0, rotdeg=None):
    V=[];F=[]
    for i in range(seg):
        a=2*math.pi*i/seg
        for j in range(sg):
            b=2*math.pi*j/sg; d=R+r*math.cos(b); V.append((d*math.cos(a),r*sy*math.sin(b),d*sz*math.sin(a)))
    for i in range(seg):
        for j in range(sg): p=(i+1)%seg; q=(j+1)%sg; F.append((i*sg+j,p*sg+j,p*sg+q,i*sg+q))
    return xf((V,F),c,rotdeg)
def prism(outline, y0, y1, bevel=.01, c=(0,0,0), rotdeg=None, seg=2):
    """estrude un contorno [(x,z)] lungo y, con spigoli smussati"""
    bm=bmesh.new(); vs=[bm.verts.new((x,y0,z)) for x,z in outline]; f=bm.faces.new(vs)
    r=bmesh.ops.extrude_face_region(bm,geom=[f]); 
    bmesh.ops.translate(bm,vec=(0,y1-y0,0),verts=[g for g in r['geom'] if isinstance(g,bmesh.types.BMVert)])
    return _bev(bm,bevel,seg,c,rotdeg)
def box(size, c=(0,0,0), bevel=.02, rotdeg=None, seg=2):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=Vector((v.co.x*size[0],v.co.y*size[1],v.co.z*size[2]))
    return _bev(bm,bevel,seg,c,rotdeg)
def _bev(bm,bevel,seg,c,rotdeg):
    if bevel: bmesh.ops.bevel(bm,geom=list(bm.edges),offset=bevel,segments=seg,profile=.5,affect='EDGES',clamp_overlap=True)
    bm.verts.index_update(); g=([tuple(v.co) for v in bm.verts],[tuple(v.index for v in f.verts) for f in bm.faces]); bm.free()
    return xf(g,c,rotdeg)
def join(*gs):
    V=[];F=[]
    for v,f in gs: o=len(V); V+=v; F+=[tuple(i+o for i in x) for x in f]
    return V,F
def melt(gs, voxel=.009, smooth=6, tris=1500):
    """fonde le forme in un volume unico e morbido, come plastilina"""
    V,F=join(*gs); me=bpy.data.meshes.new('t'); me.from_pydata(V,[],F)
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new('t',me); bpy.context.scene.collection.objects.link(o)
    r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=voxel
    s=o.modifiers.new('s','SMOOTH'); s.iterations=smooth; s.factor=.5
    dg=bpy.context.evaluated_depsgraph_get(); n=sum(len(p.vertices)-2 for p in o.evaluated_get(dg).data.polygons)
    if n>tris: d=o.modifiers.new('d','DECIMATE'); d.ratio=tris/n
    dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg).data
    g=([tuple(v.co) for v in e.vertices],[tuple(p.vertices) for p in e.polygons])
    bpy.data.objects.remove(o); bpy.data.meshes.remove(me); return g

def shell(g, *dirs):
    """tiene solo le facce di un pezzo convesso rivolte verso una delle direzioni esterne"""
    V,F=g; c=sum((Vector(v) for v in V),Vector())/len(V); out=[]
    for f in F:
        p=[Vector(V[i]) for i in f]; n=Vector()
        for i in range(1,len(p)-1): n+=(p[i]-p[0]).cross(p[i+1]-p[0])
        if n.length<1e-12: continue
        n.normalize(); m=sum(p,Vector())/len(p)
        if n.dot(m-c)<0: n=-n; f=tuple(reversed(f))
        if max(n.dot(Vector(d)) for d in dirs)>.5: out.append(tuple(reversed(f)))  # reversed: M inverte l'orientamento
    return V,out,True
def mirror(g): V,F=g; return [(-x,y,z) for x,y,z in V],[tuple(reversed(f)) for f in F]

class Part:
    """un pezzo = una mesh con un solo materiale; i colori stanno nella palette via UV"""
    def __init__(s): s.items=[]
    def add(s, color, *gs):
        for g in gs: s.items.append((color,g))
        return s
    def sym(s, color, *gs):
        for g in gs: s.items.append((color,g)); s.items.append((color,mirror(g)))
        return s
    def build(s, name, mat, sharp=38):
        bm=bmesh.new(); uv=bm.loops.layers.uv.new('UVMap'); rows=math.ceil(len(NAMES)/COLS)
        for color,g in s.items:
            V,F=g[0],g[1]; oriented=len(g)>2
            idx=NAMES.index(color); cu=(idx%COLS+.5)/COLS; row=idx//COLS
            ys=[v[1] for v in V]; lo,hi=min(ys),max(ys); d=max(hi-lo,1e-6)
            bv=[bm.verts.new(M@Vector(v)) for v in V]; fs=[]
            T={bv[i]:(V[i][1]-lo)/d for i in range(len(V))}
            for f in F:
                try: fa=bm.faces.new([bv[i] for i in f])
                except ValueError: continue
                fa.smooth=True; fs.append(fa)
                for l in fa.loops: l[uv].uv=(cu, (row+.15+.7*T[l.vert])/rows)
            if not oriented: bmesh.ops.recalc_face_normals(bm,faces=fs)
            loose=[v for v in bv if not v.link_faces]
            if loose: bmesh.ops.delete(bm,geom=loose,context='VERTS')
        me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
        me.set_sharp_from_angle(angle=math.radians(sharp)); me.materials.append(mat); return me

def hexrgb(h): return [int(h[i:i+2],16)/255 for i in (1,3,5)]
def palette_pixel(idx, t):
    """gradiente verticale: un po' piu' scuro in basso, piu' chiaro in alto"""
    c=hexrgb(PALETTE[NAMES[idx]][0]); k=.84+.2*t
    return [min(1,x*k+(.02*t)) for x in c]
def make_material(path, cell=16):
    rows=math.ceil(len(NAMES)/COLS); W,H=COLS*cell,rows*cell
    img=bpy.data.images.new('BrightfallPalette',W,H,alpha=True); px=[0]*(W*H*4)
    for y in range(H):
        for x in range(W):
            i=(y//cell)*COLS+x//cell; t=min(1,max(0,((y%cell+.5)/cell-.15)/.7))
            c=palette_pixel(i,t)+[PALETTE[NAMES[i]][1]] if i<len(NAMES) else [1,0,1,.3]
            px[(y*W+x)*4:(y*W+x)*4+4]=c
    img.alpha_mode='CHANNEL_PACKED'; img.pixels=px; img.filepath_raw=path; img.file_format='PNG'; img.save()
    m=bpy.data.materials.new('Brightfall_Toy'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    t=nt.nodes.new('ShaderNodeTexImage'); t.image=img; t.interpolation='Linear'; inv=nt.nodes.new('ShaderNodeMath'); inv.operation='SUBTRACT'; inv.inputs[0].default_value=1
    nt.links.new(t.outputs['Color'],b.inputs['Base Color']); nt.links.new(t.outputs['Alpha'],inv.inputs[1]); nt.links.new(inv.outputs[0],b.inputs['Roughness'])
    b.inputs['Subsurface Weight'].default_value=.08; b.inputs['Subsurface Radius'].default_value=(.05,.03,.02); b.inputs['Coat Weight'].default_value=.15
    return m
