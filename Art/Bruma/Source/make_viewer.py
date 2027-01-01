import os,json
def save(D):
    h=os.path.dirname(os.path.abspath(__file__))
    with open(h+'/viewer_template.html',encoding='utf-8-sig') as f: t=f.read()
    with open(h+'/../Preview/Bruma.html','w',encoding='utf8') as out:
        out.write(t.replace('/*DATA*/',json.dumps(D,separators=(',',':'))))
