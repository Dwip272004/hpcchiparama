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

  // leader filter by company
  document.querySelectorAll('[data-filter]').forEach(b => b.addEventListener('click', () => {
    document.querySelectorAll('[data-filter]').forEach(x => x.setAttribute('aria-pressed', x === b));
    document.querySelectorAll('.profile').forEach(l => { l.hidden = b.dataset.filter !== 'All' && l.dataset.firm !== b.dataset.filter; });
  }));
})();
