/* ============================================================
   IDANICS / ITPC — Accessibility widget
   Standard: Israeli IS 5568 (WCAG 2.0 AA)
   Self-contained: injects button, panel, applies classes to <html>
   State persists in localStorage.
   ============================================================ */
(function () {
  'use strict';

  var STORAGE_KEY = 'idanics_a11y_v1';
  var MODES = {
    large:    { label: 'הגדלת טקסט',    group: 'size' },
    xlarge:   { label: 'הגדלה חזקה',    group: 'size' },
    contrast: { label: 'ניגודיות גבוהה', group: 'contrast' },
    links:    { label: 'הדגשת קישורים', group: 'links' },
    'no-anim':{ label: 'עצירת אנימציות', group: 'anim' },
    readable: { label: 'גופן קריא',      group: 'font' }
  };

  var state = load();

  // Inject button
  var btn = document.createElement('button');
  btn.className = 'a11y-btn';
  btn.setAttribute('aria-label', 'תפריט נגישות / Accessibility menu');
  btn.setAttribute('aria-expanded', 'false');
  btn.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true">' +
    '<circle cx="12" cy="4" r="2"/>' +
    '<path d="M19 13v-2c0-1-7-1-7-1s-7 0-7 1v2c0 .6.4 1 1 1h4v2l-2 5c-.2.5.1 1 .6 1.2.5.2 1-.1 1.2-.6L12 17l2.2 4.6c.2.5.7.8 1.2.6.5-.2.8-.7.6-1.2l-2-5v-2h4c.6 0 1-.4 1-1z"/>' +
    '</svg>';
  document.body.appendChild(btn);

  // Inject panel
  var panel = document.createElement('div');
  panel.className = 'a11y-panel';
  panel.setAttribute('role', 'dialog');
  panel.setAttribute('aria-label', 'תפריט נגישות');
  panel.innerHTML = [
    '<button class="a11y-close" aria-label="סגור תפריט">&times;</button>',
    '<h3>נגישות</h3>',
    '<ul>',
      '<li><button class="a11y-opt" data-mode="large">א+ ' + MODES.large.label + '</button></li>',
      '<li><button class="a11y-opt" data-mode="xlarge">א++ ' + MODES.xlarge.label + '</button></li>',
      '<li><button class="a11y-opt" data-mode="contrast">◐ ' + MODES.contrast.label + '</button></li>',
      '<li><button class="a11y-opt" data-mode="links">⎯ ' + MODES.links.label + '</button></li>',
      '<li><button class="a11y-opt" data-mode="no-anim">⏸ ' + MODES['no-anim'].label + '</button></li>',
      '<li><button class="a11y-opt" data-mode="readable">Aa ' + MODES.readable.label + '</button></li>',
    '</ul>',
    '<button class="a11y-reset">↻ איפוס הגדרות</button>',
    '<a class="a11y-statement" href="accessibility.html">הצהרת נגישות &larr;</a>'
  ].join('');
  document.body.appendChild(panel);

  // Apply saved state on load
  applyAll();
  syncButtons();

  // Button opens panel
  btn.addEventListener('click', function () {
    var open = panel.getAttribute('data-open') === 'true';
    panel.setAttribute('data-open', open ? 'false' : 'true');
    btn.setAttribute('aria-expanded', open ? 'false' : 'true');
    if (!open) panel.querySelector('.a11y-opt').focus();
  });

  // Close button
  panel.querySelector('.a11y-close').addEventListener('click', closePanel);

  // Esc closes
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && panel.getAttribute('data-open') === 'true') {
      closePanel();
      btn.focus();
    }
  });

  // Click outside closes
  document.addEventListener('click', function (e) {
    if (panel.getAttribute('data-open') !== 'true') return;
    if (panel.contains(e.target) || btn.contains(e.target)) return;
    closePanel();
  });

  // Option buttons: toggle mode
  panel.querySelectorAll('.a11y-opt').forEach(function (b) {
    b.addEventListener('click', function () {
      var mode = b.getAttribute('data-mode');
      toggleMode(mode);
    });
  });

  // Reset
  panel.querySelector('.a11y-reset').addEventListener('click', function () {
    state = {};
    save();
    applyAll();
    syncButtons();
  });

  function toggleMode(mode) {
    var group = MODES[mode].group;
    // Groups are mutually exclusive (e.g. large vs xlarge)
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

  function closePanel() {
    panel.setAttribute('data-open', 'false');
    btn.setAttribute('aria-expanded', 'false');
  }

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
