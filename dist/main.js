const projects = [
 ['John Snow Labs','Healthcare Innovation','United States','provider'],
 ['Monks','Agentic Marketing Innovation','Netherlands','provider'],
 ['Nexdata','AI Data Infrastructure','Singapore','provider'],
 ['HiddenLayer','AI Security Innovation','United States','provider'],
 ['International Institute for Generative AI','Knowledge & Responsible AI Leadership','New Zealand','provider'],
 ['Sphere, Inc.','Enterprise Knowledge Transformation','United States','implementer'],
 ['Dubai Municipality','Smart Government Infrastructure','United Arab Emirates','implementer']
];
projects.sort(([first], [second]) => first.localeCompare(second, 'en'));
const gallery=document.querySelector('#gallery');
const filter=document.querySelector('#filter');
function showWinners(){
 gallery.replaceChildren();
 for(const [name,title,country,route] of projects){
  if(filter.value!=='all' && route!==filter.value) continue;
  const card=document.createElement('article');
  card.className='winner';
  for(const [tag,value] of [['small',country],['h3',name],['p',title]]){
   const element=document.createElement(tag);
   element.textContent=value;
   card.append(element);
  }
  const heading=card.querySelector("h3"),anchor=document.createElement("a");anchor.href="./winners/2026/"+name.toLowerCase().replace(/[^a-z0-9]+/g,"-").replace(/-$/,"")+"/index.html";anchor.textContent=name;heading.replaceChildren(anchor);
  if(["Dubai Municipality","Nexdata"].includes(name)){const m=document.createElement("a");m.href=anchor.getAttribute("href")+"#voices";m.textContent=name==="Nexdata"?"Read statement":"Watch video · 00:59";m.className="under";card.append(m)}
  gallery.append(card);
 }
}
filter?.addEventListener('change',showWinners);
if(filter)showWinners();
// Category disclosure links and the judging summary share the same underlying content.
const shades = ['#ff93c7','#ffc28a','#b8acf9','#81d7f6','#9de4c9'];
const legend = document.querySelector('.key-weights');
const bar = document.querySelector('.weight-bar');
document.querySelectorAll('.rubric > div').forEach((row, i) => {
  const band = document.createElement('span');
  const item = document.createElement('li');
  const jump = document.createElement('a');
  jump.href = '#' + row.id;
  band.style.flex = String(parseFloat(row.querySelector('strong').textContent));
  [item,band].forEach(element => element.style.setProperty('--chip', shades[i]));
  jump.append(row.querySelector('h3').textContent, row.querySelector('strong').cloneNode(true));
  item.append(jump);
  legend.append(item);
  bar.append(band);
});
function selectDestination() {
  const id = location.hash.substring(1);
  const destination = document.getElementById(id);
  if (destination && destination.matches('details')) destination.open = true;
  legend?.querySelectorAll('a').forEach(a => {
    if (a.hash === location.hash) a.setAttribute('aria-current','location');
    else a.removeAttribute('aria-current');
  });
}
window.addEventListener('hashchange', selectDestination);
selectDestination();

