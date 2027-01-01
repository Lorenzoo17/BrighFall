"""Ricompone la SampleScene con i nuovi modelli (posizioni prese dalla scena Unity)."""
import random, math
WALLS=[((-2.64,.18,2.5),52.477),((-2.82,.18,-1.99),-51.259),((3.61,.18,.48),52.477)]
CRATES=[((3.58,.2,1.91),0),((-3.44,.2,-.84),0),((-2.34,.2,1.15),0),((3.4,.2,-4),0)]
BEASTS=[((-1.448,.2,-.958),None),((1.7,.2,1.11),None)]
POTION=((1.96,.2,.875-.55),180,.5); HERO_POS=((0,.2,0),180)
def face(p,q=(0,0,0)): return math.degrees(math.atan2(q[0]-p[0],q[2]-p[2]))
def deco():
    random.seed(11); out=[]; busy=[c[0] for c in WALLS+CRATES+BEASTS]+[POTION[0],HERO_POS[0]]
    while len(out)<95:
        cx,cz=random.uniform(-4.6,4.6),random.uniform(-4.6,4.6); fl=random.random()<.28
        for _ in range(random.randint(1,4)):
            p=(max(-4.8,min(4.8,cx+random.gauss(0,.18))),.2,max(-4.8,min(4.8,cz+random.gauss(0,.18))))
            if all(math.dist((p[0],p[2]),(b[0],b[2]))>.62 for b in busy): out.append(('flower' if fl and random.random()<.6 else 'tuft',p,random.uniform(0,360),random.uniform(.8,1.35)))
    return out
def items():
    return [('ground',(0,0,0),0,1)]+[('wall',p,y,1) for p,y in WALLS]+[('crate',p,y,1) for p,y in CRATES]+[('potion',*POTION)]+deco()
