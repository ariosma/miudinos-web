(()=>{
 const dialog=document.querySelector('#benvida'), movie=dialog.querySelector('video');
 const enter=dialog.querySelector('.entrar'), bar=dialog.querySelector('.tempo');
 const repeat=document.querySelector('#repetir');
 if(!dialog.showModal)return;
 const snow=dialog.querySelector('.neve');
 for(let i=0;i<42;i++){
  const dot=document.createElement('i'),size=1+i%4;
  dot.style.cssText='left:'+((i*37)%101)+'%;top:0;width:'+size+'px;height:'+size+'px;animation-duration:'+(7+i%8)+'s;animation-delay:-'+((i*2.39)%13)+'s';
  snow.append(dot);
 }
 let timer,frame,closing=false;
 function finish(){
  clearTimeout(timer);cancelAnimationFrame(frame);movie.pause();
  if(dialog.open)dialog.close();
  dialog.classList.remove('saida');closing=false;
 }
 function leave(){
  if(!dialog.open||closing)return;
  closing=true;dialog.classList.add('saida');clearTimeout(timer);
  timer=setTimeout(finish,420);
 }
 function tick(){
  if(!dialog.open)return;
  bar.style.transform='scaleX('+Math.min(1,movie.currentTime/(movie.duration||6))+')';
  frame=requestAnimationFrame(tick);
 }
 function start(still=false){
  if(dialog.open)return;
  movie.poster='recunchos.jpg?v=3';
  dialog.showModal();
  if(still===true||!movie.canPlayType('video/mp4')){
   timer=setTimeout(leave,3500);
   return;
  }
  movie.muted=true;
  if(!movie.hasAttribute('src'))movie.src='recunchos.mp4?v=3';
  else movie.currentTime=0;
  timer=setTimeout(finish,8200);
  movie.play().catch(fallback);
  tick();
 }
 enter.addEventListener('click',finish);
 dialog.addEventListener('cancel',e=>{e.preventDefault();finish()});
 movie.addEventListener('ended',leave);
 function fallback(){
  if(!dialog.open||closing)return;
  clearTimeout(timer);
  timer=setTimeout(leave,3500);
 }
 movie.addEventListener('error',fallback);
 window.addEventListener('pagehide',finish);
 repeat.hidden=false;repeat.addEventListener('click',start);
 window.addEventListener('hashchange',()=>{if(location.hash==='#intro') start()});
 const navigation=performance.getEntriesByType('navigation')[0]?.type;
 const internal=document.referrer.startsWith(location.origin+'/');
 const direct=navigation==='reload'||(!internal&&navigation!=='back_forward');
 if(location.hash==='#intro')start();
 else if(!location.hash&&direct){
  const still=matchMedia('(prefers-reduced-motion: reduce)').matches||navigator.connection?.saveData;
  const show=()=>{if(!document.hidden){document.removeEventListener('visibilitychange',show);start(!!still)}};
  if(document.hidden)document.addEventListener('visibilitychange',show);
  else show();
 }
})();
