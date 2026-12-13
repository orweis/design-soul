// Hover or focus a year in the run: the row under it names that year, and the link opens its letter. Nothing here is needed to use the page.
(function () {
  var out = document.getElementById('readout'), cta = document.getElementById('cta');
  if (!out || !cta) return;
  var rest = cta.href;
  function show(y, href) {
    out.querySelector('b').textContent = y;
    if (href) { cta.href = href; cta.textContent = 'Read the ' + y + ' letter'; }
    else { cta.href = rest; cta.textContent = 'Read the 2025 letter'; out.querySelector('b').textContent = '2025'; }
  }
  document.querySelectorAll('.run-d .col').forEach(function (g) {
    var a = g.closest('a'), t = a || g;
    function on() { if (a) show(g.dataset.y, a.getAttribute('href')); }
    function off() { show('2025', null); }
    t.addEventListener('mouseenter', on); t.addEventListener('mouseleave', off);
    if (a) { a.addEventListener('focus', on); a.addEventListener('blur', off); }
  });
})();
