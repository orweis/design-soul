// Hover or focus a year in the run: its row is read out beside the button. Nothing here is needed to use the page.
(function () {
  var out = document.getElementById('readout'), cta = document.getElementById('cta');
  if (!out || !cta) return;
  var rest = { y: '2025', b: '10.9', href: cta.href };
  function show(y, b, href) {
    out.querySelector('b').textContent = y;
    out.querySelector('span').textContent = b;
    if (href) { cta.href = href; cta.textContent = 'Read the ' + y + ' letter'; }
    else { cta.href = rest.href; cta.textContent = 'Read the 2025 letter'; }
  }
  document.querySelectorAll('.run-d .col').forEach(function (g) {
    var a = g.closest('a'), t = a || g;
    function on() { show(g.dataset.y, g.dataset.b, a ? a.getAttribute('href') : null); }
    function off() { show(rest.y, rest.b, rest.href); }
    t.addEventListener('mouseenter', on); t.addEventListener('mouseleave', off);
    if (a) { a.addEventListener('focus', on); a.addEventListener('blur', off); }
  });
})();
