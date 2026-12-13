/* China Robotics Insider - Suche (DE) */
(function () {
  'use strict';
  var box = document.getElementById('search-input');
  var results = document.getElementById('search-results');
  var countEl = document.getElementById('search-count');
  if (!box || !results) return;

  function esc(s) {
    var d = document.createElement('div');
    d.textContent = s;
    return d.innerHTML;
  }

  function render() {
    var q = (box.value || '').trim().toLowerCase();
    if (!q) {
      countEl.textContent = '';
      results.innerHTML = '<p class="search-empty">Geben Sie einen Firmen-, Gründer- oder Produktnamen ein.</p>';
      return;
    }
    var index = window.SEARCH_INDEX || [];
    var hits = index.filter(function (p) {
      return (p.t + ' ' + p.k + ' ' + p.d + ' ' + p.cat).toLowerCase().indexOf(q) !== -1;
    });
    if (!hits.length) {
      countEl.textContent = '0 Treffer';
      results.innerHTML = '<p class="search-empty">Keine Treffer f\u00fcr \u201e' + esc(box.value.trim()) + '\u201c. Versuchen Sie \u201eUnitree\u201c, \u201eHumanoid\u201c oder \u201eGetriebe\u201c.</p>';
      return;
    }
    countEl.textContent = hits.length + ' Treffer';
    results.innerHTML = hits.map(function (p) {
      return '<article class="card search-hit">' +
        '<h3><a href="' + esc(p.u) + '">' + esc(p.t) + '</a></h3>' +
        '<p>' + esc(p.d) + '</p>' +
        '<div class="tag-row"><span class="tag teal">' + esc(p.cat) + '</span></div>' +
        '</article>';
    }).join('');
  }

  var params = new URLSearchParams(window.location.search);
  var q0 = params.get('q');
  if (q0) { box.value = q0; render(); }

  box.addEventListener('input', render);
  box.addEventListener('search', render);
})();
