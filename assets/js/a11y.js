/* ============================================================
   IDANICS / ITPC — Accessibility widget
   Standard: Israeli IS 5568 (WCAG 2.0 AA)

   Keyboard shortcuts (all Alt+key):
     Alt+A  — open / close accessibility menu
     Alt+=  — enlarge text (cycles off → L → XL → off)
     Alt+-  — shrink text (cycles the other way)
     Alt+C  — toggle high contrast
     Alt+L  — toggle link underlining
     Alt+M  — toggle motion / animation pause
     Alt+F  — toggle readable font
     Alt+R  — reset all accessibility settings
     Esc    — close menu
   ============================================================ */
(function () {
  'use strict';

  var STORAGE_KEY = 'idanics_a11y_v1';
  var MODES = {
    large:    { label: 'הגדלת טקסט',    group: 'size', key: '=',  keyLabel: 'Alt + =' },
    xlarge:   { label: 'הגדלה חזקה',    group: 'size', key: '+',  keyLabel: 'Alt + =' },
    contrast: { label: 'ניגודיות גבוהה', group: 'contrast', key: 'c', keyLabel: 'Alt + C' },
    links:    { label: 'הדגשת קישורים', group: 'links',    key: 'l', keyLabel: 'Alt + L' },
    'no-anim':{ label: 'עצירת אנימציות', group: 'anim',    key: 'm', keyLabel: 'Alt + M' },
    readable: { label: 'גופן קריא',      group: 'font',    key: 'f', keyLabel: 'Alt + F' }
  };

  var state = load();

  // ---------- Button ----------
  var btn = document.createElement('button');
  btn.className = 'a11y-btn';
  btn.setAttribute('aria-label', 'תפריט נגישות (Alt+A) / Accessibility menu');
  btn.setAttribute('aria-expanded', 'false');
  btn.setAttribute('title', 'נגישות — Alt+A');
  btn.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true">' +
    '<circle cx="12" cy="4" r="2"/>' +
    '<path d="M19 13v-2c0-1-7-1-7-1s-7 0-7 1v2c0 .6.4 1 1 1h4v2l-2 5c-.2.5.1 1 .6 1.2.5.2 1-.1 1.2-.6L12 17l2.2 4.6c.2.5.7.8 1.2.6.5-.2.8-.7.6-1.2l-2-5v-2h4c.6 0 1-.4 1-1z"/>' +
    '</svg>';
  document.body.appendChild(btn);

  // ---------- Panel ----------
  var panel = document.createElement('div');
  panel.className = 'a11y-panel';
  panel.setAttribute('role', 'dialog');
  panel.setAttribute('aria-label', 'תפריט נגישות');
  panel.innerHTML = [
    '<button class="a11y-close" aria-label="סגור תפריט">&times;</button>',
    '<h3>נגישות</h3>',
    '<ul>',
      row('large',    'א+ הגדלת טקסט',    'Alt + ='),
      row('xlarge',   'א++ הגדלה חזקה',    'Alt + ='),
      row('contrast', '◐ ניגודיות גבוהה', 'Alt + C'),
      row('links',    '⎯ הדגשת קישורים',  'Alt + L'),
      row('no-anim',  '⏸ עצירת אנימציות', 'Alt + M'),
      row('readable', 'Aa גופן קריא',      'Alt + F'),
    '</ul>',
    '<button class="a11y-reset" title="Alt + R">↻ איפוס הגדרות <span class="a11y-kbd">Alt + R</span></button>',
    '<a class="a11y-statement" href="accessibility.html">הצהרת נגישות &larr;</a>'
  ].join('');
  document.body.appendChild(panel);

  function row(mode, label, kbd) {
    return '<li><button class="a11y-opt" data-mode="' + mode + '" title="' + kbd + '">' +
           '<span class="a11y-lbl">' + label + '</span>' +
           '<span class="a11y-kbd">' + kbd + '</span>' +
           '</button></li>';
  }

  // Apply saved state on load
  applyAll();
  syncButtons();

  // ---------- Click handlers ----------
  btn.addEventListener('click', togglePanel);
  panel.querySelector('.a11y-close').addEventListener('click', closePanel);

  panel.querySelectorAll('.a11y-opt').forEach(function (b) {
    b.addEventListener('click', function () {
      toggleMode(b.getAttribute('data-mode'));
    });
  });

  panel.querySelector('.a11y-reset').addEventListener('click', resetAll);

  // Close when clicking outside
  document.addEventListener('click', function (e) {
    if (panel.getAttribute('data-open') !== 'true') return;
    if (panel.contains(e.target) || btn.contains(e.target)) return;
    closePanel();
  });

  // ---------- Keyboard shortcuts ----------
  document.addEventListener('keydown', function (e) {
    // Esc closes panel regardless of focus
    if (e.key === 'Escape' && panel.getAttribute('data-open') === 'true') {
      e.preventDefault();
      closePanel();
      btn.focus();
      return;
    }

    // Only trigger Alt-shortcuts without Ctrl/Meta/Shift modifiers
    if (!e.altKey || e.ctrlKey || e.metaKey) return;

    // Don't hijack shortcuts while the user is typing in a form field
    var t = e.target;
    if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.isContentEditable)) return;

    var k = (e.key || '').toLowerCase();

    // Alt+A — toggle menu
    if (k === 'a') { e.preventDefault(); togglePanel(); return; }

    // Alt+R — reset
    if (k === 'r') { e.preventDefault(); resetAll(); announce('נגישות אופסה'); return; }

    // Alt+= / Alt++ — enlarge text (cycles off → L → XL → off)
    if (k === '=' || k === '+') {
      e.preventDefault();
      cycleSize(+1);
      return;
    }
    // Alt+- — shrink text
    if (k === '-' || k === '_') {
      e.preventDefault();
      cycleSize(-1);
      return;
    }

    // Alt+C/L/M/F — toggle individual modes
    var map = { c: 'contrast', l: 'links', m: 'no-anim', f: 'readable' };
    if (map[k]) {
      e.preventDefault();
      toggleMode(map[k]);
      announce(MODES[map[k]].label + (state[map[k]] ? ' הופעל' : ' כובה'));
    }
  });

  // ---------- Core functions ----------
  function togglePanel() {
    var open = panel.getAttribute('data-open') === 'true';
    panel.setAttribute('data-open', open ? 'false' : 'true');
    btn.setAttribute('aria-expanded', open ? 'false' : 'true');
    if (!open) {
      var first = panel.querySelector('.a11y-opt');
      if (first) first.focus();
    }
  }
  function closePanel() {
    panel.setAttribute('data-open', 'false');
    btn.setAttribute('aria-expanded', 'false');
  }

  function toggleMode(mode) {
    if (!MODES[mode]) return;
    var group = MODES[mode].group;
    if (state[mode]) {
      delete state[mode];
    } else {
      Object.keys(state).forEach(function (k) {
        if (MODES[k] && MODES[k].group === group) delete state[k];
      });
      state[mode] = true;
    }
    save();
    applyAll();
    syncButtons();
  }

  function cycleSize(dir) {
    // States: none → large → xlarge → none (if dir=+1)
    var cur = state.large ? 'large' : state.xlarge ? 'xlarge' : 'none';
    var order = dir > 0
      ? { none: 'large', large: 'xlarge', xlarge: 'none' }
      : { none: 'xlarge', xlarge: 'large', large: 'none' };
    var next = order[cur];
    delete state.large; delete state.xlarge;
    if (next !== 'none') state[next] = true;
    save(); applyAll(); syncButtons();
    announce(next === 'none' ? 'גודל טקסט רגיל' : (next === 'large' ? 'טקסט מוגדל' : 'טקסט מוגדל חזק'));
  }

  function resetAll() {
    state = {};
    save();
    applyAll();
    syncButtons();
  }

  function applyAll() {
    var html = document.documentElement;
    Object.keys(MODES).forEach(function (m) {
      html.classList.toggle('a11y-' + m, !!state[m]);
    });
  }

  function syncButtons() {
    panel.querySelectorAll('.a11y-opt').forEach(function (b) {
      var m = b.getAttribute('data-mode');
      b.setAttribute('data-on', state[m] ? 'true' : 'false');
      b.setAttribute('aria-pressed', state[m] ? 'true' : 'false');
    });
  }

  // ---------- Live-region announcements (for screen readers) ----------
  var live = document.createElement('div');
  live.setAttribute('aria-live', 'polite');
  live.setAttribute('aria-atomic', 'true');
  live.style.cssText = 'position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);';
  document.body.appendChild(live);
  function announce(msg) {
    live.textContent = '';
    setTimeout(function () { live.textContent = msg; }, 50);
  }

  // ---------- Storage ----------
  function load() {
    try {
      var raw = localStorage.getItem(STORAGE_KEY);
      return raw ? JSON.parse(raw) : {};
    } catch (e) { return {}; }
  }
  function save() {
    try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch (e) {}
  }
})();
