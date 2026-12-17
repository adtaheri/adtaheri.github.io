const filter = document.querySelector("[data-publication-filter]");

if (filter) {
  const papers = [...document.querySelectorAll("[data-publication-type]")];
  const buttons = [...filter.querySelectorAll("button")];
  const count = document.querySelector("[data-publication-count]");
  filter.hidden = false;

  filter.addEventListener("click", (event) => {
    const selected = event.target.closest("button[data-filter]");
    if (!selected) return;

    const type = selected.dataset.filter;
    for (const button of buttons) {
      button.setAttribute("aria-pressed", String(button === selected));
    }
    for (const paper of papers) {
      paper.hidden = type === "Lead"
        ? paper.dataset.lead !== "true"
        : type !== "All" && type !== paper.dataset.publicationType;
    }
    for (const year of document.querySelectorAll(".pub-year")) {
      year.hidden = !year.querySelector(".publication:not([hidden])");
    }
    const shown = papers.filter((paper) => !paper.hidden).length;
    count.textContent = shown === 1 ? "1 publication" : shown + " publications";
  });
}

const newsFilter = document.querySelector("[data-news-filter]");

if (newsFilter) {
  const topic = newsFilter.querySelector("select");
  const years = [...document.querySelectorAll("[data-news-year]")];
  const count = newsFilter.querySelector("[data-news-count]");

  function filterNews() {
    let total = 0;
    for (const year of years) {
      let visible = 0;
      for (const entry of year.querySelectorAll("[data-news-topic]")) {
        entry.hidden = topic.value !== "" && entry.dataset.newsTopic !== topic.value;
        if (!entry.hidden) visible++;
      }
      year.hidden = visible === 0;
      total += visible;
      if (!year.id) continue;
      const jump = document.querySelector(`.news-jump a[href="#${year.id}"]`);
      jump.closest("li").hidden = year.hidden;
    }
    const hasAdditional = years.some(year => year.id && !year.hidden);
    document.querySelector("#additional-news").hidden = !hasAdditional;
    document.querySelector(".news-jump").hidden = !hasAdditional;
    count.textContent = total === 1 ? "1 entry" : `${total} entries`;
  }

  newsFilter.hidden = false;
  filterNews();
  topic.addEventListener("change", filterNews);
}

const paperCarousel = document.querySelector("[data-paper-carousel]");

if (paperCarousel) {
  const deck = paperCarousel.querySelector("[data-paper-deck]");
  const slides = [...deck.querySelectorAll("[data-paper-slide]")];
  const toggle = paperCarousel.querySelector("[data-paper-toggle]");
  let current = 0;
  let rotating = !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let slideFocused = false;
  let rotationTimer;

  function scheduleRotation() {
    clearTimeout(rotationTimer);
    if (rotating && !slideFocused && !document.hidden) {
      rotationTimer = setTimeout(() => showPaper((current + 1) % slides.length), 5000);
    }
  }

  function setRotation(active) {
    rotating = active;
    toggle.textContent = active ? "Pause rotation" : "Resume rotation";
    scheduleRotation();
  }

  function showPaper(index) {
    const previous = slides[current];
    previous.removeAttribute("data-current");
    previous.inert = true;
    previous.setAttribute("aria-hidden", "true");
    dots[current].setAttribute("aria-pressed", "false");
    current = index;
    dots[current].setAttribute("aria-pressed", "true");
    const next = slides[current];
    deck.setAttribute("data-rotated", "");
    next.setAttribute("data-current", "");
    next.inert = false;
    next.removeAttribute("aria-hidden");
    scheduleRotation();
  }

  for (const slide of slides.slice(1)) {
    slide.setAttribute("aria-hidden", "true");
    slide.hidden = false;
  }
  const controls = paperCarousel.querySelector(".paper-dots");
  const dots = controls.querySelectorAll("button");
  dots.forEach((dot, index) => dot.addEventListener("click", () => showPaper(index)));
  controls.hidden = false;
  toggle.hidden = false;
  toggle.addEventListener("click", () => setRotation(!rotating));
  deck.addEventListener("focusin", () => {
    slideFocused = true;
    scheduleRotation();
  });
  deck.addEventListener("focusout", (event) => {
    slideFocused = deck.contains(event.relatedTarget);
    scheduleRotation();
  });
  document.addEventListener("visibilitychange", scheduleRotation);
  setRotation(rotating);
}

