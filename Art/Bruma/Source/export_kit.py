"""Salva brightfall_kit.blend (con le azioni) e i dati per il visualizzatore."""
import sys,os,json,base64,struct; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,stage,rigs,arena,shapes,unityanim as U
sc=stage.reset(); k=rigs.Kit(); cl=rigs.clips(); sc.render.fps=60; COLS=shapes.COLS
# ---- dati visualizzatore (spazio Blender)
def pack(me):
    me.calc_loop_triangles(); uv=me.uv_layers[0].data; rows=-(-len(shapes.NAMES)//COLS); seen={}; V=[];idx=[]; cn=me.corner_normals
    for t in me.loop_triangles:
        for l in t.loops:
            u,v=uv[l].uv; co=me.vertices[me.loops[l].vertex_index].co; n=cn[l].vector; c=int(u*COLS); r=int(v*rows); i=r*COLS+c; tt=min(1,max(0,(v*rows-r-.15)/.7))
            col=[int(255*x) for x in shapes.palette_pixel(i,tt)]+[int(255*shapes.PALETTE[shapes.NAMES[i]][1])]
            key=(me.loops[l].vertex_index,*[int(127*x) for x in n],*col)
            if key not in seen: seen[key]=len(V); V.append(struct.pack('<3f4b4B',*co,*key[1:4],0,*col))
            idx.append(seen[key])
    return {'v':base64.b64encode(b''.join(V)).decode(),'i':base64.b64encode(struct.pack('<%dI'%len(idx),*idx)).decode(),'t':len(idx)//3}
f=lambda x:[round(a,4) for a in x]
def trs(r): return f(U.pos(r[0]))+f(U.rot(r[1]))+f(U.scl(r[2]))
D={'mesh':{},'rig':{},'attach':{},'scene':[]}
for n,m in k.mesh.items(): D['mesh'][n]=pack(m)
for kind,rest,M in (('hero',rigs.HERO,k.heroM),('beast',rigs.BEAST,k.beastM)):
    paths=list(rest); R=rigs.Rig('tmp',rest,{},sc.collection); D['rig'][kind]={'nodes':[],'clips':{}}
    for p in paths:
        if p in M: D['mesh'][kind+':'+p]=pack(M[p])
        D['rig'][kind]['nodes'].append([paths.index(p.rsplit('/',1)[0]) if '/' in p else -1, kind+':'+p if p in M else None])
    for n,(L,d,loop) in cl[kind].items():
        N=max(2,round(d*60)); D['rig'][kind]['clips'][n]={'d':d,'loop':loop,'f':[sum([trs(v) for v in R.values(L,d*i/N).values()],[]) for i in range(N+1)]}
    for o in [R.top,*R.ob.values()]: bpy.data.objects.remove(o)
I=(0,0,0,1)
for n,(path,(p,e),s) in {'sword':('root/torso/arm-right',rigs.SWORD,.8),'shield':('root/torso/arm-left',rigs.SH_DOWN,1),'shieldUp':('root/torso/arm-left',rigs.SH_UP,1)}.items(): D['attach'][n]=[list(rigs.HERO).index(path),trs((p,U.euler(e),(s,)*3))]
D['attach']['grab']=[-1,trs(((0,.15,.393),I,(.74,.74,.74)))]
D['scene']=[[n,trs((p,U.euler((0,y,0)),(s,)*3))] for n,p,y,s in arena.items()]
D['sceneHero']=trs((arena.HERO_POS[0],U.euler((0,180,0)),(1,1,1))); D['sceneBeasts']=[trs((p,U.euler((0,arena.face(p),0)),(1,1,1))) for p,_ in arena.BEASTS]
import make_viewer
make_viewer.save(D)
# ---- file .blend
def coll(n): c=bpy.data.collections.new(n); sc.collection.children.link(c); return c
h=k.hero(coll('Eroe')); b=k.beast(coll('Nemico')); b.place((1.1,0,0)); pc=coll('Oggetti')
for i,n in enumerate('sword shield crate potion wall tuft flower'.split()): k.prop(n,pc,(-1.2+.55*i,0,-1.2))
ground=k.prop('ground',pc,(0,-.2,0));ground.hide_set(True);ground.hide_render=True
carry=k.prop('crate',sc.collection,(0,.15,.393));carry.parent=h.ob['root'];carry.name='Cassa_trasporto'
def accessories(n,t,d):
    rigs.shield_up(h,n=='Shield')
    h.sword.scale=(0,)*3 if n in ('Grabbing','Holding') else (.8,)*3
    if n in ('Grabbing','Holding'):h.shield.scale=(0,)*3
    carry.scale=(.74,)*3 if n=='Holding' else (0,)*3
    h.top.location.z=4*.459*t/d*(1-t/d) if n=='Jump' else 0
    return [h.shield,h.sword,carry,h.top]
def bake(r,kind,prefix):
    for n,(L,d,loop) in cl[kind].items():
        a=bpy.data.actions.new(prefix+'_'+n); a.use_fake_user=True; obs=list(r.ob.values())+([r.shield,r.sword,carry,r.top] if kind=='hero' else [])
        for o in obs: o.animation_data_create(); o.animation_data.action=a
        for i in range(round(d*60)+1):
            r.pose(L,i/60)
            if kind=='hero': accessories(n,i/round(d*60)*d,d)
            for o in obs:
                for ch in ('location','rotation_quaternion','scale'): o.keyframe_insert(ch,frame=i+1)
        a.use_frame_range=True; a.frame_start=1; a.frame_end=round(d*60)+1; a.use_cyclic=bool(loop); print('##',a.name,len(a.slots),a.frame_end)
    a=bpy.data.actions[prefix+'_Idle']
    for o in obs: s=next(s for s in a.slots if s.name_display==o.name); o.animation_data.action=a; o.animation_data.action_slot=s
bake(h,'hero','Hero'); bake(b,'beast','Beast'); sc.frame_start=1; sc.frame_end=80; sc.frame_set(1)
# Sequenza da riprodurre subito con Spazio. Le azioni singole restano disponibili.
def sequence(r,kind,steps):
    obs=list(r.ob.values())+([h.shield,h.sword,carry,h.top] if kind=='hero' else [])
    for o in obs: o.animation_data_clear()
    a=bpy.data.actions.new('Bruma_'+kind); a.use_fake_user=True
    for o in obs: o.animation_data_create();o.animation_data.action=a
    for start,end,name in steps:
        if kind=='hero':sc.timeline_markers.new(name,frame=start)
        L,d,loop=cl[kind][name];N=round(d*60)
        for frame in range(start,end+1):
            t=((frame-start)%N if loop else min(frame-start,N))/N*d
            r.pose(L,t)
            if kind=='hero':accessories(name,t,d)
            for o in obs:
                for ch in ('location','rotation_quaternion','scale'):o.keyframe_insert(ch,frame=frame)
    assert len(a.slots)==len(obs)
sequence(h,'hero',[(1,80,'Idle'),(81,160,'Walk'),(161,208,'Jump'),(209,245,'Attack'),(246,315,'Shield'),(316,365,'Interact'),(366,375,'Grabbing'),(376,455,'Holding'),(456,480,'Idle')])
sequence(b,'beast',[(1,80,'Idle'),(81,160,'Run'),(161,227,'Idle'),(228,254,'Attack'),(255,320,'Idle'),(321,390,'Run'),(391,417,'Attack'),(418,480,'Idle')])
sc.frame_end=480;sc.frame_set(1)
stage.setup(sc,1400,850,24);stage.cam(sc,(.55,1.96,5.4),(.55,.51,0),ortho=1.6);sc.cycles.device='CPU'
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            space=area.spaces.active;space.overlay.show_overlays=False;space.shading.color_type='TEXTURE'
            space.region_3d.view_perspective='CAMERA';space.region_3d.view_camera_zoom=8
bpy.context.preferences.filepaths.save_version=0
for im in bpy.data.images:
    if im.filepath_raw: im.pack()
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(rigs.HERE,'..','Bruma.blend'),compress=True)
print('## tris',sum(D['mesh'][m]['t'] for m in D['mesh'] if m.startswith('hero:')),sum(D['mesh'][m]['t'] for m in D['mesh'] if m.startswith('beast:')),{m:D['mesh'][m]['t'] for m in k.mesh})

