/* China Robotics Insider - 한국어 사이트 검색 */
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
      results.innerHTML = '<p class="search-empty">기업, 창업자, 제품명을 입력하면 사이트 전체에서 찾습니다.</p>';
      return;
    }
    var index = window.SEARCH_INDEX || [];
    var hits = index.filter(function (p) {
      return (p.t + ' ' + p.k + ' ' + p.d + ' ' + p.cat).toLowerCase().indexOf(q) !== -1;
    });
    if (!hits.length) {
      countEl.textContent = '0건';
      results.innerHTML = '<p class="search-empty">\u201c' + esc(box.value.trim()) + '\u201d에 대한 결과가 없습니다. \u201c유니트리\u201d, \u201c휴머노이드\u201d, \u201c감속기\u201d로 다시 시도해 보십시오.</p>';
      return;
    }
    countEl.textContent = hits.length + '건';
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
  if (q0) {
    box.value = q0;
    render();
  }

  box.addEventListener('input', render);
  box.addEventListener('search', render);
})();
