// theme 'cream' (Rocco, 9 Dec 2026): the VCAA % is a small tile in the title bar, next to the VCAA source pill
document.querySelectorAll('.slide .zstat').forEach(t=>{const sl=t.closest('.slide'),bar=sl&&sl.querySelector('.bar');if(!bar)return;
  const b=t.querySelector('b');t.classList.add('ztile');t.innerHTML='';const c=document.createElement('span');c.className='zpcl';c.textContent='answered correctly';t.append(b,c);
  const sub=bar.querySelector('.sub');sub?sub.after(t):bar.append(t)});
