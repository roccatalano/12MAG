// theme 'cream' (Rocco, 9 Dec 2026): the VCAA % tile sits top right of the exam question itself, not in the working column
document.querySelectorAll('.slide .zstat').forEach(t=>{const sl=t.closest('.slide'),q=sl&&sl.querySelector('.zq');if(!q)return;
  const b=t.querySelector('b');t.classList.add('ztile');t.innerHTML='';const k=document.createElement('span');k.className='zk';k.textContent='VCAA';
  const c=document.createElement('span');c.className='zc2';c.textContent='answered correctly';t.append(k,b,c);
  const row=document.createElement('div');row.className='zqrow';q.parentNode.insertBefore(row,q);row.append(q,t)});
