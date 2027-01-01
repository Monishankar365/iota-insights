(() => {
  const script = document.querySelector('script[data-counter-endpoint]');
  const endpoint = script?.dataset.counterEndpoint;
  if (!endpoint) return;
  let base;
  try { base = new URL(endpoint); } catch { return; }
  if (base.protocol !== 'https:' && !['localhost', '127.0.0.1'].includes(base.hostname)) return;
  const optedOut = () => navigator.globalPrivacyControl || navigator.doNotTrack === '1';
  const target = document.querySelector('[data-visitor-counter]');
  const previewReadOnly = ['localhost', '127.0.0.1', '[::1]'].includes(location.hostname) && script.dataset.counterPreviewReadonly !== 'false';
  const key = 'iota-visit-session-v1';
  const idle = 30 * 60 * 1000;
  let busy = false;
  let reading = false;
  let rolloverTimer;
  const hide = () => { if (target) target.hidden = true; };
  function display(data) {
    if (!target) return;
    if (!Number.isFinite(data.startedAt) || !Number.isInteger(data.currentYear) ||
        data.previousYear !== data.currentYear - 1 ||
        ![data.previousCount, data.currentCount].every(n => Number.isSafeInteger(n) && n >= 0)) { hide(); return; }
    const yy = n => String(n).slice(-2);
    const count = n => String(n).padStart(4, '0');
    target.querySelector('[data-counter-code]').textContent = `A${yy(data.previousYear)}${count(data.previousCount)}C${yy(data.currentYear)}${count(data.currentCount)}G`;
    const copyright = document.querySelector('[data-copyright-year]');
    if (copyright) { copyright.dataset.counterYear = data.currentYear; copyright.textContent = data.currentYear; }
    target.hidden = false;
    clearTimeout(rolloverTimer);
    const remaining = data.nextYearAt - data.serverTime;
    if (Number.isFinite(remaining) && remaining > 0 && remaining < 2147483647) {
      rolloverTimer = setTimeout(readTotals, remaining + 50);
    }
  }
  async function request(path, options = {}) {
    const response = await fetch(new URL(path, base), {
      ...options, credentials: 'omit', cache: 'no-store', referrerPolicy: 'no-referrer',
      signal: AbortSignal.timeout(8000)
    });
    if (!response.ok || response.status === 204) throw new Error('Unavailable');
    display(await response.json());
  }
  async function session() {
    const now = Date.now();
    let saved;
    try { saved = JSON.parse(localStorage.getItem(key)); } catch { /* invalid/missing session */ }
    if (!saved || !/^[a-f0-9]{64}$/.test(saved.token) || !Number.isFinite(saved.last) || now - saved.last >= idle || saved.last > now) {
      saved = {token: Array.from(crypto.getRandomValues(new Uint8Array(32)), b => b.toString(16).padStart(2, '0')).join('')};
    }
    saved.last = now;
    // If storage is blocked, skip counting rather than count every refresh.
    localStorage.setItem(key, JSON.stringify(saved));
    return saved.token;
  }
  async function readTotals() {
    if (!target || document.hidden || reading) return;
    reading = true;
    try { await request('/counts'); } catch { hide(); } finally { reading = false; }
  }
  async function visit() {
    // Privacy preferences prohibit session storage and recording, not public totals.
    if (previewReadOnly || optedOut()) return;
    if (busy || document.hidden) return;
    busy = true;
    try {
      // Shared lock prevents simultaneous tabs creating two initial tokens.
      const token = navigator.locks ? await navigator.locks.request(key, session) : await session();
      await request('/visit', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({token})});
    } catch { /* Recording failures do not suppress independent aggregate reads. */ } finally { busy = false; }
  }
  function refresh() { readTotals(); visit(); }
  refresh();
  window.addEventListener('pageshow', refresh);
  window.addEventListener('online', refresh);
  document.addEventListener('visibilitychange', () => { if (!document.hidden) refresh(); });
  // Human interaction extends a session; an idle open page does not create visits.
  let lastActivity = Date.now();
  for (const event of ['pointerdown', 'keydown', 'scroll']) {
    window.addEventListener(event, () => {
      if (Date.now() - lastActivity >= 60000) { lastActivity = Date.now(); visit(); }
    }, {passive: true});
  }
  // About-only read polling updates counts and the year boundary without recording visits.
  if (target) setInterval(readTotals, 30000);
})();
