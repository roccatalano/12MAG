// theme 'cream' (Rocco, 9 Dec 2026): the VCAA % is a small tile in the title bar, next to the VCAA source pill
document.querySelectorAll('.slide .zstat').forEach(t=>{const sl=t.closest('.slide'),bar=sl&&sl.querySelector('.bar');if(!bar)return;
  const b=t.querySelector('b');t.classList.add('ztile');t.innerHTML='';const c=document.createElement('span');c.className='zpcl';c.textContent='answered correctly';t.append(b,c);
  const sub=bar.querySelector('.sub');sub?sub.after(t):bar.append(t)});
// three stacked cards in the working column (Rocco, 9 Dec): Key idea · Working · Answer
document.querySelectorAll('.slide .zw').forEach(w=>{const ki=w.querySelector(':scope>.ki');if(!ki)return;
  const sts=[...w.children].filter(e=>e.classList.contains('st')&&!e.classList.contains('final')&&!e.classList.contains('zdis')&&!e.classList.contains('ztrap'));
  const fin=w.querySelector(':scope>.st.final');const work=fin?sts.filter(e=>e.compareDocumentPosition(fin)&Node.DOCUMENT_POSITION_FOLLOWING):sts;
  if(!work.length)return;const c=document.createElement('div');c.className='zworkc';const h=document.createElement('div');h.className='zwh';h.textContent='Working';c.append(h);
  work[0].before(c);work.forEach(e=>c.append(e))});
// Do Now and exit tasks: the Key idea is the first click (retrieval first: Rocco, 9 Dec)
document.querySelectorAll('.slide.k-dn .zw>.ki .kb,.slide.k-exit .zw>.ki .kb').forEach(kb=>kb.classList.add('st','zkis'));
// question stem: each sentence its own short paragraph (Rocco, 9 Dec)
document.querySelectorAll('.slide .zq br').forEach(b=>{const s=document.createElement('span');s.className='zgap';b.replaceWith(s)});
// Working card: line up the = signs down the page (Rocco, 9 Dec)
(()=>{const align=()=>document.querySelectorAll('.slide.on .zworkc').forEach(c=>{if(!c.offsetWidth)return;const L=[...c.querySelectorAll(':scope>.st')];L.forEach(s=>s.style.removeProperty('margin-left'));
  const sc=c.offsetWidth/(c.getBoundingClientRect().width||1);
  const xs=L.map(s=>{const e=[...s.querySelectorAll('.katex-html .mrel')].find(m=>m.textContent.trim()==='=');return e?(e.getBoundingClientRect().left-s.getBoundingClientRect().left)*sc:null});
  const ok=xs.filter(x=>x!==null);if(ok.length<2)return;const mx=Math.max(...ok);
  L.forEach((s,k)=>{if(xs[k]!==null)s.style.setProperty('margin-left',(mx-xs[k])+'px','important')})});
  const run=()=>{align();setTimeout(align,300)};addEventListener('load',run);document.fonts&&document.fonts.ready.then(run);setTimeout(run,1200);addEventListener('resize',()=>{document.querySelectorAll('.zworkc').forEach(c=>delete c.dataset.eq);run()});
  let mo=0;new MutationObserver(()=>{if(mo)return;mo=1;setTimeout(()=>{mo=0;align();setTimeout(align,250)},30)}).observe(document.body,{subtree:true,attributes:true,attributeFilter:['class']})})();
