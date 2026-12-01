const year = document.getElementById('year');
if (year) year.textContent = new Date().getFullYear();

const details = document.getElementById('details');
if (details) {
  document.getElementById('detail-open')?.addEventListener('click', () => details.showModal());
  document.getElementById('detail-close')?.addEventListener('click', () => details.close());
  details.addEventListener('click', event => {
    if (event.target !== details) return;
    const { left, right, top, bottom } = details.getBoundingClientRect();
    if (event.clientX < left || event.clientX > right ||
        event.clientY < top || event.clientY > bottom) details.close();
  });
}

// Navigazione automatica con pausa durante l'interazione.
(() => {
  const nav = document.querySelector('.category-scroll');
  const track = nav?.querySelector('.category-track');
  const firstLink = track?.firstElementChild;
  if (!firstLink) return;

  const copy = track.cloneNode(true);
  const firstCopy = copy.firstElementChild;
  copy.querySelectorAll('a').forEach(link => {
    link.tabIndex = -1;
    link.setAttribute('aria-hidden', 'true');
  });
  track.append(...copy.childNodes);

  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
  const mouse = matchMedia('(hover: hover)');
  let lastTime = 0;
  let position = 0;
  let appliedPosition = nav.scrollLeft;
  let pointerDown = false;
  let resumeAt = 0;

  nav.addEventListener('pointerdown', () => { pointerDown = true; });
  const endInteraction = () => {
    if (!pointerDown) return;
    pointerDown = false;
    resumeAt = performance.now() + 2500;
  };
  window.addEventListener('pointerup', endInteraction);
  window.addEventListener('pointercancel', endInteraction);
  window.addEventListener('blur', endInteraction);
  nav.addEventListener('wheel', () => {
    resumeAt = performance.now() + 2500;
  }, { passive: true });

  function tick(now) {
    const elapsed = Math.min(now - lastTime, 50);
    lastTime = now;
    if (nav.scrollLeft !== appliedPosition) position = nav.scrollLeft;
    if (!reducedMotion.matches && !(mouse.matches && nav.matches(':hover')) &&
        !pointerDown && !document.hidden && !nav.contains(document.activeElement) &&
        now > resumeAt) {
      const loopWidth = firstCopy.offsetLeft - firstLink.offsetLeft;
      if (loopWidth > 0 && nav.scrollWidth - nav.clientWidth >= loopWidth) {
        position = (position + elapsed * 0.025) % loopWidth;
        nav.scrollLeft = position;
      }
    }
    appliedPosition = nav.scrollLeft;
    requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
})();

if (document.querySelector('.fire-show')) {
const slides=[...document.querySelectorAll('.fire-slide')],dots=[...document.querySelectorAll('[data-slide]')],video=document.getElementById('fire-video'),showcase=document.querySelector('.fire-show'),pauseButton=document.getElementById('carousel-pause');let current=0,paused=window.matchMedia('(prefers-reduced-motion: reduce)').matches;function syncMotion(){showcase.classList.toggle('paused',paused);pauseButton.textContent=paused?'Riprendi ▷':'Pausa Ⅱ';pauseButton.setAttribute('aria-label',paused?'Riprendi animazioni':'Metti in pausa animazioni');if(paused||current!==0||document.hidden)video.pause();else video.play().catch(()=>{});}function goSlide(index,manual=false){current=(index+slides.length)%slides.length;slides.forEach((slide,i)=>{slide.classList.toggle('active',i===current);slide.setAttribute('aria-hidden',String(i!==current));slide.inert=i!==current;});dots.forEach((dot,i)=>{dot.classList.toggle('selected',i===current);dot.setAttribute('aria-pressed',String(i===current));});if(manual)document.getElementById('slide-status').textContent=slides[current].dataset.title;syncMotion();}dots.forEach((dot,i)=>dot.addEventListener('click',()=>goSlide(i,true)));document.getElementById('slide-next').addEventListener('click',()=>goSlide(current+1,true));document.getElementById('slide-prev').addEventListener('click',()=>goSlide(current-1,true));pauseButton.addEventListener('click',()=>{paused=!paused;syncMotion()});setInterval(()=>{if(!paused&&!document.hidden&&!showcase.contains(document.activeElement))goSlide(current+1)},12000);document.addEventListener('visibilitychange',syncMotion);showcase.addEventListener('keydown',e=>{if(e.key==='ArrowRight')goSlide(current+1,true);if(e.key==='ArrowLeft')goSlide(current-1,true)});syncMotion();
}
