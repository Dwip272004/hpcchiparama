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

// header: clear over the hero, solid once the page moves or the menu opens
(function () {
  var header = document.querySelector('header'), menu = document.querySelector('.menu');
  function paint() { header.classList.toggle('solid', window.scrollY > 20 || menu.getAttribute('aria-expanded') === 'true'); }
  window.addEventListener('scroll', paint, { passive: true });
  header.addEventListener('click', paint);
  paint();
})();

// home: the seven chip clips play one after another behind the headline
document.querySelectorAll('.cine').forEach(function (cine) {
  var films = cine.querySelectorAll('video'), button = cine.querySelector('.cine-pause');
  var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var clip = 1, front = 0, paused = still, visible = true;
  function src(n) { return 'videos/stage-' + n + '.mp4'; }
  function sync() {
    var v = films[front];
    if (!paused && visible && !v.ended) { var p = v.play(); if (p) p.catch(function () {}); } else v.pause();
    button.textContent = paused ? '▶' : '❚❚';
    button.setAttribute('aria-label', (paused ? 'Play' : 'Pause') + ' background video');
  }
  function queue() { films[1 - front].src = src(clip % 7 + 1); }
  films.forEach(function (v) {
    v.addEventListener('ended', function () {
      if (v !== films[front]) return;
      setTimeout(function () {
        if (paused) return;
        var next = films[1 - front];
        clip = clip % 7 + 1; front = 1 - front;
        next.classList.add('on'); v.classList.remove('on'); sync();
        setTimeout(queue, 900);
      }, 600);
    });
  });
  button.addEventListener('click', function () {
    paused = !paused;
    if (!paused && films[front].ended) films[front].currentTime = 0;
    sync();
  });
  new IntersectionObserver(function (e) { visible = e[0].isIntersecting; sync(); }).observe(cine);
  if (still) films[0].src = src(5) + '#t=2.9';
  queue(); sync();
});

// motion: staggered reveals, drawn flow line, lit statement, gentle parallax, progress bar
(function () {
  var header = document.querySelector('header');
  var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var words = [];

  if (!still && 'IntersectionObserver' in window) {
    document.documentElement.classList.add('motion');

    var items = [].filter.call(document.querySelectorAll(
      'main section h2, main section .mono-tag, main section .wrap>.eyebrow, main .intro, .cap-photo, .cap>div:last-child, .card, .h-card, .h-ind, .h-list a, .h-flow li, .h-aside>p, .h-aside>img, .h-aside>.pill, .index-list a, .checks li, .profile, .people-row a, .advisors>div, .faq details, .flow.plain li, .prose>*, .facts>div, tbody tr, .foot>div'
    ), function (el) { return !el.closest('.stages'); });

    var io = new IntersectionObserver(function (entries) {
      var n = 0;
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        var el = e.target, delay = Math.min(n++, 7) * 90;
        io.unobserve(el);
        el.style.setProperty('--d', delay + 'ms');
        el.classList.add('go');
        // hand the element back to its normal styles, so hover effects work
        setTimeout(function () { el.classList.remove('m', 'go'); el.style.removeProperty('--d'); }, delay + 1700);
      });
    }, { rootMargin: '0px 0px -6% 0px' });
    items.forEach(function (el) { el.classList.add('m'); io.observe(el); });

    var trace = document.querySelector('.h-flow ol');
    if (trace) new IntersectionObserver(function (e, o) {
      if (e[0].isIntersecting) { trace.classList.add('drawn'); o.disconnect(); }
    }, { threshold: 0.3 }).observe(trace);

    var statement = document.querySelector('.h-statement');
    if (statement) {
      (function split(node) {
        [].slice.call(node.childNodes).forEach(function (child) {
          if (child.nodeType !== 3) return split(child);
          var frag = document.createDocumentFragment();
          child.textContent.split(/(\s+)/).forEach(function (part) {
            if (!part.trim()) { frag.appendChild(document.createTextNode(part)); return; }
            var span = document.createElement('span');
            span.className = 'w'; span.textContent = part; span.style.opacity = 0.14;
            words.push(span); frag.appendChild(span);
          });
          node.replaceChild(frag, child);
        });
      })(statement);
    }
  }

  var banner = document.querySelector('.page-hero>img'), film = document.querySelector('.cine-film');
  var ticking = false;
  function frame() {
    ticking = false;
    var y = window.scrollY, h = window.innerHeight;
    var room = document.documentElement.scrollHeight - h;
    header.style.setProperty('--p', room > 0 ? Math.min(y / room, 1) : 0);
    if (still) return;
    if (y < h * 1.2) {
      if (banner) banner.style.transform = 'translateY(' + y * 0.28 + 'px)';
      if (film) film.style.transform = 'translateY(' + y * 0.22 + 'px)';
    }
    if (words.length) {
      var top = words[0].parentElement.closest('.h-statement').getBoundingClientRect().top;
      var done = Math.max(0, Math.min(1, (h * 0.9 - top) / (h * 0.55)));
      words.forEach(function (w, i) { w.style.opacity = i / words.length < done ? 1 : 0.14; });
    }
  }
  function queue() { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }
  window.addEventListener('scroll', queue, { passive: true });
  window.addEventListener('resize', queue);
  frame();
})();
