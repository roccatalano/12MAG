// lib/assoc (Chapter 2): sl:id shows a scatterplot's line, sx:id shows its points (build=True), sxi:id:a-b shows points a..b,
// sa:id the direction arrow. hl:id:k,k[:b|g] outlines / highlights any [data-i] part (points, bars, boxplot parts, stem leaves, axis titles).
// pm:id:g / pq:id:g show a group's median / IQR marker (parallel dot plots, parallel boxplots; g = 0,1 or 'all'); pg:id:g shows a built group.
// Table fills (tf), row highlights (hr), bars (ax / bg / lg) are done by lib/cat.js; cell highlights (tc) by core.js.
(function(){function za(sl){sl.querySelectorAll('svg.zsc .zsl,svg.zsc.zbuild .zsp,svg.zsc .zpt,.zsa,.zpm,.zpiq,.zpgb,.zrep2 [data-f],.zshow').forEach(e=>e.classList.remove('on'));
 sl.querySelectorAll('.zhl').forEach(e=>e.classList.remove('zhl','zhl-b','zhl-g'));
 const grp=(el,sel,x)=>{(x==='all'?[...el.querySelectorAll(sel)]:x.split(',').map(g=>el.querySelector(`${sel}[data-g="${g}"]`))).forEach(e=>e&&e.classList.add('on'))};
 sl.querySelectorAll('.st[data-do].show').forEach(s=>s.dataset.do.split(' ').forEach(a=>{const [op,id,x,y]=a.split(':');const el=document.getElementById(id);if(!el)return;
  if(op==='sl')el.querySelector('.zsl')?.classList.add('on');
  if(op==='sx')el.querySelector('.zsp')?.classList.add('on');
  if(op==='sxi'){const [p,q]=x.split('-').map(Number);el.querySelectorAll('.zpt').forEach(c=>{const i=+c.dataset.i;if(i>=p&&i<=(isNaN(q)?p:q))c.classList.add('on')})}
  if(op==='sa')el.querySelector('.zsa')?.classList.add('on');
  if(op==='sh')el.classList.add('on');
  if(op==='pm')grp(el,'.zpm',x);if(op==='pq')grp(el,'.zpiq',x);if(op==='pg')grp(el,'.zpgb',x);
  if(op==='hl')x.split(',').forEach(k=>el.querySelectorAll(`[data-i="${k}"]`).forEach(e=>{e.classList.add('zhl');if(y)e.classList.add('zhl-'+y)}));
  if(op==='tf'&&el.classList.contains('zrep2'))x.split(',').forEach(k=>el.querySelector(`[data-f="${k}"]`)?.classList.add('on'))}))}
 document.querySelectorAll('.slide.z').forEach(za);
 new MutationObserver(ms=>{const seen=new Set();ms.forEach(m=>{const t=m.target;if(t.classList&&t.classList.contains('st')){const sl=t.closest('.slide.z');if(sl&&!seen.has(sl)){seen.add(sl);za(sl)}}})}).observe(document.body,{subtree:true,attributes:true,attributeFilter:['class']});})();
