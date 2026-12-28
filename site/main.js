(() => {
  const nav = document.getElementById('nav');
  const menu = document.querySelector('.menu');
  const setMenu = open => { nav.classList.toggle('open', open); menu.setAttribute('aria-expanded', open); };
  menu.addEventListener('click', () => setMenu(!nav.classList.contains('open')));
  nav.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });

  document.querySelectorAll('form:not([method=dialog])').forEach(f => f.addEventListener('submit', e => {
    e.preventDefault();
    e.target.querySelector('[role=status]').textContent = 'Not connected yet: nothing was sent.';
  }));

  // gentle fade-in as sections scroll into view
  if ('IntersectionObserver' in window) {
    document.documentElement.classList.add('js');
    const io = new IntersectionObserver(entries => entries.forEach(x => {
      if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); }
    }));
    document.querySelectorAll('.reveal').forEach(el => io.observe(el));
  }

})();

// design flow: the section pins full screen and normal scrolling steps through the videos
document.querySelectorAll('.stages').forEach(function (section) {
  var scroller = section.querySelector('.scroller'), pin = section.querySelector('.pin'), track = section.querySelector('.track');
  var slides = section.querySelectorAll('.slide'), tabs = section.querySelectorAll('[data-go]');
  var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var index = -1, visible = false, queued = false;
  section.classList.add('ready');

  function video(i) { return slides[i].querySelector('video'); }
  function step() { return (scroller.offsetHeight - pin.offsetHeight) / (slides.length - 1); }
  function play() {
    var v = video(index);
    if (still) { if (v.readyState) v.currentTime = v.duration; return; }
    if (visible && !document.hidden && !v.ended) { var p = v.play(); if (p) p.catch(function () {}); } else v.pause();
  }
  function show(i) {
    if (i === index) return;
    if (index >= 0) video(index).pause();
    index = i;
    track.style.transform = 'translateY(' + (-100 * i) + '%)';
    slides.forEach(function (s, n) { s.setAttribute('aria-hidden', n !== i); s.classList.toggle('on', n === i); });
    tabs.forEach(function (t, n) { t.setAttribute('aria-current', n === i); t.classList.toggle('done', n <= i); });
    var v = video(i); v.preload = 'auto';
    if (v.readyState) v.currentTime = 0;
    if (i + 1 < slides.length) video(i + 1).preload = 'auto';
    play();
  }
  function update() {
    queued = false;
    var i = Math.round(-scroller.getBoundingClientRect().top / step());
    show(Math.max(0, Math.min(slides.length - 1, i)));
  }
  function onScroll() { if (!queued) { queued = true; requestAnimationFrame(update); } }
  function go(i) {
    i = Math.max(0, Math.min(slides.length - 1, i));
    window.scrollTo({ top: scroller.getBoundingClientRect().top + window.scrollY + i * step(), behavior: still ? 'auto' : 'smooth' });
  }

  section.querySelector('[data-prev]').addEventListener('click', function () { go(index - 1); });
  section.querySelector('[data-next]').addEventListener('click', function () { go(index + 1); });
  tabs.forEach(function (t) { t.addEventListener('click', function () { go(Number(t.dataset.go)); }); });
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  document.addEventListener('visibilitychange', play);
  new IntersectionObserver(function (entries) { visible = entries[0].isIntersecting; play(); }, { threshold: 0.4 }).observe(pin);
  update();
});
