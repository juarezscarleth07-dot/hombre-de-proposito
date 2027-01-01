// ---------- composicion
let D=null,cur=-1,upd; const META=window.META;
window.frame=(i,t,g)=>{if(cur!=i){cur=i;R.renderLists.dispose();upd=B[i]()} const m=META.S[i]; const s=upd(t,m.d,m.P); R.render(s,cam); X.globalCompositeOperation='source-over';X.globalAlpha=1;X.filter='none';X.drawImage(R.domElement,0,0,W,H);
 Y.globalCompositeOperation='source-over';Y.drawImage(OUT,0,0,SM.width,SM.height);Y.globalCompositeOperation='multiply';Y.drawImage(SM,0,0);Y.globalCompositeOperation='source-over';X.globalCompositeOperation='screen';X.globalAlpha=.36;X.imageSmoothingQuality='high';X.drawImage(SM,0,0,W,H);X.globalAlpha=.2;X.drawImage(SM,-W*.06,-H*.04,W*1.12,H*1.08);X.globalAlpha=1;X.globalCompositeOperation='source-over';
 const v=X.createRadialGradient(W/2,H*.47,W*.5,W/2,H*.5,H*.66);v.addColorStop(0,'rgba(0,0,8,0)');v.addColorStop(1,'rgba(0,0,8,.62)');X.fillStyle=v;X.fillRect(0,0,W,H);
 const z=max(0,1-t/.1)*.0+ (i==0?max(0,1-t/.4):0); if(z>0){X.fillStyle=`rgba(0,0,0,${z})`;X.fillRect(0,0,W,H)}
 const w=META.C.find(q=>q[0]<=g&&g<q[1]); if(w){const k=.86+.14*ou((g-w[0])*12),f=W*.096*k;X.font=`800 ${f}px Poppins, sans-serif`;X.textAlign='center';X.textBaseline='middle';X.lineJoin='round';X.lineWidth=f*.24;X.strokeStyle='rgba(8,8,16,.96)';X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=f*.25;X.strokeText(w[2],W/2,H*.69);X.shadowBlur=0;X.fillStyle=w[3]||'#fff';X.fillText(w[2],W/2,H*.69)}
 const q9=META.rotulo; if(q9&&i==q9.plano&&t>q9.desde){const k=ou((t-q9.desde)*3);X.globalAlpha=k;X.font=`900 ${W*(q9.tam||.17)}px Poppins`;X.textAlign='center';X.lineWidth=W*.03;X.strokeStyle='#0b0616';X.strokeText(q9.texto,W/2,H*.16);X.fillStyle=q9.color||'#8ff0ff';X.fillText(q9.texto,W/2,H*.16);X.globalAlpha=1}
 return OUT.toDataURL('image/jpeg',.93).slice(23)}; window.listo=true;
