import bpy,json,os,math
from mathutils import Quaternion
base=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))
bpy.ops.wm.open_mainfile(filepath=os.path.join(base,'Bruma.blend'))
sc=bpy.context.scene
with open(os.path.join(base,'Preview','Bruma.html'),encoding='utf8') as f:
    data=json.JSONDecoder().raw_decode(f.read().split('const D=')[1])[0]
assert len(bpy.data.actions)==13 and bpy.data.images['BrightfallPalette'].packed_file
def node_names(kind):
    return (['root','leg-left','leg-right','torso','arm-left','arm-right','head'] if kind=='hero' else ['root','torso','leg-back-left','leg-back-right','leg-front-left','leg-front-right','neck','head','tail'])
def compare(kind,clip,idx):
    poses=data['rig'][kind]['clips'][clip]['f'][idx]
    for j,key in enumerate(node_names(kind)):
        o=bpy.data.objects[('Hero_' if kind=='hero' else 'Beast_')+key]
        vals=poses[10*j:10*j+10]
        assert max(abs(a-b) for a,b in zip(o.location,vals[:3]))<.0002,(o.name,clip,idx)
        assert abs(Quaternion(vals[3:7]).dot(o.rotation_quaternion))>.9998,(o.name,clip,idx)
        assert max(abs(a-b) for a,b in zip(o.scale,vals[7:]))<.0002
for i in [1,94,179,220,286,325,370,392,470]:
    sc.frame_set(i)
    m=max((m for m in sc.timeline_markers if m.frame<=i),key=lambda m:m.frame)
    c=data['rig']['hero']['clips'][m.name]
    n=len(c['f'])-1
    compare('hero',m.name,(i-m.frame)%n if c['loop'] else min(n,i-m.frame))
    print('FRAME',i,m.name,round(bpy.data.objects['Hero'].location.z,2),bpy.data.objects['Cassa_trasporto'].scale.x)
for prefix,kind in [('Hero','hero'),('Beast','beast')]:
    for clip,d in data['rig'][kind]['clips'].items():
        a=bpy.data.actions[prefix+'_'+clip]
        for s in a.slots:
            o=bpy.data.objects[s.name_display];o.animation_data.action=a;o.animation_data.action_slot=s
        for i in range(len(d['f'])):
            sc.frame_set(i+1);compare(kind,clip,i)
        print('PASS',prefix,clip,len(d['f']))
print('OK')
