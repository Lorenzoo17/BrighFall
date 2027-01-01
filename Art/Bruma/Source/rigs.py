"""Monta i pezzi nelle stesse gerarchie dei prefab Unity e applica le clip .anim originali."""
import bpy, os, math
import unityanim as U, shapes, woodland as models
from mathutils import Vector
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"../../..")); ANIM=ROOT+'/Assets/Animations/'
I=(0,0,0,1); O=(1,1,1)
HERO={'root':((0,0,0),I,O),'root/leg-left':((-.1,.15,0),I,O),'root/leg-right':((.1,.15,0),I,O),'root/torso':((0,.15,0),I,O),
 'root/torso/arm-left':((-.2,.2,0),I,O),'root/torso/arm-right':((.2,.2,0),I,O),'root/torso/head':((0,.25,0),I,O)}
BEAST={'root':((0,0,0),U.euler((0,-90,0)),O),'root/torso':((0,.1,0),I,O),
 'root/torso/leg-back-left':((-.165625,.0625,.09375),I,O),'root/torso/leg-back-right':((-.165625,.0625,-.09375),I,O),
 'root/torso/leg-front-left':((.1125,.0625,.09375),I,O),'root/torso/leg-front-right':((.1125,.0625,-.09375),I,O),
 'root/torso/neck':((.11993,.125,0),I,O),'root/torso/neck/head':((0,.08473,0),I,O),'root/torso/tail':((-.192524,.14375,0),I,O)}
H=lambda n:U.load(ANIM+'Humanoid/%s.anim'%n)
B=lambda n:U.load(ANIM+'Animals/%s.anim'%n)
def clips():
    """stato Animator -> (strati di clip, durata, loop)"""
    idle,walk,drive,sh,atk,hold,pick,inter=[H(x) for x in ('idle','walk','drive','holding-left','attack-melee-right','holding-both','pick-up','interact-right')]
    pick["fast"]=True
    bi,br,ba=[B(x) for x in ('idle','run','attack')]
    return {'hero':{'Idle':([idle],idle['length'],1),'Walk':([walk],walk['length'],1),'Jump':([idle,drive],.6,0),'Attack':([idle,atk],atk['length'],0),
      'Shield':([idle,sh],idle['length'],1),'Holding':([walk,hold],walk['length'],1),'Grabbing':([idle,pick],pick['length']/2,0),'Interact':([idle,inter],inter['length'],0)},
     'beast':{'Idle':([bi],bi['length'],1),'Run':([br],br['length'],1),'Attack':([bi,ba],ba['length'],0)}}
def setT(o,p,q,s):
    o.location=U.pos(p); o.rotation_mode='QUATERNION'; o.rotation_quaternion=U.rot(q); o.scale=U.scl(s)
class Rig:
    def __init__(s, name, rest, meshes, coll):
        s.name=name; s.rest=rest; s.ob={}
        s.top=bpy.data.objects.new(name,None); s.top.empty_display_size=.05; coll.objects.link(s.top); s.top.rotation_mode='QUATERNION'
        for path in rest:
            o=bpy.data.objects.new(name+'_'+path.split('/')[-1], meshes.get(path)); coll.objects.link(o); o.empty_display_size=.03
            o.parent=s.ob.get(path.rsplit('/',1)[0], s.top) if '/' in path else s.top; s.ob[path]=o; setT(o,*rest[path])
    def attach(s, path, name, mesh, p, e, sc, coll):
        o=bpy.data.objects.new(s.name+'_'+name,mesh); coll.objects.link(o); o.parent=s.ob[path]; setT(o,p,U.euler(e),(sc,)*3); return o
    def values(s, layers, t):
        out={}
        for path,r in s.rest.items():
            for c in layers:
                time=2*t if c.get("fast") else t
                u=time%c['length'] if c['loop'] else min(time,c['length']); r=U.sample(c,path,u,r)
            out[path]=r
        return out
    def pose(s, layers, t):
        for path,v in s.values(layers,t).items(): setT(s.ob[path],*v)
    def place(s, p, yaw=0): setT(s.top,p,U.euler((0,yaw,0)),O)
SH_DOWN=((-.057,-.251,0),(0,0,90)); SH_UP=((0,-.256,0),(0,0,180)); SWORD=((.038,-.203,.21),(90,-90,0))
class Kit:
    def __init__(s):
        s.mat=shapes.make_material(os.path.join(HERE,'brightfall_palette.png')); m=s.mat; s.mesh={}
        s.heroM={k:p.build('hero_'+k.split('/')[-1],m,70) for k,p in models.hero().items()}
        s.beastM={k:p.build('beast_'+k.split('/')[-1],m,70) for k,p in models.beast().items()}
        for n in 'sword shield crate wall potion ground tuft flower'.split(): s.mesh[n]=getattr(models,n)().build(n,m)
    def hero(s,coll,name='Hero'):
        r=Rig(name,HERO,s.heroM,coll); r.sword=r.attach('root/torso/arm-right','sword',s.mesh['sword'],*SWORD,.8,coll); r.shield=r.attach('root/torso/arm-left','shield',s.mesh['shield'],*SH_DOWN,1,coll); return r
    def beast(s,coll,name='Beast'): return Rig(name,BEAST,s.beastM,coll)
    def prop(s,n,coll,p=(0,0,0),yaw=0,sc=1,e=None):
        o=bpy.data.objects.new(n,s.mesh[n]); coll.objects.link(o); setT(o,p,U.euler(e or (0,yaw,0)),(sc,)*3); return o
def shield_up(r,up): setT(r.shield,(SH_UP if up else SH_DOWN)[0],U.euler((SH_UP if up else SH_DOWN)[1]),O)

