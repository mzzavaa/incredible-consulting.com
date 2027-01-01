// Site override of the theme's nav.js. It also closes the phone menu when a link in
// it is followed or Escape is pressed, which the theme version did not do, so a link
// to a place on the same page left the menu open. Remove once the theme has the fix.
(function () {
  var nav = document.querySelector('[data-nav]');
  if (!nav) return;

  var ticking = false;
  function apply() {
    nav.classList.toggle('is-scrolled', window.scrollY > 24);
    ticking = false;
  }
  window.addEventListener('scroll', function () {
    if (!ticking) { window.requestAnimationFrame(apply); ticking = true; }
  }, { passive: true });
  apply();

  var burger = nav.querySelector('[data-nav-burger]');
  var drawer = document.querySelector('[data-nav-drawer]');
  if (!burger || !drawer) return;

  function setOpen(open) {
    drawer.classList.toggle('is-open', open);
    burger.setAttribute('aria-expanded', String(open));
    burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    document.body.style.overflow = open ? 'hidden' : '';
  }
  burger.addEventListener('click', function () {
    setOpen(!drawer.classList.contains('is-open'));
  });
  drawer.addEventListener('click', function (e) {
    if (e.target.closest('a')) setOpen(false);
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && drawer.classList.contains('is-open')) {
      setOpen(false);
      burger.focus();
    }
  });
})();
