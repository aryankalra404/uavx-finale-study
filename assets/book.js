/* C-DAWN finale study book: search, theme, keyboard, scroll position, question tools. No dependencies. */
(function () {
  var root = document.documentElement;
  var themeBtn = document.querySelector('.theme');
  function setTheme(t) {
    root.dataset.theme = t;
    try { localStorage.setItem('book-theme', t); } catch (e) {}
    themeBtn.textContent = t === 'dark' ? 'Light' : 'Dark';
  }
  if (!root.dataset.theme) { root.dataset.theme = 'light'; } // light on a first visit; the reader's choice is remembered
  themeBtn.textContent = root.dataset.theme === 'dark' ? 'Light' : 'Dark';
  themeBtn.addEventListener('click', function () { setTheme(root.dataset.theme === 'dark' ? 'light' : 'dark'); });

  // mobile contents
  var menu = document.querySelector('.menu');
  var side = document.getElementById('side');
  var scrim = document.createElement('div');
  scrim.className = 'scrim';
  document.body.appendChild(scrim);
  function setNav(open) {
    document.body.classList.toggle('nav-open', open);
    menu.setAttribute('aria-expanded', open ? 'true' : 'false');
    menu.textContent = open ? 'Close' : 'Contents';
    if (open) {
      var on = side.querySelector('a.here') || side.querySelector('a.on');
      if (on) on.scrollIntoView({ block: 'center' });
    }
  }
  menu.addEventListener('click', function () { setNav(!document.body.classList.contains('nav-open')); });
  scrim.addEventListener('click', function () { setNav(false); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && document.body.classList.contains('nav-open')) { setNav(false); menu.focus(); }
  });
  side.querySelectorAll('a').forEach(function (a) {
    a.addEventListener('click', function () { setNav(false); });
  });
  window.addEventListener('resize', function () { if (innerWidth > 820) setNav(false); });

  // open a question when its anchor is the target
  function openTarget() {
    var id = decodeURIComponent(location.hash.slice(1));
    if (!id) return;
    var el = document.getElementById(id);
    if (el && el.tagName === 'DETAILS') { el.open = true; }
  }
  window.addEventListener('hashchange', openTarget);
  openTarget();

  // expand / collapse all questions on the page
  var qs = document.querySelectorAll('details.qa');
  if (qs.length > 3) {
    var bar = document.createElement('div');
    bar.className = 'qa-tools';
    bar.innerHTML = '<button type="button" data-a="open">Open all answers</button>' +
      '<button type="button" data-a="close">Close all answers</button>' +
      '<span class="mute" style="font-size:13px;align-self:center">Test yourself: say the answer aloud, then open it.</span>';
    var h1 = document.querySelector('main h1');
    h1.parentNode.insertBefore(bar, h1.nextSibling);
    bar.addEventListener('click', function (e) {
      var a = e.target.getAttribute('data-a');
      if (!a) return;
      qs.forEach(function (d) { d.open = a === 'open'; });
    });
  }

  // scrollspy for the on-page list and the sidebar's section list
  var heads = Array.prototype.slice.call(document.querySelectorAll('main h2[id], main h3[id]'));
  var tocLinks = {};
  document.querySelectorAll('.toc a, .side ul.sub a').forEach(function (a) {
    var id = a.getAttribute('href').slice(1);
    (tocLinks[id] = tocLinks[id] || []).push(a);
  });
  function spy() {
    var y = window.scrollY + 90, cur = null, cur2 = null;
    for (var i = 0; i < heads.length; i++) {
      if (heads[i].offsetTop <= y) { cur = heads[i].id; if (heads[i].tagName === 'H2') cur2 = cur; } else break;
    }
    document.querySelectorAll('.toc a.here, .side a.here').forEach(function (a) { a.classList.remove('here'); });
    [cur, cur2].forEach(function (id) { (tocLinks[id] || []).forEach(function (a) { a.classList.add('here'); }); });
  }
  if (heads.length) { window.addEventListener('scroll', spy, { passive: true }); spy(); }

  // search
  var q = document.getElementById('q'), res = document.getElementById('results');
  var idx = window.BOOK_INDEX || [], sel = -1;
  function escH(s) { return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function snippet(x, terms) {
    var lx = x.toLowerCase(), at = -1;
    for (var i = 0; i < terms.length; i++) { at = lx.indexOf(terms[i]); if (at >= 0) break; }
    var s = x.slice(Math.max(0, at - 50), Math.max(0, at - 50) + 170);
    var out = escH(s);
    terms.forEach(function (t) {
      if (!t) return;
      out = out.replace(new RegExp('(' + t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'ig'), '<mark>$1</mark>');
    });
    return (at > 50 ? '… ' : '') + out;
  }
  function run() {
    var v = q.value.trim().toLowerCase();
    if (v.length < 2) { res.hidden = true; return; }
    var terms = v.split(/\s+/).filter(Boolean), hits = [];
    idx.forEach(function (e) {
      var t = e.t.toLowerCase(), x = e.x.toLowerCase(), score = 0;
      for (var i = 0; i < terms.length; i++) {
        var inT = t.indexOf(terms[i]) >= 0, inX = x.indexOf(terms[i]) >= 0;
        if (!inT && !inX) return;
        score += inT ? 10 : 1;
      }
      hits.push([score, e]);
    });
    hits.sort(function (a, b) { return b[0] - a[0]; });
    hits = hits.slice(0, 14);
    sel = -1;
    if (!hits.length) { res.innerHTML = '<div class="none">Nothing found. Try a number (e.g. 82.2) or a word (e.g. ETX).</div>'; res.hidden = false; return; }
    res.innerHTML = hits.map(function (h) {
      var e = h[1];
      return '<a href="' + e.p + '#' + e.a + '"><small>' + escH(e.c) + '</small><b>' + escH(e.t) + '</b><span>' + snippet(e.x, terms) + '</span></a>';
    }).join('');
    res.hidden = false;
  }
  q.addEventListener('input', run);
  q.addEventListener('keydown', function (e) {
    var items = res.querySelectorAll('a');
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      if (!items.length) return;
      e.preventDefault();
      sel = (sel + (e.key === 'ArrowDown' ? 1 : -1) + items.length) % items.length;
      items.forEach(function (a, i) { a.classList.toggle('sel', i === sel); });
    } else if (e.key === 'Enter') {
      var a = items[sel >= 0 ? sel : 0];
      if (a) { location.href = a.href; res.hidden = true; q.blur(); }
    } else if (e.key === 'Escape') {
      res.hidden = true; q.blur();
    }
  });
  res.addEventListener('click', function () { res.hidden = true; });
  document.addEventListener('click', function (e) { if (!e.target.closest('.search')) res.hidden = true; });

  // keyboard: / search, [ ] chapters, t top
  document.addEventListener('keydown', function (e) {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    var tag = (e.target.tagName || '').toLowerCase();
    if (tag === 'input' || tag === 'textarea') return;
    if (e.key === '/') { e.preventDefault(); q.focus(); q.select(); }
    else if (e.key === '[') { var p = document.querySelector('a[rel=prev]'); if (p) location.href = p.href; }
    else if (e.key === ']') { var n = document.querySelector('a[rel=next]'); if (n) location.href = n.href; }
    else if (e.key === 't') { window.scrollTo(0, 0); }
  });
})();
