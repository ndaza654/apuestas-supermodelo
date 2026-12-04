/* ===== Balance BB Boost: cuáles se acertaron y cómo (un combo principal por partido; datos: registro/balance_bb.json ← recoleccion/balance_bb.py) ===== */
const bbbPago=(p,st,bo)=>p.res==='cumplió'&&p.precio?st*p.precio+bo*st*(p.precio-1):0;
const bbbCop=v=>(v<0?'−':'')+'$'+Math.abs(Math.round(v)).toLocaleString('es-CO');
const bbbWilson=(k,n)=>{if(!n)return[0,0];const z=1.96,p=k/n,d=1+z*z/n,c=p+z*z/(2*n),a=z*Math.sqrt(p*(1-p)/n+z*z/(4*n*n));return[(c-a)/d,(c+a)/d]};
function bbbPartido(p){const nm=bbName(p.slug,p.j),ok=p.res==='cumplió';
 return`<details class="card" style="margin-bottom:8px;padding:10px 14px"><summary style="cursor:pointer;display:flex;gap:8px;align-items:center;flex-wrap:wrap"><b>${esc(nm)}</b><span class="xs mut">${esc(p.j)}</span><span class="sp" style="flex:1"></span>
  <span class="tag">${p.precio?'@'+f2(p.precio):'sin precio real'}</span><span class="tag">${p.ok} de ${p.n} patas</span>${p.jugada?'<span class="tag blue">la jugaste</span>':''}${p.rec?'':'<span class="tag warn">no recomendado</span>'}<span class="tag ${ok?'ok':'bad'}">${ok?'SE DIO ✓':'FALLÓ ✗'}</span></summary>
  <div style="margin-top:8px">${p.patas.map(x=>`<div class="leg"><div class="b sm"><span class="tag ${x.ok===true?'ok':x.ok===false?'bad':'warn'}" style="margin-right:6px">${x.ok===true?'✓':x.ok===false?'✗':'?'}</span>${esc(x.t)}${x.cuota?` <span class="xs mut">@${f2(x.cuota)}</span>`:''}</div><div class="xs mut">${esc(x.fam)}${x.lado!=='Otro'?' · '+esc(x.lado):''}${x.real?' · real: '+esc(x.real):''}</div></div>`).join('')}
  ${p.alt.length?`<div class="xs mut" style="margin-top:6px">Otras versiones del mismo partido (no cuentan como acierto): ${p.alt.map(a=>esc(a.tag.slice(0,40))+' '+(a.res==='cumplió'?'✓':'✗')).join(' · ')}</div>`:''}
  ${p.nota?`<div class="xs mut" style="margin-top:4px">${esc(p.nota)}</div>`:''}</div></details>`}
