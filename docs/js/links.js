/* Elementa Farms links page.
   General QR (links.elementafarms.com, placed anywhere)   -> first card "See our menu": the view-only menu, no ordering.
   Table QR   (links.elementafarms.com/?t=5&k=<key>)        -> first card "Order food": straight to that table's ordering menu.
   Table keys only ever come from the table's own QR, so ordering is possible only when sitting at a table. */
(() => {
  const ORDER = 'https://order.elementafarms.com/';
  const MENU = ORDER + 'menu.html';
  const $ = s => document.querySelector(s);
  const order = $('#o-order'), title = $('#order-title'), sub = $('#order-sub'), chip = $('#table-chip');
  const toast = $('#toast');

  function setTable(tb) {
    order.href = `${ORDER}?t=${tb.id}&k=${tb.key}`;
    order.classList.add('primary');
    title.textContent = 'Order food';
    sub.textContent = `Table ${tb.id}${tb.area ? ' · ' + tb.area : ''}: order right from your phone`;
    chip.innerHTML = `You're at <b>Table ${tb.id}</b>`;
    chip.hidden = false;
  }
  function menuOnly() {
    order.href = MENU;
    order.classList.remove('primary');
    title.textContent = 'See our menu';
    sub.textContent = 'Every dish, with photos and prices';
    chip.hidden = true;
  }

  const q = new URLSearchParams(location.search);
  const t = q.get('t') || '', k = q.get('k') || '';
  if (/^\d{1,3}$/.test(t) && /^[a-z0-9]{6}$/.test(k)) {
    setTable({ id: +t, key: k, area: '' });                       // right away; confirmed below
    fetch('data/tables.json', { cache: 'no-cache' })
      .then(r => r.json())
      .then(list => { const tb = list.find(x => x.id === +t && x.key === k); tb ? setTable(tb) : menuOnly(); })
      .catch(() => { /* offline: keep the link, the ordering app checks the key itself */ });
  }

  /* remember what was tapped (tick on the card) and say thanks when they come back */
  const KEY = 'el-done';
  const done = new Set((() => { try { return JSON.parse(sessionStorage.getItem(KEY) || '[]'); } catch (e) { return []; } })());
  const paint = () => document.querySelectorAll('.opt').forEach(a => a.classList.toggle('done', done.has(a.dataset.k)));
  paint();
  let away = false;
  document.querySelectorAll('.opt').forEach(a => a.addEventListener('click', () => {
    done.add(a.dataset.k);
    try { sessionStorage.setItem(KEY, JSON.stringify([...done])); } catch (err) { /* private mode */ }
    away = true;
    setTimeout(paint, 400);
  }));
  let tt = 0;
  function say(msg) { toast.textContent = msg; toast.classList.add('on'); clearTimeout(tt); tt = setTimeout(() => toast.classList.remove('on'), 3200); }
  const back = () => {
    if (!away || document.hidden) return;
    away = false; paint();
    say(done.size >= 4 ? 'Thank you! See you again soon.' : 'Thank you! Anything else?');
  };
  document.addEventListener('visibilitychange', back);
  addEventListener('pageshow', e => { if (e.persisted) back(); });
})();
