(() => {
  document.documentElement.classList.add('js');
  // The shout ticker: pause on the button (hover and focus pause in CSS).
  const ticker = document.getElementById('ticker');
  const btn = ticker && ticker.querySelector('.tick-btn');
  if (btn) btn.addEventListener('click', () => {
    const paused = ticker.classList.toggle('is-paused');
    btn.setAttribute('aria-pressed', String(paused));
    btn.textContent = paused ? btn.dataset.play : btn.dataset.pause;
  });
  // One open dropdown at a time in the nav.
  const menus = [...document.querySelectorAll('.nav details')];
  menus.forEach((d) => d.addEventListener('toggle', () => { if (d.open) menus.forEach((o) => { if (o !== d) o.open = false; }); }));
  document.addEventListener('click', (e) => { if (!e.target.closest('.nav')) menus.forEach((d) => { d.open = false; }); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') menus.forEach((d) => { if (d.open) { d.open = false; d.querySelector('summary').focus(); } }); });
  // The search: filters the twelve offers on this page; van and business go to the live site's own pages.
  const form = document.getElementById('search');
  const rows = [...document.querySelectorAll('.offer')];
  const result = document.getElementById('result');
  const model = document.getElementById('f-model');
  document.getElementById('f-make').addEventListener('change', (ev) => {
    const mk = ev.target.value;
    [...model.options].forEach((o) => { if (o.value) o.hidden = !!mk && o.dataset.make !== mk; });
    if (model.selectedOptions[0] && model.selectedOptions[0].hidden) model.value = '';
  });
  form.addEventListener('submit', (ev) => {
    const d = new FormData(form);
    if (d.get('vehicle') === 'van') return void (ev.preventDefault(), location.assign('https://www.lingscars.com/van-lease-deals/'));
    if (d.get('type') === 'business') return void (ev.preventDefault(), location.assign('https://www.lingscars.com/leasing/business-car-leasing-deals/'));
    ev.preventDefault();
    const mk = d.get('make'), md = d.get('model'), bd = d.get('body'), bu = Number(d.get('budget')) || Infinity;
    let shown = 0;
    rows.forEach((r) => {
      const ok = (!mk || r.dataset.make === mk) && (!md || r.dataset.model === md) && (!bd || r.dataset.body === bd) && Number(r.dataset.price) <= bu;
      r.hidden = !ok; if (ok) shown++;
    });
    result.textContent = '';
    result.classList.toggle('is-empty', !shown);
    if (!shown) {
      result.append('No special offers match that yet. Ring ');
      const tel = document.createElement('a'); tel.href = 'tel:01914609444'; tel.textContent = '0191 460 9444'; result.append(tel, ', or ');
      const all = document.createElement('a');
      all.href = mk ? 'https://www.lingscars.com/' + mk.toLowerCase().replace(/[^a-z0-9]+/g, '-') + '-car-lease-deals/' : 'https://www.lingscars.com/leasing/personal-car-leasing-deals/';
      all.textContent = mk ? 'see every ' + mk + ' deal' : 'see every deal';
      result.append(all, '.');
    } else {
      result.textContent = shown === rows.length ? 'All ' + shown + ' special offers.' : shown + ' of ' + rows.length + ' special offers match.';
    }
    document.getElementById('h-offers').scrollIntoView({ block: 'start' });
  });
})();
