"""Esporta gli FBX per Unity. Uso: blender -b -P export_fbx.py -- <cartella di destinazione>"""
import sys,os,shutil; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,stage,rigs,models
out=sys.argv[sys.argv.index('--')+1]; os.makedirs(out,exist_ok=True)
sc=stage.reset(); k=rigs.Kit(); C=sc.collection
def save(name,obs):
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in obs]; bpy.context.view_layer.objects.active=obs[0]
    bpy.ops.export_scene.fbx(filepath=os.path.join(out,name+'.fbx'),use_selection=True,object_types={'EMPTY','MESH'},axis_forward='-Z',axis_up='Y',
        bake_space_transform=True,apply_scale_options='FBX_SCALE_ALL',mesh_smooth_type='OFF',use_mesh_modifiers=False,bake_anim=False,path_mode='STRIP')
    for o in obs: o.name='_'+o.name; 
    for o in obs: bpy.data.objects.remove(o)
for kind,rest,M in (('hero',rigs.HERO,k.heroM),('beast',rigs.BEAST,k.beastM)):
    # pezzi allo stesso livello, gia' montati: con i figli annidati bake_space_transform sbaglia le posizioni
    from mathutils import Vector; import unityanim as U; obs=[]; w={}
    for p,(pos,_,_) in rest.items():
        w[p]=Vector(pos)+(w[p.rsplit('/',1)[0]] if '/' in p else Vector())
        if p in M: n=p.split('/')[-1]; M[p].name=kind+'-'+n; o=bpy.data.objects.new(n,M[p]); C.objects.link(o); o.location=U.pos(w[p]); obs.append(o)
    save(kind,obs)
for n in k.mesh: save(n,[k.prop(n,C)])
shutil.copy(os.path.join(rigs.HERE,'brightfall_palette.png'),out); print('## ok',os.listdir(out))
