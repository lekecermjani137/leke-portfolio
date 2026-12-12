// Google Analytics 4. gtag.js loads after the first interaction or 3.5 s after
// load so it doesn't compete with the hero image. Page changes made by client
// navigation are counted by GA4 enhanced measurement (browser history events).
export const GA_ID = "G-0HBZBQ1VY0";

export const GA_SNIPPET = `
window.dataLayer = window.dataLayer || [];
function gtag(){dataLayer.push(arguments);}
gtag('js', new Date());
gtag('config', '${GA_ID}');
(function(){
  var done = false, evts = ['pointerdown', 'keydown', 'scroll', 'touchstart'];
  function load(){
    if (done) return; done = true;
    evts.forEach(function(t){ removeEventListener(t, load, {passive: true}); });
    var s = document.createElement('script'); s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=${GA_ID}';
    document.head.appendChild(s);
  }
  evts.forEach(function(t){ addEventListener(t, load, {passive: true, once: true}); });
  addEventListener('load', function(){ setTimeout(load, 3500); });
})();
document.addEventListener('click', function(e){ var a = e.target.closest && e.target.closest('a[href]'); if(!a) return; var h = a.getAttribute('href'); if(h.indexOf('mailto:')===0) gtag('event','contact_email'); else if(h.indexOf('tel:')===0) gtag('event','contact_phone'); });
`;
