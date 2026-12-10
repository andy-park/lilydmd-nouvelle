const b=document.querySelector('.menu-toggle'),n=document.querySelector('nav');b.addEventListener('click',()=>{b.setAttribute('aria-expanded',String(n.classList.toggle('open')))});n.addEventListener('click',e=>{if(e.target.closest('a')){n.classList.remove('open');b.setAttribute('aria-expanded','false')}});

// Close the disclosure menu with Escape and restore focus.
document.addEventListener('keydown',event=>{if(event.key==='Escape'&&n.classList.contains('open')){n.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus();}});
const desktop=window.matchMedia('(min-width:1101px)');desktop.addEventListener('change',event=>{if(event.matches){n.classList.remove('open');b.setAttribute('aria-expanded','false');}});

(()=>{const faq=document.querySelector('#patients');if(faq)faq.querySelectorAll('details').forEach(d=>d.addEventListener('toggle',()=>{if(d.open)faq.querySelectorAll('details[open]').forEach(other=>{if(other!==d)other.open=false})}));})();
