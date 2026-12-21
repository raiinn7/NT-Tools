// Passwortschutz für die Lehrerversion /lehrperson/ (Vercel Routing Middleware) – gleich wie bei den Lernspielen.
// Das Passwort steht NICHT im Code, sondern in der Vercel-Umgebungsvariable LEHRER_PASSWORD.
// Unter /lehrperson/ liegt eine Kopie der Startseite und der Lerntrainer, in der alle Stufen freigeschaltet sind.
import { next } from '@vercel/functions';

export const config = { matcher: ['/lehrperson', '/lehrperson/:path*'] };

const COOKIE = 'lehrer_auth';
const SALT = 'nt-tools-lehrperson-v1';

async function hash(text) {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('');
}
function getCookie(req, name) {
  const m = (req.headers.get('cookie') || '').match(new RegExp('(?:^|;\\s*)' + name + '=([^;]*)'));
  return m ? m[1] : '';
}
function page(msg) {
  const html = `<!doctype html><html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><title>NT-Tools – Lehrpersonen</title>
<style>
*{box-sizing:border-box}
body{margin:0;min-height:100vh;display:grid;place-items:center;padding:16px;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;background:#f1f6ea;color:#1d2b2a}
form{width:100%;max-width:360px;background:#fff;border:1px solid #d5dfdc;border-radius:14px;padding:26px;display:flex;flex-direction:column;gap:12px}
h1{margin:0;font-size:1.3rem}
p{margin:0;color:#5d6f6c;font-size:.95rem}
input{padding:11px 12px;border-radius:8px;border:2px solid #d5dfdc;font-size:1rem}
input:focus{outline:none;border-color:#3d7a22}
button{padding:11px;border:0;border-radius:8px;background:#3d7a22;color:#fff;font-weight:700;font-size:1rem;cursor:pointer}
.err{color:#c92a2a;font-size:.9rem}
a{color:#3d7a22;font-size:.9rem}
</style></head><body>
<form method="POST">
<h1>🔒 NT-Tools – Lehrpersonen</h1>
<p>Lehrerversion: alle Stufen der Lerntrainer sind freigeschaltet. Bitte Passwort eingeben.</p>
<input type="password" name="password" placeholder="Passwort" autocomplete="current-password" autofocus required>
${msg ? '<div class="err">' + msg + '</div>' : ''}
<button type="submit">Anmelden</button>
<a href="/">Zur Seite für SuS</a>
</form></body></html>`;
  return new Response(html, { status: 401, headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' } });
}
// Passwort aus der Umgebungsvariable; auch übliche Schreibvarianten werden akzeptiert (z. B. LEHRER_PASSWORT)
function getPw() {
  const names = ['LEHRER_PASSWORD', 'LEHRER_PASSWORT', 'LEHRERPASSWORD', 'LEHRERPASSWORT', 'LEHRER_PW'];
  for (const n of names) { const v = (process.env[n] || '').trim(); if (v) return v; }
  try { for (const [k, v] of Object.entries(process.env)) if (/^\s*lehrer_?passw(or[dt])?\s*$/i.test(k) && (v || '').trim()) return v.trim(); } catch (e) { }
  return '';
}
function pass(request) {
  const u = new URL(request.url);
  if (u.pathname === '/lehrperson') { u.pathname = '/lehrperson/'; return Response.redirect(u, 308); } // damit die Links in die Lehrerversion führen
  return next();
}

export default async function middleware(request) {
  const pw = getPw();
  if (!pw) return page('Passwortschutz nicht eingerichtet: Die Vercel-Umgebungsvariable LEHRER_PASSWORD fehlt in diesem Deployment. Seite bleibt gesperrt.');
  const token = await hash(pw + ':' + SALT);
  if (getCookie(request, COOKIE) === token) return pass(request);
  if (request.method === 'POST') {
    let given = '';
    try { given = String((await request.formData()).get('password') || ''); } catch (e) { }
    if (given && (await hash(given.trim() + ':' + SALT)) === token) {
      const u = new URL(request.url);
      return new Response(null, {
        status: 303,
        headers: {
          Location: (u.pathname === '/lehrperson' ? '/lehrperson/' : u.pathname) + u.search,
          'Set-Cookie': `${COOKIE}=${token}; Path=/; Max-Age=31536000; HttpOnly; Secure; SameSite=Lax`,
          'cache-control': 'no-store',
        },
      });
    }
    return page('Falsches Passwort.');
  }
  return page('');
}
