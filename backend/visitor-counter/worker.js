// No IP addresses, paths, referrers, user agents or raw session tokens are stored in D1.
export const SESSION_MS = 30 * 60 * 1000;
export const SQL = {
  metadata: 'INSERT OR IGNORE INTO counter_metadata(id, started_at) VALUES(1, ?)',
  expire: 'DELETE FROM sessions WHERE token_hash = ? AND expires_at <= ?',
  visit: `INSERT INTO sessions(token_hash, year, expires_at) VALUES(?, ?, ?)
    ON CONFLICT(token_hash) DO UPDATE SET expires_at = MAX(sessions.expires_at, excluded.expires_at)`,
  counts: 'SELECT year, visits FROM annual_counts WHERE year IN (?, ?)',
  started: 'SELECT started_at FROM counter_metadata WHERE id = 1',
  cleanup: 'DELETE FROM sessions WHERE expires_at <= ?'
};
export function calendarYear(time, zone) {
  return Number(new Intl.DateTimeFormat('en-US', {timeZone: zone, year: 'numeric'}).format(new Date(time)));
}
export function nextYearBoundary(year, zone) {
  let low = Date.UTC(year + 1, 0, 1) - 86400000;
  let high = low + 172800000;
  while (high - low > 1) {
    const middle = Math.floor((low + high) / 2);
    if (calendarYear(middle, zone) > year) high = middle;
    else low = middle;
  }
  return high;
}
export function knownBot(request) {
  return /bot|crawler|spider|slurp|headless|lighthouse|pagespeed|preview|facebookexternalhit|curl|wget/i.test(request.headers.get('User-Agent') || '') ||
    request.cf?.botManagement?.verifiedBot === true ||
    (typeof request.cf?.botManagement?.score === 'number' && request.cf.botManagement.score > 0 && request.cf.botManagement.score < 10);
}
async function digest(token) {
  const bytes = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(token));
  return Array.from(new Uint8Array(bytes), x => x.toString(16).padStart(2, '0')).join('');
}
export async function handle(request, env, now = Date.now()) {
  const origin = request.headers.get('Origin');
  const allowed = (env.ALLOWED_ORIGINS || '').split(',').map(x => x.trim()).filter(Boolean);
  const preview = (env.PREVIEW_ORIGINS || '').split(',').map(x => x.trim()).filter(Boolean);
  const readOnly = preview.includes(origin);
  const headers = {'Cache-Control': 'no-store', 'Content-Type': 'application/json', 'Vary': 'Origin', 'X-Content-Type-Options': 'nosniff'};
  const reply = (data, status = 200) => new Response(status === 204 ? null : JSON.stringify(data), {status, headers});
  if (!origin || (!allowed.includes(origin) && !readOnly)) return reply({error: 'Origin not allowed'}, 403);
  headers['Access-Control-Allow-Origin'] = origin;
  if (env.ENABLED !== 'true') return reply({error: 'Disabled'}, 503);
  const path = new URL(request.url).pathname;
  if (!['/visit', '/counts'].includes(path)) return reply({error: 'Not found'}, 404);
  if (request.method === 'OPTIONS') {
    headers['Access-Control-Allow-Methods'] = readOnly ? 'GET, OPTIONS' : 'GET, POST, OPTIONS';
    headers['Access-Control-Allow-Headers'] = 'Content-Type';
    headers['Access-Control-Max-Age'] = '600';
    return reply(null, 204);
  }
  if ((path === '/visit' && request.method !== 'POST') || (path === '/counts' && request.method !== 'GET')) return reply({error: 'Method not allowed'}, 405);
  if (readOnly && path !== '/counts') return reply({error: 'Preview is read-only'}, 403);
  if (path === '/visit' && knownBot(request)) return reply(null, 204);
  // Address is used transiently by the edge limiter, never written to application records.
  if (!env.RATE_LIMITER || !(await env.RATE_LIMITER.limit({key: request.headers.get('CF-Connecting-IP') || 'unknown'})).success) return reply({error: 'Rate limited'}, 429);
  try {
    const year = calendarYear(now, env.COUNTER_TIMEZONE || 'America/Chicago');
    if (path === '/visit') {
      if (!(request.headers.get('Content-Type') || '').startsWith('application/json')) return reply({error: 'JSON required'}, 415);
      // Bound the body even when Content-Length is absent or dishonest.
      const reader = request.body?.getReader();
      if (!reader) return reply({error: 'Missing body'}, 400);
      let body = '', length = 0;
      const decoder = new TextDecoder();
      while (true) {
        const {done, value} = await reader.read();
        if (done) break;
        length += value.byteLength;
        if (length > 256) { await reader.cancel(); return reply({error: 'Body too large'}, 413); }
        body += decoder.decode(value, {stream: true});
      }
      let data;
      try { data = JSON.parse(body + decoder.decode()); } catch { return reply({error: 'Invalid JSON'}, 400); }
      if (!data || typeof data.token !== 'string' || !/^[a-f0-9]{64}$/.test(data.token)) return reply({error: 'Invalid session'}, 400);
      const token = await digest(data.token);
      // D1 batch is transactional; the insert trigger increments only a genuinely new session.
      await env.DB.batch([
        env.DB.prepare(SQL.metadata).bind(now),
        env.DB.prepare(SQL.expire).bind(token, now),
        env.DB.prepare(SQL.visit).bind(token, year, now + SESSION_MS)
      ]);
    }
    const results = await env.DB.batch([
      env.DB.prepare(SQL.counts).bind(year - 1, year), env.DB.prepare(SQL.started)
    ]);
    const totals = new Map(results[0].results.map(row => [row.year, row.visits]));
    return reply({previousYear: year - 1, currentYear: year,
      previousCount: totals.get(year - 1) || 0, currentCount: totals.get(year) || 0,
      startedAt: results[1].results[0]?.started_at ?? null, serverTime: now,
      nextYearAt: nextYearBoundary(year, env.COUNTER_TIMEZONE || 'America/Chicago')});
  } catch {
    return reply({error: 'Counter temporarily unavailable'}, 503);
  }
}
export default {
  fetch(request, env) { return handle(request, env); },
  async scheduled(event, env) {
    if (env.ENABLED === 'true') await env.DB.prepare(SQL.cleanup).bind(Date.now()).run();
  }
};
