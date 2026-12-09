// theme 'cream' (Rocco, 9 Dec 2026): the VCAA % is a small tile in the title bar, next to the VCAA source pill
document.querySelectorAll('.slide .zstat').forEach(t=>{const sl=t.closest('.slide'),bar=sl&&sl.querySelector('.bar');if(!bar)return;
  const b=t.querySelector('b');t.classList.add('ztile');t.innerHTML='';const c=document.createElement('span');c.className='zpcl';c.textContent='answered correctly';t.append(b,c);
  const sub=bar.querySelector('.sub');sub?sub.after(t):bar.append(t)});
// three stacked cards in the working column (Rocco, 9 Dec): Key idea · Working · Answer
document.querySelectorAll('.slide .zw').forEach(w=>{const ki=w.querySelector(':scope>.ki');if((!ki&&!w.closest('.k-apk,.k-dn,.k-exit,.k-ex,.k-yt,.twos'))||w.querySelector('.final.zpa'))return;
  const sts=[...w.children].filter(e=>e.classList.contains('st')&&!e.classList.contains('final')&&!e.classList.contains('zdis')&&!e.classList.contains('ztrap')&&!e.classList.contains('zcasc'));
  const fin=w.querySelector(':scope>.st.final');const work=fin?sts.filter(e=>e.compareDocumentPosition(fin)&Node.DOCUMENT_POSITION_FOLLOWING):sts;
  if(!work.length)return;const c=document.createElement('div');c.className='zworkc';const h=document.createElement('div');h.className='zwh';h.textContent='Working';c.append(h);
  work[0].before(c);work.forEach(e=>c.append(e))});
// Do Now and exit tasks: the Key idea is the first click (retrieval first: Rocco, 9 Dec)
document.querySelectorAll('.slide.k-ex .ki .kb,.slide.k-yt .ki .kb,.slide.k-dn .ki .kb,.slide.k-exit .ki .kb,.slide.k-apk .ki .kb,.slide.twos .ki .kb,.slide.zabc .ki .kb').forEach(kb=>kb.classList.add('st','zkis'));
// question stem: each sentence its own short paragraph (Rocco, 9 Dec)
document.querySelectorAll('.slide .zq br').forEach(b=>{const s=document.createElement('span');s.className='zgap';b.replaceWith(s)});
// new learning: consecutive labelled steps (.zwl) go in a 'How to' card (Rocco, 9 Dec)
document.querySelectorAll('.slide .col').forEach(col=>{const L=[...col.querySelectorAll(':scope>.st.zwl')];if(!L.length)return;const c=document.createElement('div');c.className='zworkc';const h=document.createElement('div');h.className='zwh';h.textContent='Step by step';c.append(h);L[0].before(c);L.forEach(e=>c.append(e))});
// Working card: labels ('Start with the formula', 'Substitute') left-aligned with an arrow, then the maths with every = lined up (Rocco, 9 Dec)
document.querySelectorAll('.zworkc>.st').forEach(st=>{const lab=document.createElement('span');lab.className='zlab';const m=document.createElement('span');m.className='zm';
  const f=st.firstChild;let mm;if(f&&f.nodeType===3&&(mm=/^([^:]{1,28}):\s*([\s\S]*)$/.exec(f.textContent))){lab.textContent=mm[1]+' →';if(mm[2])f.textContent=mm[2];else f.remove()}
  while(st.firstChild)m.append(st.firstChild);st.append(lab,m)});
(()=>{const align=()=>document.querySelectorAll('.slide.on:not(.noalign) .zworkc').forEach(c=>{if(!c.offsetWidth)return;const L=[...c.querySelectorAll(':scope>.st')];
  const labs=L.map(s=>s.querySelector(':scope>.zlab'));labs.forEach(l=>l.style.width='auto');
  const sc=c.offsetWidth/(c.getBoundingClientRect().width||1);const lw=Math.max(0,...labs.map(l=>l.textContent?l.getBoundingClientRect().width*sc:0));labs.forEach(l=>l.style.width=lw+'px');
  const ms=L.map(s=>s.querySelector(':scope>.zm'));ms.forEach(m=>m.style.marginLeft='0px');
  const xs=ms.map(m=>{const e=[...m.querySelectorAll('.katex-html .mrel')].find(q=>q.textContent.trim()==='=');return e?(e.getBoundingClientRect().left-m.getBoundingClientRect().left)*sc:null});
  const ok=xs.filter(x=>x!==null);if(ok.length<2)return;const mx=Math.max(...ok);ms.forEach((m,k)=>{if(xs[k]!==null)m.style.marginLeft=(mx-xs[k])+'px'})});
  const run=()=>{align();setTimeout(align,300)};addEventListener('load',run);document.fonts&&document.fonts.ready.then(run);setTimeout(run,1200);addEventListener('resize',run);
  let mo=0;new MutationObserver(()=>{if(mo)return;mo=1;setTimeout(()=>{mo=0;align();setTimeout(align,250)},30)}).observe(document.body,{subtree:true,attributes:true,attributeFilter:['class']})})();
// cards appear one at a time (Rocco, 9 Dec): click → empty card (ask the class), click → its contents
document.querySelectorAll('.slide.k-ex .ki,.slide.k-yt .ki,.slide.k-dn .ki,.slide.k-exit .ki,.slide.k-apk .ki,.slide.zabc .ki').forEach(k=>{if(!k.closest('.zw')&&k.querySelector('.kb.zkis'))k.classList.add('st','zshell')});
document.querySelectorAll('.slide.k-ex .st.final,.slide.k-yt .st.final,.slide.k-apk .st.final,.slide.zabc .st.final').forEach(f=>f.classList.add('zfin1'));
document.querySelectorAll('.slide.k-ex .zw,.slide.k-yt .zw,.slide.k-dn .zw,.slide.k-exit .zw,.slide.k-apk .zw,.slide.twos .zw').forEach(w=>{const ki=w.querySelector(':scope>.ki');if(ki&&!ki.querySelector('.kb.zkis'))return;
  [ki,w.querySelector(':scope>.zworkc')].forEach(c=>c&&c.classList.add('st','zshell'));
  const f=w.querySelector(':scope>.st.final');if(f)f.classList.add('zfin1')});
