"""Modelo 3D da microcervejaria. Abra no FreeCAD; com IMAGEM definida, salva as vistas e fecha."""
import math, os
import FreeCAD as App, FreeCADGui as Gui, Part
from PySide import QtCore, QtWidgets
from pivy import coin
V=App.Vector; X,Y,Z=V(1,0,0),V(0,1,0),V(0,0,1)
INOX=(.80,.82,.85); INOX2=(.62,.65,.69); COBRE=(.80,.45,.25); PISO=(.55,.56,.57); GLICOL=(.12,.45,.80); MOSTO=(.85,.52,.12); AGUA=(.15,.60,.65)
PAINEL=(.88,.89,.87); PRETO=(.10,.10,.11); MOTOR=(.10,.32,.62); VERM=(.85,.12,.10); VERDE=(.12,.72,.32); AMAR=(.98,.80,.10); GRADE=(.30,.32,.35); TELA=(.10,.45,.65)
doc=App.newDocument("Microcervejaria")
def add(n,s,c,t=0):
    o=doc.addObject("Part::Feature","P");o.Label=n;o.Shape=s;v=o.ViewObject;v.ShapeColor=c;v.LineColor=tuple(k*.5 for k in c);v.LineWidth=1;v.Transparency=t;v.Deviation=.15;return o
def cx(x,y,z,a,b,c,r=0):
    r=min(r,.45*min(a,b));s=Part.makeBox(a,b,c,V(x,y,z));return s.makeFillet(r,[e for e in s.Edges if abs(e.tangentAt(e.FirstParameter).z)>.9]) if r else s
def cil(p,d,l,e=Z): return Part.makeCylinder(d/2,l,V(*p),e)
def cone(p,d1,d2,l): return Part.makeCone(d1/2,d2/2,l,V(*p),Z)
def junta(l): return l[0].multiFuse(l[1:]) if len(l)>1 else l[0]
def tubo(n,pts,d,c):
    q=[V(*p) for p in pts];s=[Part.makeCylinder(d/2,(b-a).Length,a,b-a) for a,b in zip(q,q[1:])]+[Part.makeSphere(d/2*1.02,a) for a in q[1:-1]];add(n,junta(s),c)
def domo(x,y,z,d,h):
    R=(d*d/4+h*h)/(2*h);s=Part.makeSphere(R,V(x,y,z+h-R));return s.common(Part.makeCylinder(d/2,h+1,V(x,y,z)))
add("Piso",cx(-300,-300,-120,9900,6300,120,80),PISO)
# plataforma da brassagem
H=900
add("Plataforma",cx(200,3300,H,4700,1900,40),GRADE)
add("Colunas",junta([cx(a,b,0,90,90,H) for a in (240,1700,3200,4770) for b in (3340,5070)]),GRADE)
gc=[cx(200,3300,H+40+h,2950,30,30) for h in (500,1000)]+[cx(200+i*590,3300,H+40,30,30,1030) for i in range(6)]
gc+=[cx(200,3300,H+40+h,30,1900,30) for h in (500,1000)]+[cx(200,3300+i*620,H+40,30,30,1030) for i in range(1,4)]
add("Guarda-corpo",junta(gc),AMAR)
esc=[cx(3420+0,3300-250*(4-i),H/5*(i+1)-40,800,260,40) for i in range(4)]
for x in (3400,4200):
    s=Part.Face(Part.makePolygon([V(x,2200,0),V(x,2420,0),V(x,3300,H-160),V(x,3300,H+20),V(x,2200,0)])).extrude(V(30,0,0));esc.append(s)
add("Escada",junta(esc),GRADE)
for x in (3400,4230):
    tubo("Corrimão",[(x+15,2260,60),(x+15,2260,1000),(x+15,3300,H+1070),(x+15,3300,H+40)],36,AMAR)
