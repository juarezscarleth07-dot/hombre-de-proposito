# Re menor comico -> Re mayor. Pizzicatos, pulso de reloj, golpes blandos
A(0,2,'noche',.45);A(3,3,'gente',.7);A(4,7,'noche',.5);A(8,8,'mar',.7);A(9,9,'viento',.8);A(10,15,'noche',.35);A(16,16,'viento',.9);A(17,18,'nada',0);A(19,20,'noche',.45)
def pop(a=260,b=900,d=.14): return sweep(a,b,d,9)*.9
def glup(): x=np.zeros(int(.5*SR)); a=sweep(420,140,.2,5); c=sweep(150,330,.16,8); x[:len(a)]+=a; k=int(.22*SR); x[k:k+len(c)]+=c; return x*1.1
def ronq(): t=tt(.95); return lpf(np.sign(np.sin(TAU*np.cumsum(58+20*t)/SR))*.5+nz(len(t))*.6,620)*(.5+.5*np.sin(TAU*27*t))*np.sin(np.pi*t/.95)*1.5
def bla(n=5): return np.concatenate([bp(np.sign(np.sin(TAU*np.cumsum(np.full(int(.09*SR),rg.uniform(150,250)))/SR)),350,1900)*np.hanning(int(.09*SR))*.7 for _ in range(n)])
def aplauso(d=1.9):
  x=np.zeros(int(d*SR))
  for _ in range(int(d*75)): i=rg.integers(0,len(x)-1200); x[i:i+1200]+=bp(nz(1200),900,4200)*np.exp(-np.arange(1200)/170)*rg.uniform(.3,1)
  return x*.9
