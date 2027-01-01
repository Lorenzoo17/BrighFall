import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import stage,rigs,arena,bpy,unityanim as U
OUT=os.path.join(rigs.HERE,'..','Preview')
sc=stage.reset(); stage.setup(sc,1440,860,10,sky=(.91,.956,1),strength=.68,key=1.98,keydir=(-.6,1,-.54))
sc.cycles.max_bounces=3
C=sc.collection; k=rigs.Kit(); cl=rigs.clips()
bpy.data.lights['sun'].angle=.28
sc.cycles.device='CPU'
def light(p,w,rgb):
    l=bpy.data.lights.new('Softbox','AREA'); l.energy=w; l.shape='DISK'; l.size=1.6; l.color=rgb
    o=bpy.data.objects.new('Softbox',l); C.objects.link(o);o.location=U.pos(p);o.rotation_euler=o.location.to_track_quat('Z','Y').to_euler()
light((1,1.9,1.4),0 if sys.argv[-1]=='arena' else 33,(1,.87,.61))
def shot(name,eye,target,size,w=1360,h=800):
    sc.render.resolution_x=w;sc.render.resolution_y=h
    stage.cam(sc,eye,target,ortho=size)
    stage.shot(sc,OUT+'/'+name+'.png')
def clear():
    for o in list(C.objects):
        if o.type in ('MESH','EMPTY'): bpy.data.objects.remove(o,do_unlink=True)
def hero(x,z,yaw,clip='Idle',t=.15):
    h=k.hero(C); h.place((x,0,z),yaw);h.pose(cl['hero'][clip][0],t);rigs.shield_up(h,clip=='Shield');return h
def beast(x,z,yaw,clip='Idle',t=.1):
    b=k.beast(C);b.place((x,0,z),yaw);b.pose(cl['beast'][clip][0],t);return b
def floor():
    b=stage.backdrop(sc,(.32,.54,.56));b.location.z=-.004
mode=sys.argv[-1]
if mode in ('draft','final'):
    floor();hero(-.454,0,209);beast(.497,0,212)
    k.prop('potion',C,(.035,0,-.238),180,.5)
    k.prop('crate',C,(.064,0,.48),-12,.84)
    for x,z in [(-.83,.21),(.9,.06),(.203,-.17),(.67,.22),(-.935,-.038)]:
        k.prop('tuft',C,(x,0,z));k.prop('flower',C,(x-.065,0,z-.01),15,.93)
    if mode=='draft':sc.cycles.samples=4;shot('Prova',(0,1.5,-5),(0,.369,.05),1.2,960,550)
    else:shot('Bruma',(0,1.64,-5),(0,.368,.05),1.21,1600,920)
    clear()
if mode in ('views','hero'):
    floor()
    for i,y in enumerate((180,221,270,344)): hero((i-1.5)*.81,0,y)
    shot('Volpe',(0,1.16,-5),(0,.421,0),1.13,1660,580);clear()
    floor()
    for i,y in enumerate((180,220,270,344)):beast((i-1.5)*.81,0,y)
    shot('Porcino',(0,1.45,-5),(0,.31,0),.994,1660,510);clear()
    floor()
    for n,x,z,y,e,s in (('crate',-1.36,0,25,None,1),('potion',-.74,0,180,None,1),('sword',-.33,0,0,(0,-90,90),1.12),('shield',.12,0,0,(-90,0,0),1.6),('wall',.99,.1,60,None,.83),('tuft',.49,-.28,0,None,1.2),('flower',.55,-.33,0,None,1.3)):
        k.prop(n,C,(x,.286 if n=='sword' else .2 if n=='shield' else 0,z),y,s,e)
    shot('Oggetti',(0,1.8,-6),(-.07,.359,0),1.14,1610,540);clear()
if mode=='arena':
    for n,p,y,s in arena.items(): k.prop(n,C,p,y,s)
    h=hero(0,0,175);h.place(*arena.HERO_POS)
    for p,_ in arena.BEASTS:
        b=beast(0,0,0);b.place(p,arena.face(p))
    shot('Arena80',(0,5.28,-1),(0,.2,-.104),4.99,1520,902)
    shot('Arena45',(-.4,4.7,-4.47),(-.4,.33,.15),3.12,1460,860)
if mode=='poses':
    floor()
    for i,(clip,t,yaw) in enumerate([('Walk',.14,146),('Attack',.27,221),('Shield',.3,210),('Holding',.035,223)]):
        x=(i-1.5)*.961
        h=hero(x,0,yaw,clip,t)
        if clip=='Holding':
            h.sword.hide_render=True;h.shield.hide_render=True
            o=k.prop('crate',C,(0,.15,.393),0,.74);o.parent=h.ob['root']
    shot('Azioni',(0,1.8,-5),(0,.442,0),1.26,1650,537)

