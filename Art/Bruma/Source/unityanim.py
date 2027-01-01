"""Legge le clip .anim di Unity e le converte nel sistema di assi di Blender.
Unity (x,y,z) -> Blender (-x,-z,y): il personaggio che in Unity guarda +Z in Blender guarda -Y."""
import re, math
from mathutils import Matrix, Quaternion, Vector
M = Matrix(((-1,0,0),(0,0,-1),(0,1,0)))
MI = M.inverted()
def pos(u): return M @ Vector(u)
def rot(q):
    """quaternione Unity (x,y,z,w) -> quaternione Blender"""
    return (M @ Quaternion((q[3],q[0],q[1],q[2])).normalized().to_matrix() @ MI).to_quaternion()
def scl(s): return Vector((s[0], s[2], s[1]))
def euler(e):
    """euler Unity in gradi (ordine ZXY) -> quaternione Unity (x,y,z,w)"""
    x,y,z = [math.radians(a) for a in e]
    q = (Matrix.Rotation(y,3,'Y') @ Matrix.Rotation(x,3,'X') @ Matrix.Rotation(z,3,'Z')).to_quaternion()
    return (q.x,q.y,q.z,q.w)
NUM = r'(-?[\d.eE+-]+|-?Infinity)'
def _vec(s): return [float(v.replace('Infinity','inf')) for v in re.findall(r'[xyzw]: '+NUM, s)]
def load(path):
    t = open(path).read()
    clip = {'length': float(re.search(r'm_StopTime: '+NUM,t)[1]), 'loop': 'm_LoopTime: 1' in t, 'tracks': {}}
    for key,name in (('Rotation','r'),('Euler','e'),('Position','p'),('Scale','s')):
        m = re.search(r'^  m_%sCurves:\n(.*?)(?=^  m_)'%key, t, flags=re.M|re.S)
        if not m: continue
        for c in re.split(r'^  - curve:\n', m[1], flags=re.M)[1:]:
            p = re.search(r'^    path: ?(.*)$', c, flags=re.M)[1].strip()
            ks = [(float(a),_vec(v),_vec(i),_vec(o)) for a,v,i,o in re.findall(
                r'time: '+NUM+r'\s+value: (\{.*?\})\s+inSlope: (\{.*?\})\s+outSlope: (\{.*?\})', c, flags=re.S)]
            clip['tracks'].setdefault(p,{})[name] = ks
    return clip
def ev(ks, t):
    if t <= ks[0][0]: return ks[0][1]
    if t >= ks[-1][0]: return ks[-1][1]
    for a,b in zip(ks,ks[1:]):
        if a[0] <= t <= b[0]:
            d = b[0]-a[0]; u = (t-a[0])/d; out=[]
            for i in range(len(a[1])):
                p0,p1,m0,m1 = a[1][i],b[1][i],a[3][i],b[2][i]
                if math.isinf(m0) or math.isinf(m1): out.append(p0); continue
                out.append((2*u**3-3*u*u+1)*p0+(u**3-2*u*u+u)*d*m0+(-2*u**3+3*u*u)*p1+(u**3-u*u)*d*m1)
            return out
def sample(clip, path, t, rest):
    """(pos, quat xyzw, scala) in spazio Unity; i canali assenti restano in posa di riposo"""
    tr = clip['tracks'].get(path,{}) if clip else {}
    p,q,s = rest
    if 'p' in tr: p = ev(tr['p'],t)
    if 'r' in tr: q = ev(tr['r'],t)
    elif 'e' in tr: q = euler(ev(tr['e'],t))
    if 's' in tr: s = ev(tr['s'],t)
    return p,q,s
