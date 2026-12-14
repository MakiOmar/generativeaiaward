(()=>{
const $=s=>document.querySelector(s), all=s=>[...document.querySelectorAll(s)],params=new URLSearchParams(location.search);
const toggle=$('#toggle'),menu=$('#menu')
function closeMenus(except){
 for(const b of all('.expand'))if(b!==except){b.nextElementSibling.hidden=true;b.setAttribute('aria-expanded','false')}
}
for(const b of all('.expand'))b.onclick=()=>{closeMenus(b);const panel=b.nextElementSibling;panel.hidden=!panel.hidden;b.setAttribute('aria-expanded',String(!panel.hidden))}
toggle.onclick=()=>toggle.setAttribute('aria-expanded',String(menu.classList.toggle('visible')))
function dismiss(){closeMenus();menu.classList.remove('visible');toggle.setAttribute('aria-expanded','false')}
document.addEventListener('click',e=>{if(!e.target.closest('header')||e.target.closest('a'))dismiss()})
document.addEventListener('keydown',e=>{if(e.key==='Escape'){const active=$('.expand[aria-expanded="true"]');if(active){active.focus();closeMenus()}else if(menu.classList.contains('visible')){dismiss();toggle.focus()}}})
document.addEventListener('focusin',e=>{if(!e.target.closest('header'))dismiss();else closeMenus(e.target.closest('.group')?.querySelector('.expand'))})
const search=$('#search')||$('#question'),cycle=$('#cycle')
if(search){
 const update=()=>{
 let count=0
 for(const g of all('.batch')){
 let matches=0
 for(const row of g.querySelectorAll('article,details')){
 const content=[...row.children].map(el=>el.textContent).join(' ').toLowerCase()
 row.hidden=!!((cycle?.value&&cycle.value!==g.dataset.year)||!content.includes(search.value.toLowerCase().trim()))
 if(!row.hidden)matches++
 }
 g.hidden=!matches;count+=matches
 }
 $('#count,#matched').textContent=count?count+(count===1?' result':' results'):'No matches. Try a different search.'
 }
 search.oninput=update;if(cycle)cycle.onchange=update;update()
}
const mail=$('#mail')
if(mail){
 mail.onsubmit=e=>{e.preventDefault();location.href='mailto:info@generativeaiawards.com?subject='+encodeURIComponent('GGAIA 2027 · '+mail.elements.topic.value)+'&body='+encodeURIComponent(mail.elements.message.value)}
}
const now=Date.now()
if(now>=Date.parse('2027-01-01T00:00:00Z')&&now<Date.parse('2027-07-01T00:00:00Z')){
 for(const a of all('a[href$="apply-now/index.html"]'))if(/prepare|start a draft/i.test(a.textContent))a.textContent='Apply Now'
}
})()
