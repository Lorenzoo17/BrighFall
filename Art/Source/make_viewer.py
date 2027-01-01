import os; h=os.path.dirname(os.path.abspath(__file__)); t=open(h+'/viewer_template.html',encoding='utf8').read(); d=open(os.environ['S']+'/kit.json').read()
open(h+'/../Preview/visualizzatore_3d.html','w',encoding='utf8').write(t.replace('/*DATA*/',d)); print('ok',len(d))