E(0,0,impacto(),.9);E(0,.02,bla(6),.8);E(0,1.25,soplo(),.8);E(0,1.35,ronq(),.9);E(0,2.45,soplo(),.6);E(0,2.5,bla(7),.6)
E(1,S(1,1)-.25,subida()[-int(.5*SR):],.5);E(1,S(1,1)+.1,pop(200,700),.9);E(1,S(1,1)+.9,tic(),.8);E(2,.1,bla(8),.6);E(2,1.5,campana(),.7);E(2,1.5,sello(),.6)
E(3,.02,brillo(),.9);E(3,S(3,1)-.1,aplauso(2.1),.9);E(3,S(3,1),trompeta(),.25);E(4,.0,apagon(),.8);E(4,.3,ronq(),.8);E(4,S(4,1)+.75,ronq(),1.3)
E(5,S(5,1)+.02,pop(),.8);E(5,S(5,1)+.75,pop(180,520),.9);E(6,S(6,1)+.0,glup(),1.3);E(6,S(6,1)+.45,golpe(),.6);E(6,S(6,1)+.85,grunido()[:int(.5*SR)],.9)
E(7,.1,pop(),.6);E(7,S(7,1)-.15,glup(),1.0)
for k in range(3): E(7,S(7,1)+k*.38,pop(160+60*k,520+130*k,.2),1.0)
E(8,.1,ola(),.8);E(8,S(8,1)+.1,oveja(),1.1);E(8,S(8,1)+.95,oveja(),.9);E(9,.35,impacto(),1.2);E(9,.4,puerta(),1.2);E(9,.9,golpe(),.9);E(9,1.15,golpe(),.9);E(9,1.9,grunido(),1.0)
E(10,S(10,0)+.1,corazon(),.7);E(10,S(10,1),impacto(),.8)
for k in range(4): E(10,S(10,2)+.55+k*.3,glup(),.6)
E(11,S(11,1)-.15,brillo(),1.0);E(11,S(11,1)+.05,risa()[:int(.5*SR)],.5);E(11,S(11,1)+.15,sweep(900,1700,.5,4),.35)
E(12,.0,campana(),.5);E(12,.95,tic(),1.5);E(12,1.0,brillo(),.5);E(12,1.4,pluma(),.9);E(13,.05,subida()[-int(1.0*SR):],.4);E(13,.6,sello(),.7);E(13,S(13,1)-.05,sweep(900,200,.35,4),.8);E(13,S(13,1)+.3,pop(500,1100,.1),.8)
E(14,0,campana(),.5);E(14,.2,pluma(),.7);E(14,S(14,1)+.2,sello(),1.2);E(14,S(14,3),pluma()[:int(.3*SR)],1.4);E(14,S(14,3)+.22,pluma()[:int(.3*SR)],1.4);E(14,S(14,3)+.45,oveja(),.9)
E(15,0,campana(),.5);E(15,.3,papel(),.9);E(15,.9,papel(),.9);E(15,S(15,1)+.35,sello(),1.3)
for k in(0,.14,.28,.9,1.04,1.18): E(16,.2+k,golpe()[:int(.12*SR)],.8)
E(16,.4,soplo(),.5);E(16,S(16,1)+.5,sweep(420,200,.8,2),.5);E(17,0,puerta(),.8);E(17,.1,pasos(4,.3),.8)
for k in range(14): E(17,1.3+k*.1,tic(),.45)
E(18,S(18,0)+.5,toque(),.6);E(18,S(18,1)+1.0,brillo(),.9);E(18,S(18,1)+1.25,soplo(),.5);E(19,.55,sello(),.8);E(19,1.55,tic(),1.3);E(20,.3,ronq(),.5);E(20,2.1,pop(300,1000,.12),1.0);E(20,2.5,glup(),.6)
# musica
def piz(m,g=1): x=caja(m+12,.5)*.25*g; y=stac(m,.22)*g; x[:len(y)]+=y; return x
RE=[50,57,53,57, 49,57,52,57, 48,57,53,57, 46,55,49,55]
q=0;k=0
while q<T0(3)-.05: P_(q,piz(RE[k%16]),.42); k%8==6 and P_(q+.13,piz(74+[0,3,1,-1][k//8%4]),.25); k+=1; q+=.27
for j,c in enumerate(((50,54,57,62),(55,59,62,66))): P_(T0(3,j*1.9),cuer(c,2.2,.1,.4,0,0,3000),.6)
q=T0(3);k=0
while q<T0(4)-.05: P_(q,piz([62,66,69,74,71,67,69,66][k%8]),.4); k+=1; q+=.2
P_(T0(4,1.5),caja(74),.3); P_(T0(4,2.0),caja(73),.3)
P_(T0(5),cuer((50,53,57),4.2,1,.4),.3)
q=T0(5);k=0
while q<T0(8)-.05:
  g=.28+.22*min(1,(q-T0(5))/10); P_(q,piz(RE[k%16]+(12 if k%8==7 else 0)),g); k%4==0 and P_(q,sweep(75,36,.3,7),.5); k+=1; q+=.25
P_(T0(7,S(7,1)),braam(26,1.5),.4)
q=T0(8);k=0
while q<T0(9)-.1: P_(q,caja([69,72,77,76,72,69,65,69][k%8]),.4); k%3==0 and P_(q,cuer((41+12,48+12),.5,.05,.2),.4); k+=1; q+=.3
P_(T0(9),sube(.35),.5); P_(T0(9,.35),braam(26,2.4),.8); P_(T0(9,.9),braam(25,2.0),.6)
P_(T0(10),cuer((38,50,56),4.2,.6,.4,7),.55); q=T0(10)
while q<T0(11,S(11,1))-.3: P_(q,reloj(),.6); P_(q,piz(38+int(q*2)%2),.35); q+=.5
P_(T0(11,S(11,1)-.15),cuer((62,66,69,74),1.9,.05,.5,0,0,3200),.7)
AC=[(50,57,62,66),(47,54,59,62),(43,50,59,62),(45,52,57,61)]
q=T0(12);k=0
while q<T0(16)-.1:
  c=AC[k//8%4]; P_(q,piz(c[[0,2,3,2,1,2,3,2][k%8]]+(12 if k%8 in(2,6) else 0)),.42); k%4==0 and P_(q,sweep(80,38,.25,8),.5); k%8==0 and P_(q,cuer(c,2.1,.2,.4),.25); k+=1; q+=.25
P_(T0(16),cuer((50,53,57),2.7,.3,.5),.4)
for j,m in enumerate((69,68,67,66)): P_(T0(16,S(16,1)+.25+j*.32),piz(m-12),.45)
q=T0(17);k=0
while q<T0(18)-.1: P_(q,piz([50,51,50,51,53,51,50,49][k%8]),.35); P_(q,reloj(),.4); k+=1; q+=.21
P_(T0(17),cuer((62,63),3.4,1.5,.1,9),.25)
q=T0(18,S(18,1)+.95);k=0
while q<T0(20,1.9):
  c=AC[k//8%4]; P_(q,piz(c[[0,2,3,2,1,3,2,3][k%8]]+12),.45); k%4==0 and P_(q,sweep(80,38,.25,8),.55); k%8==0 and P_(q,cuer(tuple(x+12 for x in c),2.1,.15,.4,0,0,2800),.4); k+=1; q+=.25
P_(T0(20,2.1),cuer((49,52,55),1.2,.05,.4,8),.4); P_(T0(20,2.9),piz(50),.6); P_(T0(20,2.9),piz(38),.6)
