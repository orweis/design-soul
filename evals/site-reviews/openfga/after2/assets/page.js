(function () {
  // Objects and tuples quoted from the OpenFGA docs (Configuration Language; Direct Access guide).
  var nodes = [
    { id: 'anne', label: 'user:anne', fx: .56, fy: .17, side: 't' },
    { id: 'planning', label: 'folder:planning', fx: .8, fy: .17, side: 't' },
    { id: 'roadmap', label: 'document:new-roadmap', fx: .8, fy: .43, side: 'l' },
    { id: 'contoso', label: 'team:contoso', fx: .56, fy: .47, side: 'l' },
    { id: 'product', label: 'team:product', fx: .7, fy: .6, side: 'b' },
    { id: 'all', label: 'user:*', fx: .92, fy: .6, side: 't' },
    { id: 'bob', label: 'user:bob', fx: .46, fy: .84, side: 'l' },
    { id: 'notes', label: 'document:meeting_notes.doc', fx: .58, fy: .84, side: 't' }
  ];
  var nodesNarrow = [
    { id: 'anne', label: 'user:anne', fx: .1, fy: .1, side: 'r' },
    { id: 'planning', label: 'folder:planning', fx: .5, fy: .3, side: 'r' },
    { id: 'roadmap', label: 'document:new-roadmap', fx: .1, fy: .58, side: 'r' },
    { id: 'contoso', label: 'team:contoso', fx: .5, fy: .78, side: 'r' },
    { id: 'product', label: 'team:product', fx: .1, fy: .93, side: 'r' }
  ];
  var edges = [
    { id: 'e1', from: 'anne', to: 'planning', rel: 'viewer' },
    { id: 'e2', from: 'planning', to: 'roadmap', rel: 'parent_folder' },
    { id: 'e3', from: 'anne', to: 'contoso', rel: 'member' },
    { id: 'e4', from: 'contoso', to: 'product', rel: 'member' },
    { id: 'e5', from: 'all', to: 'product', rel: 'member' },
    { id: 'e6', from: 'bob', to: 'notes', rel: 'editor' }
  ];
  var edgesNarrow = [
    { id: 'e1', from: 'anne', to: 'planning', rel: 'viewer' },
    { id: 'e2', from: 'planning', to: 'roadmap', rel: 'parent_folder' },
    { id: 'e4', from: 'contoso', to: 'product', rel: 'member' }
  ];
  var svg = document.querySelector('svg.field');
  var pauseBtn = document.getElementById('pause');
  var field = null;
  function opts() {
    var narrow = svg.getBoundingClientRect().width < 700;
    return {
      nodes: nodes, nodesNarrow: nodesNarrow, edges: narrow ? edgesNarrow : edges,
      clear: narrow ? [] : [document.getElementById('hero-copy'), document.getElementById('hero-check')],
      checks: [{ user: 'anne', object: 'roadmap', path: ['e1', 'e2'] }],
      density: 0.05, seed: (window.FIELD_SEED != null ? window.FIELD_SEED : undefined)
    };
  }
  if (svg && window.OpenFGAField) {
    field = new window.OpenFGAField(svg, opts());
    var w = window.innerWidth, t;
    window.addEventListener('resize', function () {
      if (window.innerWidth === w) return;
      w = window.innerWidth; clearTimeout(t);
      t = setTimeout(function () { field.o = opts(); field.draw(); field.pause(pauseBtn.getAttribute('aria-pressed') === 'true'); }, 200);
    });
    if (field.reduce) { pauseBtn.disabled = true; pauseBtn.textContent = 'Field is still'; }
    pauseBtn.addEventListener('click', function () {
      var on = pauseBtn.getAttribute('aria-pressed') !== 'true';
      pauseBtn.setAttribute('aria-pressed', on ? 'true' : 'false');
      pauseBtn.textContent = on ? 'Play the field' : 'Pause the field';
      field.pause(on);
    });
  }
  var copy = document.getElementById('copy');
  if (copy) copy.addEventListener('click', function () {
    var text = document.getElementById('docker-snippet').textContent;
    var done = function () {
      copy.setAttribute('data-copied', 'true');
      document.getElementById('copy-status').textContent = 'Command copied';
      setTimeout(function () { copy.setAttribute('data-copied', 'false'); document.getElementById('copy-status').textContent = ''; }, 2000);
    };
    if (navigator.clipboard) navigator.clipboard.writeText(text).then(done, function () {});
  });
})();
(function () {
  // The owner's terminal recording plays when it scrolls into view; still under reduced motion.
  var v = document.getElementById('rec');
  if (!v || !('IntersectionObserver' in window)) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } else { v.pause(); } });
  }, { threshold: 0.4 }).observe(v);
})();
