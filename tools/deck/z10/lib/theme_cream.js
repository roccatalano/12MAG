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
