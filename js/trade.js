/* =========================================================
   Trade — generic parametric supplier directory runtime
   Schema-agnostic: filters, spec columns and suppliers all
   come from the embedded JSON. One file serves every category.
   ========================================================= */
(function () {
  'use strict';

  var root = document.getElementById('trade-root');
  if (!root) return;

  var payload;
  try {
    payload = JSON.parse(document.getElementById('supplier-data').textContent);
  } catch (e) {
    root.innerHTML = '<p class="sup-empty">Supplier data failed to load.</p>';
    return;
  }

  var ALL = payload.suppliers || [];
  var FILTERS = payload.filters || [];
  var LABELS = payload.spec_labels || [];
  var state = {};
  var picks = [];

  var TIER_ORDER = { anchor: 0, challenger: 1, specialist: 2, incumbent: 3, benchmark: 4 };
  var TIER_LABEL = {
    anchor: 'Anchor', challenger: 'Challenger', specialist: 'Specialist',
    incumbent: 'Incumbent', benchmark: 'Benchmark'
  };

  FILTERS.forEach(function (f) { state[f.key] = []; });

  var grid = document.getElementById('supplier-grid');
  var filterRows = document.getElementById('filter-rows');
  var countEl = document.getElementById('result-count');
  var tray = document.getElementById('compare-tray');
  var trayItems = document.getElementById('compare-items');
  var compareBtn = document.getElementById('compare-go');
  var compareWrap = document.getElementById('compare-wrap');
  var compareBody = document.getElementById('compare-body');

  function esc(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;')
      .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }

  /* ---------- filter bar ---------- */
  function renderFilters() {
    if (!filterRows) return;
    filterRows.innerHTML = FILTERS.map(function (f, i) {
      var chips = f.options.map(function (o) {
        return '<button class="chip" type="button" data-group="' + esc(f.key) +
          '" data-value="' + esc(o.value) + '" aria-pressed="false">' + esc(o.label) + '</button>';
      }).join('');
      var reset = i === 0 ? '<button class="chip-reset" type="button" id="filter-reset">Reset</button>' : '';
      return '<div class="tf-row"><span class="tf-label">' + esc(f.label) + '</span>' + chips + reset + '</div>';
    }).join('');
  }

  /* ---------- filtering ---------- */
  function matches(s) {
    return FILTERS.every(function (f) {
      var want = state[f.key];
      if (!want.length) return true;
      var have = (s.attrs && s.attrs[f.key]) || [];
      return want.some(function (v) { return have.indexOf(v) !== -1; });
    });
  }

  function sorted(list) {
    var copy = list.slice();
    if (state.__sort === 'name') {
      copy.sort(function (a, b) { return a.name.localeCompare(b.name); });
    } else {
      copy.sort(function (a, b) {
        return (TIER_ORDER[a.tier] - TIER_ORDER[b.tier]) || a.name.localeCompare(b.name);
      });
    }
    return copy;
  }

  /* ---------- render ---------- */
  function card(s) {
    var picked = picks.indexOf(s.id) !== -1;
    var classes = 'sup-card' +
      (picked ? ' is-picked' : '') +
      (s.tier === 'benchmark' ? ' is-benchmark' : '');

    var specs = (s.specs || []).slice(0, 4).map(function (v, i) {
      return '<div><span>' + esc(LABELS[i] || '') + '</span><b>' + esc(v) + '</b></div>';
    }).join('');

    var profileLink = s.profile
      ? '<a href="../database/' + esc(s.profile) + '">Company profile</a>'
      : '<span style="color:var(--ink-300);font-size:12.5px;">No profile yet</span>';

    return '' +
      '<article class="' + classes + '" data-id="' + esc(s.id) + '">' +
        '<div class="sup-head">' +
          '<h3 class="sup-name">' + esc(s.name) + '<span>' + esc(s.name_zh) + ' · ' + esc(s.city) + '</span></h3>' +
          '<span class="sup-tier tier-' + esc(s.tier) + '">' + esc(TIER_LABEL[s.tier] || s.tier) + '</span>' +
        '</div>' +
        '<p class="sup-type">' + esc(s.type) + '</p>' +
        '<div class="sup-specs">' + specs + '</div>' +
        '<p class="sup-note">' + esc(s.note) + '</p>' +
        '<div class="sup-foot">' + profileLink +
          '<button class="sup-pick" type="button" data-pick="' + esc(s.id) + '" aria-pressed="' + picked + '">' +
            (picked ? 'Selected' : '+ Compare') +
          '</button>' +
        '</div>' +
      '</article>';
  }

  function render() {
    var list = sorted(ALL.filter(matches));
    grid.innerHTML = list.length
      ? list.map(card).join('')
      : '<p class="sup-empty">No supplier matches this combination. Loosen a filter or <button class="chip-reset" type="button" data-reset>reset all</button>.</p>';
    if (countEl) countEl.innerHTML = '<b>' + list.length + '</b> of ' + ALL.length + ' suppliers';
    syncURL();
  }

  /* ---------- URL state ---------- */
  function syncURL() {
    var p = new URLSearchParams();
    FILTERS.forEach(function (f) {
      if (state[f.key].length) p.set(f.key, state[f.key].join(','));
    });
    if (picks.length) p.set('picks', picks.join(','));
    if (state.__sort === 'name') p.set('sort', 'name');
    var q = p.toString();
    history.replaceState(null, '', q ? '?' + q : location.pathname);
  }

  function readURL() {
    var p = new URLSearchParams(location.search);
    FILTERS.forEach(function (f) {
      var v = p.get(f.key);
      if (v) {
        var valid = f.options.map(function (o) { return o.value; });
        state[f.key] = v.split(',').filter(function (x) { return valid.indexOf(x) !== -1; });
      }
    });
    if (p.get('sort')) state.__sort = p.get('sort');

    var pk = p.get('picks');
    if (pk) {
      picks = pk.split(',').filter(function (id) {
        return ALL.some(function (s) { return s.id === id; });
      }).slice(0, 3);
    }

    root.querySelectorAll('.chip[data-group]').forEach(function (btn) {
      var g = btn.getAttribute('data-group');
      var v = btn.getAttribute('data-value');
      btn.setAttribute('aria-pressed', state[g].indexOf(v) !== -1);
    });
    var sel = document.getElementById('sort-select');
    if (sel && state.__sort) sel.value = state.__sort;
  }

  /* ---------- compare ---------- */
  function renderTray() {
    if (!tray) return;
    tray.classList.toggle('is-open', picks.length > 0);
    document.body.classList.toggle('has-tray', picks.length > 0);
    trayItems.innerHTML = picks.map(function (id) {
      var s = ALL.filter(function (x) { return x.id === id; })[0];
      if (!s) return '';
      return '<span class="ct-tag">' + esc(s.name) +
        '<button type="button" data-unpick="' + esc(id) + '" aria-label="Remove ' + esc(s.name) + '">&times;</button></span>';
    }).join('');
    if (compareBtn) compareBtn.disabled = picks.length < 2;
    syncURL();
  }

  function renderCompare() {
    if (!compareWrap || !compareBody) return;
    var chosen = picks.map(function (id) {
      return ALL.filter(function (x) { return x.id === id; })[0];
    }).filter(Boolean);

    var head = '<thead><tr><th>Field</th>' +
      chosen.map(function (s) { return '<th>' + esc(s.name) + '</th>'; }).join('') +
      '</tr></thead>';

    var rows = [
      ['City', function (s) { return esc(s.city) + ', ' + esc(s.country); }],
      ['Status', function (s) { return esc(s.status) + ' · ' + esc(s.ticker); }],
      ['Product line', function (s) { return esc(s.type); }]
    ];
    LABELS.forEach(function (label, i) {
      rows.push([label, function (s) { return esc((s.specs || [])[i] || '—'); }]);
    });
    rows.push(['Positioning', function (s) { return esc(TIER_LABEL[s.tier] || s.tier); }]);
    rows.push(['Note', function (s) { return esc(s.note); }]);

    var body = '<tbody>' + rows.map(function (r) {
      return '<tr><th scope="row">' + esc(r[0]) + '</th>' +
        chosen.map(function (s) { return '<td>' + r[1](s) + '</td>'; }).join('') + '</tr>';
    }).join('') + '</tbody>';

    compareBody.innerHTML = head + body;
    compareWrap.hidden = false;
  }

  /* ---------- events ---------- */
  root.addEventListener('click', function (e) {
    var chip = e.target.closest('.chip[data-group]');
    if (chip) {
      var g = chip.getAttribute('data-group');
      var v = chip.getAttribute('data-value');
      var i = state[g].indexOf(v);
      if (i === -1) state[g].push(v); else state[g].splice(i, 1);
      chip.setAttribute('aria-pressed', i === -1);
      render();
      return;
    }

    if (e.target.closest('[data-reset]') || e.target.closest('#filter-reset')) {
      FILTERS.forEach(function (f) { state[f.key] = []; });
      root.querySelectorAll('.chip[data-group]').forEach(function (b) {
        b.setAttribute('aria-pressed', 'false');
      });
      render();
      return;
    }

    var pick = e.target.closest('[data-pick]');
    if (pick) {
      var id = pick.getAttribute('data-pick');
      var idx = picks.indexOf(id);
      if (idx === -1) {
        if (picks.length >= 3) return;
        picks.push(id);
      } else {
        picks.splice(idx, 1);
      }
      pick.setAttribute('aria-pressed', idx === -1);
      pick.textContent = idx === -1 ? 'Selected' : '+ Compare';
      var host = pick.closest('.sup-card');
      if (host) host.classList.toggle('is-picked', idx === -1);
      renderTray();
      return;
    }

    var unpick = e.target.closest('[data-unpick]');
    if (unpick) {
      var uid = unpick.getAttribute('data-unpick');
      picks.splice(picks.indexOf(uid), 1);
      var btn = root.querySelector('[data-pick="' + uid + '"]');
      if (btn) {
        btn.setAttribute('aria-pressed', 'false');
        btn.textContent = '+ Compare';
        var c = btn.closest('.sup-card');
        if (c) c.classList.remove('is-picked');
      }
      renderTray();
      return;
    }

    if (e.target.closest('#compare-go')) {
      renderCompare();
      if (compareWrap) compareWrap.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  });

  var sortSel = document.getElementById('sort-select');
  if (sortSel) {
    sortSel.addEventListener('change', function () {
      state.__sort = sortSel.value === 'name' ? 'name' : 'tier';
      render();
    });
  }

  renderFilters();
  readURL();
  render();
  renderTray();
  if (picks.length >= 2) renderCompare();
})();