const viewer = document.querySelector('dialog');
if (viewer) {
  const figure = viewer.querySelector('img');
  const magnify = viewer.querySelector('.magnify');
  const viewport = viewer.querySelector('.viewport');
  function scaleFigure(large) {
    viewport.classList.toggle('large', large);
    magnify.setAttribute('aria-pressed',String(large));
    magnify.textContent = large ? 'Fit figure' : 'Zoom in';
    viewport.scrollTo(0,0);
  }
  magnify.onclick = () => scaleFigure(!viewport.classList.contains('large'));
  figure.onclick = magnify.onclick;
  viewer.querySelector('.dismiss').onclick = () => viewer.close();
  viewer.addEventListener('click', e => { if (e.target===viewer) viewer.close(); });
  for (const button of document.querySelectorAll('.zoom')) {
    button.onclick = () => {
      const source = button.querySelector('img');
      const selected = button.querySelector('canvas');
      figure.src = selected ? selected.toDataURL() : source.currentSrc || source.src;
      figure.alt = source.alt;
      viewer.querySelector('p').textContent = source.alt;
      scaleFigure(false);
      viewer.showModal();
    };
  }
}
const hero = document.querySelector('.molecule-view');
if (hero) {
  const art = hero.querySelector('button img');
  for (const mask of hero.querySelectorAll('.surface')) {
    const target = document.createElement('span');
    target.className='highlight';
    target.setAttribute('aria-hidden','true');
    target.style.maskImage = 'url("'+mask.src+'")';
    target.style.webkitMaskImage = target.style.maskImage;
    target.style.backgroundImage = 'url("'+art.src+'")';
    mask.replaceWith(target);
  }
}
if (document.querySelector('.atlas')) {
 const tabs=[...document.querySelectorAll('.switch button')];
 const chapters=[...document.querySelectorAll('.atlas .part')];
 const jump=[...document.querySelectorAll('.index a')];
 const panel=b=>document.getElementById(b.getAttribute('aria-controls'));
 // Wait for scrolling to settle before decoding large molecular frame sheets.
 let scrolling=false,settleTimer
 const resumeVisible=new Set()
 addEventListener('scroll',()=>{
  scrolling=true
  clearTimeout(settleTimer)
  settleTimer=setTimeout(()=>{
   scrolling=false
   resumeVisible.forEach(resume=>resume())
  },140)
 },{passive:true})
 function syncWalkthrough(container){
  for(const video of container.querySelectorAll('video')){
   if(video.closest('figure').closest('[hidden]')){
    video.pause();
    if(!video.loop && video.readyState)video.currentTime=0;
    continue;
   }
   video.hidden=false;
   video.muted=true;
   if(!video.loop){
    const fig=video.closest('figure'),still=fig.querySelector('.zoom'),replay=fig.querySelector('.replay');
    still.hidden=replay.hidden=true;
    video.onended=()=>{video.hidden=true;still.hidden=replay.hidden=false};
    replay.onclick=()=>{video.currentTime=0;syncWalkthrough(fig)};
   }
   video.play().catch(()=>{video.controls=true});
  }
 }
 function select(index,user=false){
  tabs.forEach((b,i)=>{
   b.setAttribute('aria-selected',i===index);
   b.tabIndex=i===index?0:-1;
   panel(b).hidden=i!==index;
   syncWalkthrough(panel(b));
  });
  if(user)history.replaceState(null,'','#'+panel(tabs[index]).id);
 }
 function route(){
  const hash=location.hash.slice(1);
  const i=tabs.findIndex(b=>panel(b).id===(hash==='kif1a'?'map9-research':hash));
  if(i>=0){
   select(i);
   requestAnimationFrame(()=>chapters[2].scrollIntoView({behavior:'instant'}));
  }
 }
 tabs.forEach((b,i)=>{
  b.onclick=()=>select(i,true);
  b.onkeydown=e=>{
   const n=({ArrowLeft:(i+2)%3,ArrowRight:(i+1)%3,Home:0,End:2})[e.key];
   if(n===undefined)return;
   e.preventDefault();tabs[n].focus();select(n,true);
  }
 });
 addEventListener('hashchange',route);addEventListener('load',route);route();
 {

const links=[...document.querySelectorAll('.index a')],panels=[...document.querySelectorAll('.molecular>div')],buttons=document.querySelectorAll('.overture .caption button'),names=['Dimer exchange (left) · β-tubulin capture (right)','Microtubule growth','MAP9 and KIF1A · composite','Augmin branch · schematic']
let current=1,paused=false
const movies=[...document.querySelectorAll('.molecular video')],caption=document.querySelector('.overture .caption span')
function phase(){
 if(current===1){
  const t=movies[1].currentTime
  const label=t<9?'Microtubule growth':t<9.35?'Catastrophe':t<11.75?'Microtubule shrinkage':'Rescue'
  if(caption.textContent!==label)caption.textContent=label
 }
}
movies.forEach(v=>v.onseeked=v.ontimeupdate=phase)
function sync(){
 if(!movies[1].paused && current===1){phase();requestAnimationFrame(sync)}
}
movies[1].onplaying=sync
const opening=document.querySelector('.overture')
function visible(){return opening.getBoundingClientRect().bottom>1}
let inView=visible()
new IntersectionObserver(([entry])=>{
 inView=entry.intersectionRatio>=.25
 motion()
},{threshold:[0,.25]}).observe(opening.querySelector('.molecular'))
function show(i){
 if(!visible())return
 current=(i+4)%4
 panels.forEach((p,n)=>{p.classList.toggle('show',n===current);p.setAttribute('aria-hidden',n!==current)})
 markTopic(current)
 caption.textContent=names[current]
 const detail=document.querySelector('.overture .details')
 detail.href=links[current].href
 detail.textContent=['Explore tubulin biogenesis','Explore microtubule dynamics','Explore intracellular transport','Explore microtubule networking'][current]+' →'
 phase();motion()
}
function preview(i){
 if(!visible())return
 if(i!==current){paused=false;movies[i].currentTime=0}
 show(i)
}
links.forEach((link,i)=>{
 link.addEventListener('pointerenter',e=>{if(e.pointerType!=='touch')preview(i)})
 link.addEventListener('focus',()=>{if(link.matches(':focus-visible'))preview(i)})
})
buttons[0].onclick=()=>show(current-1)
buttons[1].onclick=()=>show(current+1)
function motion(){
 movies.forEach((v,n)=>{
  if(n!==current||paused||!inView||document.hidden){v.pause();return}
  v.muted=true
  v.play().catch(error=>{
   if(n===current && error.name==='NotAllowedError'){paused=true;motion()}
  })
 })
 buttons[2].textContent='';buttons[2].classList.toggle('play',paused);buttons[2].setAttribute('aria-label',(paused?'Play':'Pause')+' molecular motion')}
document.addEventListener('visibilitychange',motion)
buttons[2].onclick=()=>{paused=!paused;motion()}
show(1)

function markTopic(idx){
 links.forEach((link,i)=>{
  if((i===idx)===link.hasAttribute('aria-current'))return
  if(i===idx)link.setAttribute('aria-current','location')
  else link.removeAttribute('aria-current')
 })
}
function scrollIndex(){
 const active=visible()

 let idx=active?current:0
 if(!active)chapters.forEach((part,i)=>{if(part.getBoundingClientRect().top<innerHeight*.35)idx=i})
 markTopic(idx)
}
addEventListener('scroll',scrollIndex,{passive:true});scrollIndex()


 }
 const observer=new IntersectionObserver(items=>items.forEach(item=>{if(item.isIntersecting){item.target.classList.add('enter');observer.unobserve(item.target)}}));
 chapters.forEach(c=>observer.observe(c));
 for (const group of document.querySelectorAll('.exhibit')){
  const figures=[...group.querySelectorAll('figure')],controls=[...group.querySelectorAll('[data-choice]')],keys=[...group.querySelectorAll('[data-hue]')];
  let current=0,locked=null;
  // Each channel identifies one exposed chain group, in legend order.
  // Animation frames and visibility passes share a camera and frame index.
  const layers=figures.map((fig,index)=>{
   if(!keys.length || group.classList.contains('code') && index>0 || group.classList.contains('map') && index>0) return null;
   const img=fig.querySelector('img'),button=fig.querySelector('.zoom');
   const root=(img.dataset.frames||img.src).slice(0,-5),clip=!!img.closest('picture');
   const cols=group.classList.contains('tbc')?7:5,last=cols===7?44:24;
   const ids=new Image(),frames=clip?new Image():img;
   const canvas=document.createElement('canvas'),ctx=canvas.getContext('2d',{willReadFrequently:true});
   canvas.setAttribute('aria-hidden','true');
   canvas.style.cssText='position:absolute;inset:0;pointer-events:none';
   const matte=document.createElement('canvas'),mask=matte.getContext('2d',{willReadFrequently:true});
   let channel=-1,step=0,visible=false,timeout,ready=false;
   const reduced=matchMedia('(prefers-reduced-motion: reduce)');
   let paused=reduced.matches;
   function render(){
    clearTimeout(timeout);
    if(!ready || !visible || document.hidden || (scrolling && channel<0))return;
    if(!clip && channel<0){canvas.remove();img.style.opacity='';return}
    const pos=channel===3?last:Math.min(step,2*last-step);
    const args=clip?[(pos%cols)*canvas.width,Math.floor(pos/cols)*canvas.height,canvas.width,canvas.height,0,0,canvas.width,canvas.height]:[0,0];
    ctx.clearRect(0,0,canvas.width,canvas.height);
    ctx.drawImage(frames,...args);
    if(channel>=0){
     mask.drawImage(ids,...args);
     const data=ctx.getImageData(0,0,canvas.width,canvas.height);
     const labels=mask.getImageData(0,0,canvas.width,canvas.height).data;
     // Chain membership comes solely from the visibility pass. Add fill
     // light to occluded pockets without bringing back adjacent chains.
     const tint=keys[channel].querySelector('i').style.backgroundColor.match(/\d+/g).map(Number);
     const rgba=data.data;
     for(let i=0;i<labels.length;i+=4){
      if(!rgba[i+3])continue;
      const isTBCC=labels[i]===255 && labels[i+1]===255;
      if(channel===3?!isTBCC:(isTBCC||!labels[i+channel])){rgba[i+3]*=.17;continue}
      const fill=Math.max(0,.54-Math.max(rgba[i],rgba[i+1],rgba[i+2])/255);
      for(let j=0;j<3;j++)rgba[i+j]+=fill*tint[j];
     }
     ctx.putImageData(data,0,0);
    }
    if(!canvas.isConnected)button.prepend(canvas);
    img.style.opacity=0;
    if(clip && !paused && channel<0){
     const delay=group.classList.contains('code')?80+80*Math.cos(pos*Math.PI/last)**6:
      (pos===0||pos===last||(last===44&&pos===20)?950:66);
     timeout=setTimeout(()=>{step=(step+1)%(2*last);render()},delay);
    }
   }
   if(clip){
    const toggle=document.createElement('button');
    toggle.type='button';toggle.className='hold';fig.append(toggle);
    function setPause(value){
     paused=value;
     toggle.textContent=paused?'▶  Play':'Ⅱ  Pause';
     toggle.setAttribute('aria-label',paused?'Play animation':'Pause animation');render();
    }
    toggle.onclick=()=>{
     if(channel>=0){
      locked=null;channel=-1;
      keys.forEach(k=>k.setAttribute('aria-pressed',false));
      setPause(false);
     }else setPause(!paused);
    };
    reduced.onchange=()=>setPause(reduced.matches);setPause(paused);
   }
   let started=false;
   function resume(){
    if(scrolling || !visible || document.hidden)return;

    if(visible&&!started){
     started=true;
     ids.src=root.endsWith('/tbc-morph')?root.replace(/tbc-morph$/, 'tbc-four-ids.webp'):root+'-ids.webp';
     if(clip)frames.src=root+'-frames.webp';
     Promise.all([frames.decode(),ids.decode()]).then(()=>{
      canvas.width=matte.width=frames.naturalWidth/(clip?cols:1);
      canvas.height=matte.height=frames.naturalHeight/(clip?cols:1);
      ready=true;render();
     }).catch(()=>{started=false});
    }
    render();
   }
   new IntersectionObserver(records=>{
    visible=records[records.length-1].isIntersecting;
    if(visible){resumeVisible.add(resume);resume()}
    else{resumeVisible.delete(resume);clearTimeout(timeout)}
   }).observe(fig);
   document.addEventListener('visibilitychange',()=>{
    if(document.hidden)clearTimeout(timeout);else resume()
   });
   return hue=>{
    channel=keys.findIndex(k=>k.dataset.hue===hue);
    const hold=fig.querySelector('.hold');
    if(hold){
     hold.textContent=paused||channel>=0?'▶  Play':'Ⅱ  Pause';
     hold.setAttribute('aria-label',paused||channel>=0?'Play animation':'Pause animation');
    }
    render();
   };
  });
  function highlight(hue){layers[current]?.(hue)}
  keys.forEach(b=>{
   b.onmouseenter=()=>highlight(b.dataset.hue);
   b.onmouseleave=()=>highlight(locked);
   b.onfocus=()=>highlight(b.dataset.hue);
   b.onblur=()=>highlight(locked);
   b.onclick=()=>{locked=locked===b.dataset.hue?null:b.dataset.hue;keys.forEach(k=>k.setAttribute('aria-pressed',k.dataset.hue===locked));highlight(locked)};
  });
  controls.forEach((button,i)=>button.onclick=()=>{

   locked=null;highlight(null);current=i;
   if(keys.length===4)keys[3].hidden=i===1||i===2;
   keys.forEach(b=>b.setAttribute('aria-pressed',false));
   controls.forEach((b,n)=>b.setAttribute('aria-pressed',n===i));
   figures.forEach((f,n)=>f.hidden=n!==i);
   syncWalkthrough(group);
   if(keys.length)group.querySelector('.legend').hidden=(group.classList.contains('code')&&i>0)||(group.classList.contains('map')&&i>0);
  });
 }
}
// Pause a walkthrough when it scrolls out of view. Respect explicit pauses.
for(const video of document.querySelectorAll('.exhibit video')){
 let autoPaused=false;
 new IntersectionObserver(([entry])=>{
  if(!entry.isIntersecting && !video.paused){
   autoPaused=true;video.pause();
  }else if(entry.isIntersecting && autoPaused && !video.closest('[hidden]')){
   autoPaused=false;video.play().catch(()=>{});
  }
 }).observe(video);
}
for(const pic of document.querySelectorAll('.branch picture,.map picture')){
 const im=pic.querySelector('img'),source=pic.querySelector('source');
 const motion=matchMedia('(prefers-reduced-motion: reduce)');
 const hold=document.createElement('button');
 hold.className='hold';hold.type='button';
 pic.closest('figure').append(hold);
 const animate=im.src;
 function update(still){
  im.src=still?source.srcset:animate;
  hold.textContent=still?'▶  Play':'Ⅱ  Pause';
  hold.setAttribute('aria-label',still?'Play animation':'Pause animation');
  source.media='not all';
 }
 hold.onclick=()=>update(im.src===animate);
 motion.onchange=()=>update(motion.matches);
 update(motion.matches);
}

for(const fig of document.querySelectorAll('figure:has([data-view])')){
 const img=fig.querySelector('img'), original=img.alt;
 const buttons=fig.querySelectorAll('[data-view]');
 for(const b of buttons)b.onclick=()=>{
  const reset=b.getAttribute('aria-pressed')==='true';
  buttons.forEach(el=>el.setAttribute('aria-pressed',el===b&&!reset));
  img.src='/site-assets/'+(reset?'fork-0':b.dataset.view)+'.webp?v=up';
  img.alt=reset?original:original+' · '+b.textContent+' highlighted';
 };
}
