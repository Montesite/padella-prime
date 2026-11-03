(function(){
  var d=document;
  var ano=d.getElementById('ano'); if(ano) ano.textContent=new Date().getFullYear();

  // sombra do header ao rolar
  var topo=d.getElementById('topo');
  var s=d.createElement('div'); s.style.cssText='position:absolute;top:0;left:0;height:8px;width:1px'; d.body.prepend(s);
  new IntersectionObserver(function(e){topo.classList.toggle('rolou',!e[0].isIntersecting)}).observe(s);

  // menu mobile
  var gaveta=d.getElementById('gaveta'), botao=d.querySelector('.menu-btn');
  function abre(sim,foco){
    gaveta.classList.toggle('aberta',sim);
    gaveta.setAttribute('aria-hidden',!sim);
    botao.setAttribute('aria-expanded',sim);
    d.body.style.overflow=sim?'hidden':'';
    if(sim) gaveta.querySelector('.fechar').focus(); else if(foco) botao.focus();
  }
  botao.addEventListener('click',function(){abre(true)});
  gaveta.addEventListener('click',function(e){
    if(e.target.closest('[data-fecha]')) abre(false,true);
    else if(e.target.closest('a')) abre(false,false);
  });
  d.addEventListener('keydown',function(e){if(e.key==='Escape'&&gaveta.classList.contains('aberta'))abre(false,true)});

  // entrada suave das seções (uma vez)
  var alvos=d.querySelectorAll('.sobe,.mao,.desenha,.passos,.cascata,.cola,.pincel');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('visto');io.unobserve(e.target)}})},{threshold:.15});
    alvos.forEach(function(el){io.observe(el)});
  } else alvos.forEach(function(el){el.classList.add('visto')});

  // cliques para GA4 / Meta Pixel (PENDENTE: IDs) via dataLayer
  window.dataLayer=window.dataLayer||[];
  d.addEventListener('click',function(e){
    var a=e.target.closest('[data-track]');
    if(a) window.dataLayer.push({event:'clique_cta',cta:a.dataset.track,destino:a.href||''});
  });
})();

// carrosséis: setas + avanço automático a cada 3s
(function(){
  var reduz=matchMedia('(prefers-reduced-motion:reduce)').matches;
  function passo(r){
    var item=r.firstElementChild; if(!item) return r.clientWidth;
    return item.getBoundingClientRect().width+parseFloat(getComputedStyle(r).columnGap||18);
  }
  function anda(r,dir){
    var fim=r.scrollLeft+r.clientWidth>=r.scrollWidth-4;
    if(dir>0&&fim) r.scrollTo({left:0,behavior:reduz?'auto':'smooth'});
    else if(dir<0&&r.scrollLeft<=4) r.scrollTo({left:r.scrollWidth,behavior:reduz?'auto':'smooth'});
    else r.scrollBy({left:dir*passo(r),behavior:reduz?'auto':'smooth'});
  }
  document.querySelectorAll('[data-rail]').forEach(function(b){
    b.addEventListener('click',function(){anda(document.getElementById('rail-'+b.dataset.rail),+b.dataset.dir)});
  });
  if(reduz) return; // sem autoplay para quem pediu menos movimento
  document.querySelectorAll('.rail').forEach(function(r){
    var pausa=false, visivel=false, toque=0;
    // pausa enquanto a pessoa interage (mouse em cima, foco, toque) e por 6s depois de tocar
    r.addEventListener('mouseenter',function(){pausa=true});
    r.addEventListener('mouseleave',function(){pausa=false});
    r.addEventListener('focusin',function(){pausa=true});
    r.addEventListener('focusout',function(){pausa=false});
    r.addEventListener('touchstart',function(){toque=Date.now()},{passive:true});
    new IntersectionObserver(function(e){visivel=e[0].isIntersecting},{threshold:.3}).observe(r);
    setInterval(function(){
      if(pausa||!visivel||document.hidden||Date.now()-toque<6000) return;
      anda(r,1);
    },3000);
  });
})();

// galeria: filtros, "ver mais" e lightbox
(function(){
  var grade=document.getElementById('galeria-grade'); if(!grade) return;
  var itens=[].slice.call(grade.children), mais=document.getElementById('ver-mais');
  var filtro='todas', limite=12, PASSO=12, primeira=false;
  function daVez(){return itens.filter(function(li){return filtro==='todas'||li.dataset.cat===filtro})}
  function mostra(){
    var lista=daVez();
    var antes=itens.map(function(li){return !li.classList.contains('oculta')});
    itens.forEach(function(li){li.classList.add('oculta')});
    var n=0;
    lista.forEach(function(li,i){
      if(i>=limite) return;
      var nova=!antes[itens.indexOf(li)]||primeira;
      li.classList.remove('oculta');
      if(nova){li.classList.remove('entra');void li.offsetWidth;li.style.animationDelay=Math.min(n++,11)*45+'ms';li.classList.add('entra');}
    });
    primeira=false;
    mais.parentElement.hidden=lista.length<=limite;
  }
  document.querySelectorAll('[data-filtro]').forEach(function(b){
    b.addEventListener('click',function(){
      document.querySelectorAll('[data-filtro]').forEach(function(o){o.classList.remove('ativo');o.setAttribute('aria-pressed','false')});
      b.classList.add('ativo'); b.setAttribute('aria-pressed','true');
      filtro=b.dataset.filtro; limite=PASSO; primeira=true; mostra();
    });
  });
  mais.addEventListener('click',function(){limite+=PASSO; mostra()});
  mostra();

  var lb=document.getElementById('lightbox'), lbImg=lb.querySelector('img'), lbCap=lb.querySelector('figcaption'), atual=0, lista=[];
  function abreFoto(i){
    atual=(i+lista.length)%lista.length;
    var img=lista[atual].querySelector('img');
    lbImg.src=img.currentSrc||img.src; lbImg.alt=img.alt; lbCap.textContent=img.alt;
  }
  grade.addEventListener('click',function(e){
    var b=e.target.closest('.foto'); if(!b) return;
    lista=daVez(); abreFoto(lista.indexOf(b.parentElement));
    if(lb.showModal) lb.showModal(); else lb.setAttribute('open','');
  });
  lb.querySelector('.lb-fechar').addEventListener('click',function(){lb.close()});
  lb.querySelector('.lb-ant').addEventListener('click',function(){abreFoto(atual-1)});
  lb.querySelector('.lb-prox').addEventListener('click',function(){abreFoto(atual+1)});
  lb.addEventListener('click',function(e){if(e.target===lb) lb.close()});
  lb.addEventListener('keydown',function(e){if(e.key==='ArrowLeft')abreFoto(atual-1);if(e.key==='ArrowRight')abreFoto(atual+1)});
  var x0=null;
  lb.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});
  lb.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>50)abreFoto(atual+(dx<0?1:-1));x0=null});
})();