PAGES.bbbalance={render(){const B=DB.BBB;
 if(!B||!B.partidos)return`<h1>Balance BB Boost</h1><div class="card"><div class="empty">Todavía no hay balance de BB Boost (correr <code>python3 recoleccion/balance_bb.py</code>).</div></div>`;
 const st=+getp('f.bbs',10000)||10000,bo=B.boost,V=B.partidos.filter(p=>p.elegible&&(p.res==='cumplió'||p.res==='falló')),
  F=V.filter(p=>{const r=getp('f.bbr',''),j=getp('f.bbj',''),m=getp('f.bbm','');return(!r||(r==='ok'?p.res==='cumplió':r==='mal'?p.res==='falló':r==='una'?(p.res==='falló'&&p.fal===1):p.jugada))&&(!j||p.j===j)&&(!m||p.patas.some(x=>x.fam===m))}).sort((a,b)=>a.j<b.j?1:a.j>b.j?-1:0);
 const sum=L=>{const cp=L.filter(p=>p.precio),inv=cp.length*st,ret=cp.reduce((s,p)=>s+bbbPago(p,st,bo),0),ret0=cp.reduce((s,p)=>s+bbbPago(p,st,0),0);return{n:L.length,g:L.filter(p=>p.res==='cumplió').length,np:cp.length,inv,ret,net:ret-inv,roi:inv?ret/inv-1:null,roi0:inv?ret0/inv-1:null}};
 const T=sum(V),ci=bbbWilson(T.g,T.n),A=B.agregados;
 const dias=[...new Set(V.map(p=>p.j))].sort();let acc=0;
 const filasDia=dias.map(j=>{const s=sum(V.filter(p=>p.j===j));acc+=s.net;return`<tr><td>${esc(j)}</td><td class="num">${s.g} de ${s.n}</td><td class="num">${s.np?bbbCop(s.net):'–'}</td><td class="num"><b>${bbbCop(acc)}</b></td></tr>`}).join('');
 const mercs=[...new Set(V.flatMap(p=>p.patas.map(x=>x.fam)))].sort();
 const pt=Object.entries(A.patas).filter(([k,v])=>v.n>=5).sort((a,b)=>b[1].n-a[1].n);
 const bar=r=>`<div style="background:var(--line);border-radius:3px;height:8px;width:110px;display:inline-block;vertical-align:middle"><div style="background:${r>=0.65?'var(--ok)':r>=0.5?'var(--warn)':'var(--bad)'};height:8px;border-radius:3px;width:${Math.round(r*110)}px"></div></div>`;
 const ganados=V.filter(p=>p.res==='cumplió').sort((a,b)=>a.j<b.j?1:-1);
 const una=V.filter(p=>p.res==='falló'&&p.fal===1);
 const pd=A.perdidos,cal=A.calibracion,rc=A.recomendados,nr=A.no_recomendados;
 return`<h1>Balance BB Boost</h1>
 <p class="mut">Todas las BB Boost <b>principales</b> que te envié, un combo por partido (las alternativas y variantes no cuentan como acierto: se cuenta por partido). Cada pata calificada con el resultado real. Con stake plano de <b>${bbbCop(st)}</b> por partido y el +${Math.round(bo*100)} % del boost sobre la ganancia neta.</p>
 <div class="chips" style="margin-bottom:10px"><span class="xs mut" style="margin-right:6px">Stake por partido</span>${chip('f.bbs','5000','$5.000')}${chip('f.bbs','10000','$10.000')}${chip('f.bbs','20000','$20.000')}</div>
 <div class="grid g4">
  <div class="card"><div class="xs mut">Partidos con BB</div><div class="num b" style="font-size:28px">${T.n}</div><div class="xs mut">${T.np} con precio real leído</div></div>
  <div class="card"><div class="xs mut">Se dieron</div><div class="num b" style="font-size:28px;color:var(--ok)">${T.g} <span style="font-size:16px">(${pc(T.g/T.n,0)})</span></div><div class="xs mut">intervalo 95 %: ${pc(ci[0],0)} a ${pc(ci[1],0)} · equilibrio ≈ ${pc(cal.p_equilibrio_media,0)}</div></div>
  <div class="card"><div class="xs mut">Balance con stake plano</div><div class="num b" style="font-size:28px;color:${T.net>=0?'var(--ok)':'var(--bad)'}">${bbbCop(T.net)}</div><div class="xs mut">invertido ${bbbCop(T.inv)} · ROI ${T.roi==null?'–':bbSg(T.roi)}</div></div>
  <div class="card"><div class="xs mut">Sin el boost</div><div class="num b" style="font-size:28px;color:${T.roi0>=0?'var(--ok)':'var(--bad)'}">${T.roi0==null?'–':bbSg(T.roi0)}</div><div class="xs mut">el boost suma ${T.roi==null?'–':Math.round((T.roi-T.roi0)*100)} puntos de ROI</div></div></div>
 <div class="note warn">${esc(B.nota)} Con ${T.n} partidos el intervalo es ancho: el ROI sube o baja mucho con uno o dos aciertos de precio alto. Los partidos sin precio real leído (${T.n-T.np}) cuentan en el acierto pero no en la plata (el producto de cuotas sobrestima el precio). El «+25 %» es un supuesto; algún cupón trajo +50 % o el boost apagado.</div>

 <h2 style="margin:20px 0 6px">¿Cuáles se acertaron y cómo?</h2>
 <p class="sm mut">Los ${ganados.length} que se dieron, con cada pata y el valor real. Lo que se repite: ${(()=>{const c={};ganados.forEach(p=>p.patas.forEach(x=>{c[x.fam]=(c[x.fam]||0)+1}));return Object.entries(c).sort((a,b)=>b[1]-a[1]).slice(0,4).map(([k,v])=>esc(k)+' ('+v+')').join(', ')})()}.</p>
 ${ganados.map(bbbPartido).join('')}

 <h2 style="margin:20px 0 6px">Cómo se pierden</h2>
 <div class="grid g3"><div class="card"><div class="xs mut">Perdidos</div><div class="num b" style="font-size:26px">${pd.n}</div></div>
  <div class="card"><div class="xs mut">Cayeron por UNA sola pata</div><div class="num b" style="font-size:26px;color:var(--warn)">${pd.una_pata} <span style="font-size:15px">(${pc(pd.una_pata/pd.n,0)})</span></div><div class="xs mut">${Object.entries(pd.familia_de_la_unica_pata).map(([k,v])=>esc(k)+' '+v).join(' · ')}</div></div>
  <div class="card"><div class="xs mut">Por 2 patas / por 3 o más</div><div class="num b" style="font-size:26px">${pd.dos_patas} / ${pd.tres_mas}</div></div></div>
 <details style="margin-top:8px"><summary class="b sm" style="cursor:pointer">Ver los ${una.length} que cayeron por una sola pata (la pata que falló y su valor real)</summary>
  <div class="tbl"><table><thead><tr><th>Partido</th><th>Pata que falló</th><th>Real</th><th class="r">Precio</th></tr></thead><tbody>${una.sort((a,b)=>a.j<b.j?1:-1).map(p=>{const x=p.patas.find(y=>y.ok===false);return`<tr><td>${esc(bbName(p.slug,p.j))}<div class="xs mut">${esc(p.j)}</div></td><td>${esc(x.t)}</td><td>${esc(x.real||'–')}</td><td class="num r">${p.precio?f2(p.precio):'–'}</td></tr>`}).join('')}</tbody></table></div></details>

 <h2 style="margin:20px 0 6px">Qué patas acertaron más (todas las patas de los principales)</h2>
 <div class="tbl"><table><thead><tr><th>Familia · lado</th><th>Acertó</th><th>%</th><th></th></tr></thead><tbody>${pt.map(([k,v])=>`<tr><td>${esc(k)}</td><td class="num">${v.ok} de ${v.n}</td><td class="num">${pc(v.acierto,0)}</td><td>${bar(v.acierto)}</td></tr>`).join('')}</tbody></table></div>
 <p class="xs mut">Total de patas: ${A.patas_total.ok} de ${A.patas_total.n} (${pc(A.patas_total.ok/A.patas_total.n,0)}). Solo filas con 5+ patas. Una BB de 3 patas con cada pata al ${pc(A.patas_total.ok/A.patas_total.n,0)} acierta ≈ ${pc(Math.pow(A.patas_total.ok/A.patas_total.n,3),0)}; de 4 patas ≈ ${pc(Math.pow(A.patas_total.ok/A.patas_total.n,4),0)}: por eso pesa tanto cada pata.</p>

 <div class="grid g2" style="margin-top:14px">
  <div class="card"><h3 style="margin:0 0 6px">Por número de patas</h3><div class="tbl"><table><thead><tr><th>Patas</th><th>Se dieron</th><th class="r">ROI</th></tr></thead><tbody>${Object.entries(A.por_patas).map(([k,v])=>`<tr><td>${k}</td><td class="num">${v.ganados} de ${v.partidos}</td><td class="num r">${v.roi==null?'–':bbSg(v.roi)}</td></tr>`).join('')}</tbody></table></div></div>
  <div class="card"><h3 style="margin:0 0 6px">Por precio real</h3><div class="tbl"><table><thead><tr><th>Precio</th><th>Se dieron</th><th class="r">ROI</th></tr></thead><tbody>${Object.entries(A.por_precio).map(([k,v])=>`<tr><td>${esc(k)}</td><td class="num">${v.ganados} de ${v.partidos}</td><td class="num r">${v.roi==null?'–':bbSg(v.roi)}</td></tr>`).join('')}</tbody></table></div></div>
  <div class="card"><h3 style="margin:0 0 6px">Recomendados vs no recomendados</h3><div class="tbl"><table><thead><tr><th></th><th>Se dieron</th><th class="r">ROI</th></tr></thead><tbody><tr><td>Recomendados</td><td class="num">${rc.ganados} de ${rc.partidos}</td><td class="num r">${rc.roi==null?'–':bbSg(rc.roi)}</td></tr><tr><td>No recomendados (menos de 2 de 3 patas con «cumple», etc.)</td><td class="num">${nr.ganados} de ${nr.partidos}</td><td class="num r">${nr.roi==null?'–':bbSg(nr.roi)}</td></tr></tbody></table></div></div>
  <div class="card"><h3 style="margin:0 0 6px">Calibración de mi p prudente</h3><div class="sm">En ${cal.n} partidos con p guardada: mi p media fue <b>${pc(cal.p_prudente_media,0)}</b>, se dieron <b>${pc(cal.acierto,0)}</b> y el equilibrio del boost es ≈ ${pc(cal.p_equilibrio_media,0)}. ${cal.acierto>cal.p_prudente_media?'Fui prudente (se dieron más de lo que decía).':'Fui optimista.'}</div><div class="xs mut" style="margin-top:6px">Las que jugaste tú: ${A.jugadas.ganados} de ${A.jugadas.partidos} (${A.jugadas.roi==null?'–':bbSg(A.jugadas.roi)}). Todas las versiones (principales + alternativas): ${A.todas_las_variantes.ganados} de ${A.todas_las_variantes.combos}: no se cuentan como aciertos independientes porque caen juntas.</div></div></div>

 <h2 style="margin:20px 0 6px">Por día (acumulado)</h2>
 <div class="tbl"><table><thead><tr><th>Jornada</th><th>Se dieron</th><th class="r">Día</th><th class="r">Acumulado</th></tr></thead><tbody>${filasDia}</tbody></table></div>

 <h2 style="margin:20px 0 6px">Todos los partidos</h2>
 <div class="card"><div class="chips">${chip('f.bbr','','Todos',V.length)}${chip('f.bbr','ok','Se dieron ✓',T.g)}${chip('f.bbr','mal','Fallaron ✗',T.n-T.g)}${chip('f.bbr','una','Cayeron por una pata',una.length)}${chip('f.bbr','jug','Las que jugaste',A.jugadas.partidos)}</div>
  <div class="chips" style="margin-top:6px"><span class="xs mut" style="margin-right:6px">Con una pata de</span>${chip('f.bbm','','Cualquiera')}${mercs.map(m=>chip('f.bbm',m,esc(m))).join('')}</div>
  <div class="chips" style="margin-top:6px"><span class="xs mut" style="margin-right:6px">Jornada</span>${chip('f.bbj','','Todas')}${dias.map(j=>chip('f.bbj',j,esc(j.slice(5)))).join('')}</div></div>
 <div style="margin-top:10px"><div class="xs mut" style="margin-bottom:6px">${F.length} partidos</div>${F.map(bbbPartido).join('')||'<div class="empty">Ninguno con esos filtros.</div>'}</div>
 <div class="note" style="margin-top:14px"><b>Qué aprender (pistas, no leyes: n pequeño):</b> ${(()=>{const g=k=>A.patas[k];const L=[];
  const f=(k,t)=>g(k)&&g(k).n>=8&&L.push(t(g(k)));
  f('Córners · Menos',v=>`córners Menos acertó solo ${v.ok} de ${v.n} (${pc(v.acierto,0)}): la pata más floja`);
  f('Córners · Más',v=>`córners Más ${v.ok} de ${v.n}`);
  f('Goles · Más',v=>`goles Más ${v.ok} de ${v.n} (${pc(v.acierto,0)})`);
  f('Remates · Más',v=>`remates Más ${v.ok} de ${v.n} (${pc(v.acierto,0)})`);
  f('Tarjetas · Menos',v=>`tarjetas Menos ${v.ok} de ${v.n}`);
  f('Fueras de juego · Menos',v=>`fueras de juego Menos ${v.ok} de ${v.n}`);
  return L.join('; ')+'. '})()}${pd.una_pata} de ${pd.n} perdidos cayeron por una pata: sirve más escoger la línea una unidad más segura en la pata de menor margen que añadir patas. Mira la tarjeta «Por precio real»: los precios 5,0–5,4 han rendido mejor que los altos (menos patas, más probabilidad).</div>
 <p class="xs mut" style="margin-top:10px">Fuente: <code>jornadas/*/bb/bb_boost_resumen.json</code> (patas calificadas con <code>calificar_bb.py</code>) → <code>registro/balance_bb.json</code>. Los combos «cupón propio» y misiones quedan fuera; el partido que no llegó a 5,00 también. Los Bet Builder son parte de lo que enviaste «a criterio» y se mide en cada balance.</p>`}};