# brassagem: água quente, mostura, fervura
for i,(n,d,c) in enumerate((("TQ-101 Água quente",1150,INOX),("TQ-102 Mostura",1250,INOX),("TQ-103 Fervura",1300,COBRE))):
    x,y,z=980+1500*i,4330,H+240
    add(n,junta([cil((x,y,z),d,1150)]+[Part.makeTorus(d/2,14,V(x,y,z+k),Z) for k in (180,980)]),c)
    add(n+" domo",junta([domo(x,y,z+1150,d,190),cil((x,y,z+1320),210,150 if i<2 else 1050)]),INOX2 if i<2 else COBRE)
    add(n+" pés",junta([cil((x+.4*d*math.cos(a),y+.4*d*math.sin(a),H+40),70,205) for a in (.8,2.4,3.9,5.5)]),INOX2)
    p=cil((x-.18*d,y-.33*d,z+1150),340,120);add(n+" boca",p,INOX2)
    if i:
        add(n+" agitador",junta([cx(x+130,y-60,z+1290,170,170,160,20),cil((x+215,y+25,z+1450),190,300),cil((x+215,y+25,z+1750),205,40)]),MOTOR)
    add(n+" termômetro",junta([cil((x+.15*d,y-d/2-90,z+420),36,120,Y),cil((x+.15*d,y-d/2-120,z+420),110,40,Y)]),GLICOL)
    add(n+" válvula",junta([cil((x-.2*d,y-d/2-160,z+130),60,200,Y),cx(x-.2*d-50,y-d/2-130,z+165,100,70,95,8)]),VERM)
