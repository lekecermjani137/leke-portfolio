(function(){
  var y=document.getElementById('yr'); if(y) y.textContent=new Date().getFullYear();
  var nav=document.getElementById('nav'), btn=document.getElementById('menuBtn');
  function onScroll(){ nav.classList.toggle('scrolled', window.scrollY>20); }
  window.addEventListener('scroll', onScroll, {passive:true}); onScroll();
  function closeMenu(){ nav.classList.remove('open'); document.body.style.overflow=''; btn.setAttribute('aria-expanded',false); btn.setAttribute('aria-label','Open menu'); }
  btn.addEventListener('click', function(){ var o=nav.classList.toggle('open'); document.body.style.overflow=o?'hidden':''; btn.setAttribute('aria-expanded',o); btn.setAttribute('aria-label',o?'Close menu':'Open menu'); });
  document.querySelectorAll('#menu a').forEach(function(a){ a.addEventListener('click', closeMenu); });
  document.addEventListener('keydown', function(e){ if(e.key==='Escape' && nav.classList.contains('open')){ closeMenu(); btn.focus(); } });
  window.addEventListener('resize', function(){ if(window.innerWidth>720) closeMenu(); });
})();
