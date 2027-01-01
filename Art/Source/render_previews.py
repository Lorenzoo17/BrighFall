import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import stage,rigs,arena; OUT=os.path.join(rigs.ROOT,'Art','Preview'); sc=stage.reset(); stage.setup(sc,1600,900,96); k=rigs.Kit(); C=sc.collection; cl=rigs.clips()
for n,p,y,s in arena.items(): k.prop(n,C,p,y,s)
h=k.hero(C); h.pose(cl['hero']['Idle'][0],.3); h.place(*arena.HERO_POS)
for i,(p,_) in enumerate(arena.BEASTS):
    b=k.beast(C,'B%d'%i); b.pose(cl['beast']['Run' if i==0 else 'Idle'][0],.02); b.place(p,arena.face(p))
bd=stage.backdrop(sc,(.25,.55,.75)); bd.location.z=-.35; bd.scale=(4,4,1)
stage.cam(sc,(0,5.28,-1),(0,.2,-.104),60); stage.shot(sc,OUT+'/02_scena_camera_attuale.png')
stage.cam(sc,(.15,4.6,-4.5),(.15,.3,.1),36,dof=.09); stage.shot(sc,OUT+'/01_scena_camera_inclinata.png')
