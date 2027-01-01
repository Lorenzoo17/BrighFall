import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import stage,rigs; OUT=os.path.join(rigs.ROOT,'Art','Preview'); sc=stage.reset(); stage.setup(sc,1600,800,96); k=rigs.Kit(); C=sc.collection; cl=rigs.clips(); stage.backdrop(sc,(.30,.52,.60)).scale=(4,4,1)
sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.62,.80,.86,1)
def hide():
    for o in C.objects:
        if o.type in('MESH','EMPTY') and o.name!='bd': o.hide_render=True
for i,y in enumerate((180,225,270,0)): r=k.hero(C,'H%d'%i); r.pose(cl['hero']['Idle'][0],0); r.place((-1.35+.9*i,0,0),y)
stage.cam(sc,(0,1.1,-6),(0,.36,0),16.5); stage.shot(sc,OUT+'/03_eroe.png'); hide()
for i,y in enumerate((180,225,270,0)): r=k.beast(C,'B%d'%i); r.pose(cl['beast']['Idle'][0],0); r.place((-1.35+.9*i,0,0),y)
stage.cam(sc,(0,1.1,-6),(0,.29,0),16.5); stage.shot(sc,OUT+'/04_nemico.png'); hide()
for n,x,z,y,e,s in (('crate',-1.38,0,25,None,1),('potion',-.8,0,180,None,1),('sword',-.36,0,0,(0,-90,90),1.1),('shield',.02,0,0,(-90,0,0),1.2),('wall',.95,.1,60,None,.85),('tuft',-.22,-.55,0,None,1.2),('flower',.05,-.55,0,None,1.2)): k.prop(n,C,(x,.3 if n=='sword' else .2 if n=='shield' else 0,z),y,s,e)
stage.cam(sc,(0,1.4,-6),(-.08,.38,0),16.5); stage.shot(sc,OUT+'/05_oggetti.png')
