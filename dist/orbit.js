(() => {
  const canvas = document.getElementById('orb');
  const context = canvas.getContext('2d', {alpha:true});
  if (!context) return;
  const control = document.getElementById('motion');
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  const pi = Math.PI, tau = pi * 2;
  const {cos, sin, sqrt} = Math;
  let width = 0, height = 0, radius = 0;
  let active = !motion.matches, visible = false, frameId = 0, previous = 0, clock = 0;
  let seed = 1212;
  function random() {
    seed = (1664525 * seed + 1013904223) >>> 0;
    return seed / 4294967296;
  }
  const stars = Array.from({length:245}, () => [random(), random(), random(), random()]);
  const longitudes = Array.from({length:153}, (_,i) => {
    const p = i * tau / 152;
    return [cos(p), sin(p), cos(3*p), sin(3*p), cos(5*p), sin(5*p)];
  });
  function palette(gradient, stops) {
    for (const [at, color] of stops) gradient.addColorStop(at, color);
    return gradient;
  }
  function disc(x, y, r, paint) {
    context.fillStyle = paint;
    context.beginPath();
    context.arc(x,y,r,0,tau);
    context.fill();
  }
  function rings(front,t) {
    context.save();
    context.rotate(-.35);
    const from = front ? 0 : pi;
    const colour = palette(context.createLinearGradient(-1.65,0,1.65,0),
      [[0,'#ff95db'],[.3,'#ffc3e9'],[.66,'#d3c3ff'],[1,'#98bfff']]);
    context.strokeStyle = colour;
    for(let i=0; i<11; i++){
      const main = i===3;
      const x = 1.47 + i*.032;
      const y = .315 + i*.013;
      const tilt = (i-3)*.011;
      context.beginPath();
      context.ellipse(0,0,x,y,tilt,from,from+pi);
      context.globalAlpha = main ? .92 : i===8 ? .46 : .155;
      context.lineWidth = (main ? 1.4 : .75) / radius;
      context.stroke();
    }
    context.globalAlpha = 1;
    for(const [phase,velocity,scale] of [[2.62,-.17,1],[.42,-.17,.66],[5.6,-.17,.74]]){
      const theta = ((phase+velocity*t)%tau+tau)%tau;
      if ((theta<=pi)!==front) continue;
      const x=1.566*cos(theta), y=.354*sin(theta), r=.044*scale;
      const glow=palette(context.createRadialGradient(x,y,0,x,y,r*4.3),[[0,'#fff4fc'],[.18,'#ff8ec6ab'],[1,'#fd61c100']]);
      disc(x,y,r*4.3,glow);
      disc(x,y,r,theta>pi/2 ? '#fff0f9' : '#e6ebff');
    }
    context.restore();
  }
  function globe(t) {
    context.save();
    context.rotate(.43);
    const light = palette(context.createRadialGradient(-.37,-.73,0,-.12,-.27,1.26),
      [[0,'#cb418c'],[.32,'#802874'],[.67,'#342064'],[.9,'#201a4f'],[1,'#483a86']]);
    disc(0,0,.998,light);
    const wire = palette(context.createLinearGradient(-.76,-.7,.66,.82),
      [[0,'#ffdcee'],[.22,'#ff86d1'],[.43,'#f598f3'],[.69,'#b59dfc'],[1,'#93ddff']]);
    context.strokeStyle=wire;
    context.fillStyle=wire;
    const ct=cos(.155*t), st=sin(.155*t);
    for(let row=0;row<=104;row++){
      const lat=pi*(row/104-.5);
      const r=cos(lat), y=sin(lat);
      const a=lat*4.3+t*.34, b=lat*7-t*.22;
      const ca=cos(a),sa=sin(a),cb=cos(b),sb=sin(b);
      context.beginPath();
      let drawing=false;
      for(const [x,z,c3,s3,c5,s5] of longitudes){
        const displacement=(.185*(c3*sa+s3*ca)+.074*(s5*cb+c5*sb))*r*r;
        const dy=y + r*displacement;
        const ring=sqrt(Math.max(0,1-dy*dy));
        const dx=ring*(x*ct-z*st), depth=ring*(z*ct+x*st);
        const projected=dy*.962-depth*.273;
        if(depth*.962+dy*.273<-.02){ drawing=false; continue; }
        if(drawing) context.lineTo(dx,projected);
        else context.moveTo(dx,projected);
        drawing=true;
      }
      context.lineWidth=(row%8===0 ? 1.25 : .87)/radius;
      context.globalAlpha=.48+.28*cos(11*lat-.36*t)+.14*cos(23*lat+.57*t);
      context.stroke();
    }
    // Project a field of surface points onto the visible hemisphere.
    for(let i=0;i<4000;i++){
      const y=2*(i+.5)/4000-1;
      const phi=i*2.39996323+t*.14;
      const r=sqrt(1-y*y);
      const z=sin(phi)*r;
      if(z<0) continue;
      const side=(.65+.9*z)/radius;
      context.globalAlpha=.33+.47*z;
      context.fillRect(cos(phi)*r,y,side,side);
    }
    context.globalAlpha=1;
    const edge=palette(context.createRadialGradient(0,0,.65,0,0,1),[[0,'#a9a0ff00'],[.81,'#eeaeff08'],[1,'#ffd2fe80']]);
    disc(0,0,1,edge);
    context.lineWidth=1.05/radius;
    context.stroke();
    context.restore();
  }
  function paint(){
    if(!width || !height) return;
    context.clearRect(0,0,width,height);
    context.fillStyle='#f6e4ff';
    for(const [x,y,r,s] of stars){
      context.globalAlpha=.07+.50*s*s;
      context.fillRect(x*width,y*height,.45+r*1.25,.45+r*1.25);
    }
    context.globalAlpha=1;
    context.save();
    context.translate(width*.528, height*.437);
    context.scale(radius,radius);
    disc(0,0,1.54,palette(context.createRadialGradient(0,0,.82,0,0,1.54),
      [[0,'#ee45b24d'],[.35,'#b760ef2b'],[1,'#603bea00']]));
    const t=clock/1000;
    rings(false,t);
    globe(t);
    rings(true,t);
    context.restore();
  }
  function size(){
    width=canvas.clientWidth;
    height=canvas.clientHeight;
    radius=Math.min(width*.274,height*.375);
    const ratio=Math.min(2,window.devicePixelRatio||1);
    canvas.width=Math.round(width*ratio);
    canvas.height=Math.round(height*ratio);
    context.setTransform(ratio,0,0,ratio,0,0);
    paint();
  }
  function cycle(now){
    if(!previous || now-previous>=41){
      if(previous) clock+=Math.min(90,now-previous);
      previous=now;
      paint();
    }
    frameId=requestAnimationFrame(cycle);
  }
  function update(){
    cancelAnimationFrame(frameId);
    previous=0;
    if(active && visible && !document.hidden) frameId=requestAnimationFrame(cycle);
    control.classList.toggle('still', !active);
    control.title=active?'Pause animation':'Play animation';
    control.setAttribute('aria-label', control.title);
  }
  control.addEventListener('click',()=>{ active=!active; update(); });
  control.hidden=false;
  motion.addEventListener('change',event=>{active=!event.matches;update();});
  document.addEventListener('visibilitychange',update);
  new ResizeObserver(size).observe(canvas.parentElement);
  new IntersectionObserver(([entry])=>{visible=entry.isIntersecting;update();}).observe(canvas);
  size();
  update();
})();
