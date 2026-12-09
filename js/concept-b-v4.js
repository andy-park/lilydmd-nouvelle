const b=document.querySelector('.menu-toggle'),n=document.querySelector('nav');b.addEventListener('click',()=>{b.setAttribute('aria-expanded',String(n.classList.toggle('open')))});n.addEventListener('click',e=>{if(e.target.closest('a')){n.classList.remove('open');b.setAttribute('aria-expanded','false')}});

document.getElementById('demo-submit').addEventListener('click',()=>{if(!document.querySelector('input[name="demo-urgent"]:checked')||!document.getElementById('demo-ack').checked){document.getElementById('demo-status').textContent=document.documentElement.lang==='ko'?'긴급 여부를 선택하고 예약 안내를 확인해 주세요.':'Select an urgency option and acknowledge the appointment notice.';return;}document.getElementById('demo-status').textContent=document.documentElement.lang==='ko'?'테스트가 완료되었습니다. 실제 예약 요청은 전송되지 않았습니다.':'Demo complete. No appointment request was sent.'});
// Close the disclosure menu with Escape and restore focus.
document.addEventListener('keydown',event=>{if(event.key==='Escape'&&n.classList.contains('open')){n.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus();}});
const desktop=window.matchMedia('(min-width:1101px)');desktop.addEventListener('change',event=>{if(event.matches){n.classList.remove('open');b.setAttribute('aria-expanded','false');}});
// Reset demo feedback whenever the sample choices change.
document.querySelectorAll('.appointment-demo input').forEach(input=>input.addEventListener('change',()=>{document.getElementById('demo-status').textContent='';}));