# fermentadores cônicos
for i in range(4):
    x,y=5850+(i%2)*1650,4350-(i//2)*1900;d=1220
    z=900
    s=junta([cil((x,y,z),d,1500),Part.makeCone(60,d/2,z-330,V(x,y,330),Z),domo(x,y,z+1500,d,230)])
    add(f"FV-0{i+1} Fermentador",s,INOX)
    add(f"FV-0{i+1} cintas",junta([Part.makeTorus(d/2,16,V(x,y,z+k),Z) for k in (20,760,1480)]),INOX2)
    add(f"FV-0{i+1} pés",junta([cil((x+.44*d*math.cos(a),y+.44*d*math.sin(a),0),75,z+80) for a in (.785,2.356,3.927,5.498)]),INOX2)
    add(f"FV-0{i+1} boca",junta([cil((x,y-d/2-60,z+330),420,90,Y),cil((x,y-d/2-90,z+330),60,60,Y)]),INOX2)
    add(f"TT-20{i+1}",junta([cil((x+260,y-d/2-60,z+900),34,140,Y),cx(x+215,y-d/2-150,z+855,90,95,90,10)]),GLICOL)
    add(f"XV-20{i+1}",junta([cx(x-420,y-d/2-60,z+1090,120,90,150,8),cil((x-360,y-d/2-15,z+1000),70,100)]),VERM)
    tubo(f"FV-0{i+1} arraste",[(x+120,y,z+1700),(x+120,y,z+1840),(x+d/2+60,y,z+1840),(x+d/2+60,y,350)],42,INOX2)
    tubo(f"FV-0{i+1} fundo",[(x,y,340),(x,y,210),(x,y-420,210)],60,INOX2)
    tubo(f"Glicol FV-0{i+1}",[(x-360,y-d/2-15,z+1240),(x-360,y-d/2-15,2920),(x-360,5300,2920)],48,GLICOL)
tubo("Glicol ida",[(4800,5300,2920),(8600,5300,2920)],76,GLICOL)
tubo("Glicol volta",[(4800,5480,2920),(8600,5480,2920)],76,(.45,.68,.90))
for x in (5000,6675,8450): add("Suporte de tubo",junta([cx(x,5560,0,80,80,2900),cx(x,5200,2830,80,440,50)]),GRADE)
# chiller
add("CH-01 Chiller",cx(8550,3700,120,650,1300,1250,20),PAINEL);add("CH-01 base",cx(8530,3680,0,690,1340,120),PRETO)
add("CH-01 grade",junta([cx(8540,3780+i*60,320,12,30,850) for i in range(19)]),GRADE)
for y in (4050,4650): add("Ventilador",junta([Part.makeTorus(230,16,V(8875,y,1385),Z),cil((8875,y,1375),90,30)]+[cx(8650,y-12,1375,450,24,12)]),PRETO)
tubo("Glicol chiller ida",[(8600,4900,900),(8480,4900,900),(8480,5300,900),(8480,5300,2920)],76,GLICOL)
# moinho e bombas
add("MO-01 Moinho",junta([cx(250,1500,0,620,620,520,10),Part.makeLoft([Part.makePolygon([V(380,1630,520),V(740,1630,520),V(740,1990,520),V(380,1990,520),V(380,1630,520)]),Part.makePolygon([V(200,1450,1150),V(920,1450,1150),V(920,2170,1150),V(200,2170,1150),V(200,1450,1150)])],True)]),INOX2)
add("MO-01 motor",junta([cil((870,1810,260),240,340,X),cil((1210,1810,260),255,40,X),cx(960,1750,370,160,120,90)]),MOTOR)
tubo("Malte",[(560,1810,1100),(560,2700,1900),(2280,4250,2720),(2280,4250,2330)],130,INOX2)
for i,(n,x) in enumerate((("P-101 Água quente",980),("P-103 Mosto",2480),("P-102 Mostura",4480))):
    y=2550
    add(n+" base",cx(x-180,y-160,0,720,320,110,20),PISO)
    add(n,junta([cil((x-90,y,290),300,120,X),cil((x-60,y,290),84,260),cil((x+30,y,290),110,90,X)]),INOX)
    add(n+" motor",junta([cil((x+110,y,290),230,330,X),cil((x+440,y,290),245,45,X),cx(x+200,y-55,390,140,110,85)]+[cx(x+150,y-90,110,40,180,80),cx(x+370,y-90,110,40,180,80)]),MOTOR)
add("TP-01 Trocador de placas",junta([cx(1700+i*26,1500,220,20,360,760) for i in range(18)]+[cx(1660,1470,120,36,420,920),cx(2172,1470,120,36,420,920)]),INOX)
tubo("Água quente",[(750,3650,H+370),(750,3650,700),(750,2550,700),(750,2550,290),(890,2550,290)],70,AGUA)
tubo("Água quente recalque",[(950,2550,550),(950,2750,550),(950,2750,820),(1950,2750,820),(1950,3700,820),(1950,3700,H+300)],60,AGUA)
tubo("P-103 sucção",[(3720,3560,H+370),(3720,3560,640),(2330,3560,640),(2330,2550,640),(2330,2550,290),(2390,2550,290)],70,MOSTO)
tubo("P-102 sucção",[(2230,3560,H+370),(2230,3560,400),(2230,3760,400),(4310,3760,400),(4310,2550,400),(4310,2550,290),(4390,2550,290)],70,MOSTO)
tubo("P-102 recalque",[(4450,2550,550),(4450,2550,H+420),(4300,2550,H+420),(4300,3800,H+420)],60,MOSTO)
tubo("Mosto recalque",[(2450,2550,550),(2450,1680,550),(2200,1680,550)],60,MOSTO)
tubo("Mosto frio",[(1680,1680,900),(1580,1680,900),(1580,1680,2500),(1580,1400,2500),(6675,1400,2500),(6675,1400,210),(6675,3930,210)],60,MOSTO)
for y in (2030,3930): tubo("Mosto distribuição",[(5850,y,210),(7500,y,210)],60,MOSTO)
for x in (1580,4640,6675): add("Suporte do mosto",junta([cx(x-140,1360,0,80,80,2600),cx(x-140,1360,2440,180,80,25)]),GRADE)
# painel de comando
px,py=4700,620
add("QCP-01 base",cx(px,py,0,1200,420,100),PRETO);add("QCP-01 Painel",cx(px,py+20,100,1200,400,1900,14),PAINEL)
add("Portas",junta([cx(px+14,py,120,580,20,1860),cx(px+606,py,120,580,20,1860)]),PAINEL)
add("Fechos",junta([cx(px+552,py-14,1005,16,14,100),cx(px+632,py-14,1005,16,14,100)]),PRETO)
P=lambda x,z: V(px+x,py,z+100)          # posição na porta, igual à folha "Painel - porta por fora"
add("IHM-01",cx(px+304-141,py-10,1505-105,282,10,210,4),PRETO);add("IHM-01 tela",cx(px+304-122,py-12,1505-80,244,3,165),TELA)
add("PM-01",cx(px+896-48,py-10,1505-48,96,10,96),PRETO);add("PM-01 tela",cx(px+896-36,py-12,1505-18,72,3,50),TELA)
for t_,x,c in (("H1",139,(.95,.95,.95)),("H2",249,VERDE),("H3",359,VERM),("H4",469,AMAR),("S0",806,GLICOL)): add(t_,Part.makeCylinder(15,18,P(x,1130),-Y),c)
add("EM disco",Part.makeCylinder(45,5,P(986,1130),-Y),AMAR);add("EM",junta([Part.makeCylinder(12,36,P(986,1130),-Y),Part.makeCylinder(20,18,P(986,1130)-Y*30,-Y)]),VERM)
add("QG manopla",junta([cx(px+220-33,py-8,1727-33,65,8,65,4),cil((px+220,py-8,1727),40,22,-Y),cx(px+220-8,py-42,1727-28,16,16,56,4)]),PRETO)
add("QCP-01 plaqueta",cx(px+896-140,py-4,1750,280,4,90),PRETO)
add("VT-01",cx(px+896-127,py-12,400-127,255,12,255,4),PAINEL);add("VT-01 grelha",junta([cx(px+896-105,py-15,300+k*25,210,4,12) for k in range(8)]),GRADE)
add("FS-01",cx(px-12,py+52,1700-127,12,255,255),PAINEL);add("Caixa de transição",cx(px+250,py+85,2000,700,270,180,4),PAINEL)
# eletrocalha
ex=px+430                                # 300 x 100 mm com septo: 200 para força, 100 para sinal
cal=[cx(ex,py+120,2180,300,100,770),cx(ex,py+120,2850,300,3900,4)]+[cx(ex+a,py+120,2850,4,3900,100) for a in (0,200,296)]
add("Eletrocalha",junta(cal),INOX2)
tubo("Eletroduto da entrada E-00",[(5000,py+220,2180),(5000,py+220,3000),(5000,-300,3000)],73,GRADE)
def ramal(n,x1,x2,y,z,seps): add(n,junta([cx(x1,y,z,x2-x1,300,4)]+[cx(x1,y+a,z,x2-x1,4,100) for a in seps]),INOX2)
ramal("EC-2",900,ex,3000,2850,(0,200,296));ramal("EC-3",ex+300,8760,3250,2700,(0,200,296))
add("Postes da EC-2",junta([cx(x-40,3345,940,80,80,1910) for x in (1150,1745,3100,4815)]+[cx(x-20,2990,2810,40,400,40) for x in (1150,1745,3100,4815)]),GRADE)
for n,x,y in (("101",980,3700),("103",3980,3625)): add("LIT-"+n,junta([cil((x,y+20,1220),40,100,-Y),cil((x,y-60,1220),110,70,-Y)]),GLICOL)
# bomba de glicol, ao lado do chiller
add("P-201 base",cx(8620,2940,0,320,560,110,20),PISO)
add("P-201 Glicol",junta([cil((8780,3010,290),260,110,-Y),cil((8780,2955,290),76,240)]),INOX)
add("P-201 motor",junta([cil((8780,3010,290),200,330,Y),cx(8725,3100,380,110,130,80)]),MOTOR)
tubo("P-201 sucção",[(8780,2900,290),(8780,2800,290),(8480,2800,290),(8480,3850,290),(8550,3850,290)],60,GLICOL)
# segurança e aquecimento
def botao(n,x,y,z):
    add(n+" coluna",junta([cil((x,y,z),50,1050),cx(x-70,y-70,z,140,140,12)]),GRADE);add(n+" caixa",cx(x-45,y-45,z+1050,90,90,120,10),AMAR);add(n,junta([cil((x,y-45,z+1110),24,30,-Y),cil((x,y-70,z+1110),46,18,-Y)]),VERM)
botao("EM-02",1050,1450,0);botao("EM-03",3250,3340,H+40)
add("SM-01",cx(905,1780,1090,40,60,60,5),VERM)
for n,x,d in (("101",980,1150),("103",3980,1300)):
    y=4330-d/2
    add("R"+("1" if n=="101" else "2"),junta([cil((x+.32*d,y-20,H+380),150,130,Y),cil((x+.32*d,y-110,H+380),190,95,Y)]),PRETO)
    add("LSL-"+n,junta([cil((x+.32*d,y-10,1420),30,150,Y),cx(x+.32*d-35,y-80,1385,70,75,70,8)]),VERDE)
def main():
    mw=Gui.getMainWindow();mw.showNormal();mw.resize(1500,1050)
    v=Gui.getDocument(doc.Name).activeView();v.setCameraType("Perspective");v.setAxisCross(False)
    for w in mw.findChildren(QtWidgets.QMdiSubWindow): w.showMaximized()
    v.setAnimationEnabled(False) if hasattr(v,'setAnimationEnabled') else None
    def cam(az,el,alvo,dist):
        a,e=map(math.radians,(az,el));d=V(math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e));r=V(-math.sin(a),math.cos(a),0)
        c=v.getCameraNode();c.orientation.setValue(*App.Rotation(r,d.cross(r),d,"ZXY").Q);p=V(*alvo)+d*dist;c.position.setValue(p.x,p.y,p.z);c.nearDistance.setValue(100);c.farDistance.setValue(60000);c.focalDistance.setValue(dist)
        for _ in range(4): QtWidgets.QApplication.processEvents()
    out=os.environ.get("IMAGEM");film=os.environ.get("QUADROS")
    if film:
        O=list(doc.Objects);N=170
        for o in O[1:]: o.ViewObject.Visibility=False
        for q in range(N):                       # cada peça desce e pousa no lugar
            for k,o in enumerate(O[1:]):
                a=(q+1-k/len(O)*118)/14
                if a>0:
                    o.ViewObject.Visibility=True;b=(1-min(1,a))**3;o.Placement.Base=V(0,0,1500*b)
            g=q/(N-1);g=g*g*(3-2*g);cam(-168+58*g,30-5*g,(4900,2900,900),11200+2300*g);v.saveImage(os.path.join(film,f"{q:03d}.jpg"),1300,1156,"#15181c")
        os._exit(0)
    try:
        for n,q in (("geral",(-112,25,(4900,2900,900),10300)),("fermentacao",(-118,16,(6300,3200,1350),7200)),("brassagem",(-84,17,(2500,3300,1350),6600)),("painel",(-104,9,(5250,1500,1150),4300))):
            cam(*q)
            if out: v.saveImage(os.path.join(out,n+".png"),2000,1400,"#1b1f24")
        ruins=[o.Label for o in doc.Objects if not o.Shape.isValid()]
        if out: open(os.path.join(out,"log.txt"),"w").write(f"{len(doc.Objects)} pecas; invalidas {ruins}")
    except Exception as ex:
        import traceback;open(os.path.join(out or ".","log.txt"),"w").write(traceback.format_exc())
    if out: os._exit(0)
QtCore.QTimer.singleShot(2000,main)
