import bpy, math
from mathutils import Vector
import unityanim as U
def reset(): bpy.ops.wm.read_factory_settings(use_empty=True); return bpy.context.scene
def setup(sc, w=900,h=900, samples=64, sky=(.80,.88,1.0), strength=.55, film=None, key=2.6, keydir=(-.5,1.0,-.45)):
    sc.render.engine='CYCLES'; p=bpy.context.preferences.addons['cycles'].preferences
    for t in ('OPTIX','CUDA'):
        try: p.compute_device_type=t; p.get_devices(); [setattr(d,'use',d.type!='CPU') for d in p.devices]; sc.cycles.device='GPU'; break
        except Exception as e: print('##gpu',t,e)
    sc.cycles.samples=samples; sc.cycles.use_denoising=True; sc.cycles.max_bounces=5; sc.render.use_persistent_data=True
    sc.render.resolution_x=w; sc.render.resolution_y=h; sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'
    wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; b=wd.node_tree.nodes['Background']; b.inputs[0].default_value=(*sky,1); b.inputs[1].default_value=strength
    l=bpy.data.lights.new('sun','SUN'); l.energy=key; l.angle=.12; l.color=(1,.95,.86); o=bpy.data.objects.new('sun',l); sc.collection.objects.link(o)
    o.rotation_euler=(U.pos(keydir)).to_track_quat('Z','Y').to_euler()
def cam(sc, eye, target, fov=35, dof=None, ortho=None):
    c=sc.camera
    if not c: c=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); sc.collection.objects.link(c); sc.camera=c
    c.location=U.pos(eye); c.rotation_euler=(U.pos(target)-U.pos(eye)).to_track_quat('-Z','Y').to_euler(); c.data.sensor_fit='VERTICAL'
    c.data.angle=math.radians(fov)
    if ortho: c.data.type='ORTHO'; c.data.ortho_scale=ortho
    c.data.dof.use_dof=bool(dof)
    if dof: c.data.dof.focus_distance=(U.pos(target)-U.pos(eye)).length; c.data.dof.aperture_fstop=dof
def backdrop(sc, color=(.55,.78,.86)):
    me=bpy.data.meshes.new('bd'); pts=[(-9,0,-9),(9,0,-9),(9,0,9),(-9,0,9)]; me.from_pydata([U.pos(p) for p in pts],[],[(3,2,1,0)]); o=bpy.data.objects.new('bd',me); sc.collection.objects.link(o)
    m=bpy.data.materials.new('bd'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*color,1); b.inputs['Roughness'].default_value=.8; me.materials.append(m); return o
def shot(sc,path): sc.render.filepath=path; bpy.ops.render.render(write_still=True)
