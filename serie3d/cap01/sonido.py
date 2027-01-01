# A(plano_desde,plano_hasta,ambiente,vol)  E(plano,segundo,efecto(),vol)  P_(segundo_global,sonido,vol)  T0(plano,seg)=segundo global  S(plano,frase)=inicio de la frase. Planos desde 0.
A(0,2,'gente',.7);A(3,3,'nada',0);A(4,5,'viento',1);A(6,6,'viento',1.1);A(7,7,'gente',.8);A(8,8,'cueva',.5);A(9,11,'noche',.55);A(12,13,'viento',1.3);A(14,18,'cueva',1.3)
E(0,.05,brillo(),.5);E(0,.3,pasos(8,.4),.4);E(1,1.2,brillo(),.7);E(2,.02,impacto(),.9);E(3,.5,pluma(),.5);E(3,1.0,tic(),.6);E(3,1.3,golpe(),.5);E(4,.1,subida(),.5);E(4,1.7,brillo(),.5);E(5,.3,soplo(),.5);E(5,1.2,soplo(),.5);E(5,2.1,soplo(),.5)
E(6,.0,coro(),1.1);E(6,S(6,1),subida(),.4);E(6,S(6,1)+.1,impacto(),.8);E(7,.2,risa(),1.1);E(8,.35,golpe(),.8);E(8,1.45,puerta(),1.2);E(8,1.5,impacto(),.7);E(8,S(8,1)+.2,corazon(),.9);E(8,S(8,1)+1.1,corazon(),.9);E(9,.1,campana(),.25);E(10,S(10,1)+.5,brillo(),.5);E(10,S(10,1)+.2,coro(),.5)
E(11,S(11,1)-.5,subida(),.7);E(11,S(11,1),impacto(),1.3);E(12,.85,chisp(.5),.8);E(12,1.3,chisp(.6),.9);E(12,1.95,apagon(),1.2);E(13,.1,apagon(),1.2)
for k in range(6): E(13,.35+k*.2,golpe(),.55-.05*k)
E(14,.1,trueno(),.9);E(14,1.2,grunido(),1.0);E(14,S(14,1)+.1,rugido(),1.0);E(15,.25,golpe(),.9);E(15,S(15,1)-.1,impacto(),1.1);E(16,.0,corazon(),.45);E(16,1.3,corazon(),1.0);E(16,1.15,toque(),.6);E(17,0,encend(),1.0);E(17,.5,coro(),1.3);E(17,.6,impacto(),1.2);E(17,.7,brillo(),.9);E(17,1.0,soplo(),.8);E(18,1.15,rugido(),1.3);E(18,1.15,impacto(),1.3)
# 1) nana siniestra, acordes menores
NA=[74,81,77,81, 73,79,76,79, 74,81,77,84, 82,81,76,73]
k=0; q=.15
while q<T0(6): P_(q,caja(NA[k%16]),.34); k+=1; q+=.45
for a,b,c in((0,7.37,(38,50,57)),(7.37,13.13,(34,46,53)),(13.13,17.2,(33,45,52)),(22.1,29.7,(38,50,56)),(29.7,38.1,(34,46,53,62))): P_(a,cuer(c,b-a+.6),.42)
# 2) pulso que crece
pa=[50,50,53,50,56,50,53,49]; k=0; q=7.37
while q<T0(11,S(11,1))-.35:
  g=.18+.30*min(1,(q-7.37)/12); 
  if 29.7<q<36: g*=.35
  P_(q,stac(pa[k%8]+(12 if k%16>11 else 0)),g); 
  if k%4==0 and not 29.7<q<36: P_(q,sweep(75,36,.35,7),.55)
  k+=1; q+=.25
P_(17,cuer((50,57,62,65,69),5.2,.5,.8),.55); P_(T0(6,S(6,1)),braam(26),.5)
P_(T0(8,1.45),braam(25),.55)
q=29.8; k=0
while q<37.6: P_(q,caja([70,74,77,81,79,77,74,72][k%8]),.3); k+=1; q+=.5
# 3) hasta ayer: silencio y golpe
a=T0(11,S(11,1)); P_(a-1.5,sube(1.5),.55); P_(a,susto(1.1),.55); P_(a,braam(25,2.2),.7)
q=T0(12)
while q<T0(12,1.9): P_(q,reloj(),.75); q+=.45
P_(T0(12),cuer((61,62,63),2.1,1.2,.1,11),.38); P_(T0(12,1.95),braam(24,2.6),.75)
for j in range(3): P_(T0(13,.1+.7*j),braam(26-j,1.6),.6)
# 4) algo sube
P_(T0(14),cuer((49,50,55,56),T0(15)-T0(14)+.2,1.5,.1,9,7,1500),.75); P_(T0(14,1.6),sube(T0(15)-T0(14)-1.6),.7)
for j in range(4): P_(T0(14,.2+.9*j),caja([74,73,68,67][j],2.2),.4)
P_(T0(15,.02),susto(1.3),.6); P_(T0(15,.3),cuer((38,44,50),4.6,.6,.5,6),.6)
P_(T0(15,S(15,1)-.15),braam(25,1.9),.65); P_(T0(16),cuer((74,75),1.9,.8,.2,8),.22)
# 5) la luz
P_(T0(17),cuer((38,50,57,62,65,69,74),3.5,.25,.25,0,0,3200),1.0); q=T0(17,.1);k=0
while q<T0(18)-.05: P_(q,stac([62,69,74,69,77,74,69,65][k%8],.3),.5); k%2==0 and P_(q,sweep(85,36,.3,7),.7); k+=1; q+=.1875
# 6) final de susto
P_(T0(18),cuer((37,38,44),1.2,.1,.05,12),.6); P_(T0(18,.2),sube(.95),.6); P_(T0(18,1.15),susto(1.9),1.0); P_(T0(18,1.15),braam(23,1.95),1.0)
