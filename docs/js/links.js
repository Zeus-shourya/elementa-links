/* Elementa Farms links page.
   A table QR opens  links.elementafarms.com/?t=5&k=<key>  -> "Order food" goes straight to that table's menu.
   The plain QR (no table) shows a short "order from your table" sheet instead, so table keys never leave the tables. */
(() => {
  const ORDER = 'https://order.elementafarms.com/';
  const $ = s => document.querySelector(s);
  const order = $('#o-order'), sub = $('#order-sub'), chip = $('#table-chip');
  const sheet = $('#sheet'), toast = $('#toast');
  let table = null;

  function setTable(tb) {
    table = tb;
    order.href = `${ORDER}?t=${tb.id}&k=${tb.key}`;
    order.classList.add('primary');
    sub.textContent = `Table ${tb.id}${tb.area ? ' · ' + tb.area : ''}: the menu opens on your phone`;
    chip.innerHTML = `You're at <b>Table ${tb.id}</b>`;
    chip.hidden = false;
  }
  function clearTable() {
    table = null;
    order.href = 'https://elementafarms.com/dining/#menu';
    order.classList.remove('primary');
    sub.textContent = 'Browse our menu and order right from your table';
    chip.hidden = true;
  }

  const q = new URLSearchParams(location.search);
  const t = q.get('t') || '', k = q.get('k') || '';
  if (/^\d{1,3}$/.test(t) && /^[a-z0-9]{6}$/.test(k)) {
    setTable({ id: +t, key: k, area: '' });                       // right away; confirmed below
    fetch('data/tables.json', { cache: 'no-cache' })
      .then(r => r.json())
      .then(list => { const tb = list.find(x => x.id === +t && x.key === k); tb ? setTable(tb) : clearTable(); })
      .catch(() => { /* offline: keep the link, the ordering app checks the key itself */ });
  }

  /* order without a table -> explain, never guess a table */
  let lastFocus = null;
  function openSheet() { lastFocus = document.activeElement; sheet.hidden = false; $('.sheet-x').focus(); }
  function closeSheet() { sheet.hidden = true; if (lastFocus) lastFocus.focus(); }
  sheet.addEventListener('click', e => { if (e.target.closest('[data-close]')) closeSheet(); });
  addEventListener('keydown', e => { if (e.key === 'Escape' && !sheet.hidden) closeSheet(); });

  /* remember what was tapped (tick on the card) and say thanks when they come back */
  const KEY = 'el-done';
  const done = new Set((() => { try { return JSON.parse(sessionStorage.getItem(KEY) || '[]'); } catch (e) { return []; } })());
  const paint = () => document.querySelectorAll('.opt').forEach(a => a.classList.toggle('done', done.has(a.dataset.k)));
  paint();
  let away = false;
  document.querySelectorAll('.opt').forEach(a => a.addEventListener('click', e => {
    if (a === order && !table) { e.preventDefault(); openSheet(); return; }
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
