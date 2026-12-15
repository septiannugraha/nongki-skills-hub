#!/usr/bin/env node
/**
 * Helper CDP untuk memanggil API SIMA-NG (/lak atau /por) lewat Edge debug port 9222.
 * Contoh:
 *   node sima_api.js status
 *   node sima_api.js get /por/api/laporan/<id>/resume
 *   node sima_api.js req POST /por/api/laporan/resume-kondisi payload.json
 */
const fs = require('fs');

const CDP_PORT = process.env.SIMA_CDP_PORT || '9222';

async function getSimaPage() {
  const targets = await fetch(`http://127.0.0.1:${CDP_PORT}/json`).then(r => r.json());
  const p = targets.find(x => x.type === 'page' && x.url.includes('sima-ng.bpkp.go.id'));
  if (!p) throw new Error(`Tab sima-ng.bpkp.go.id tidak ditemukan di port ${CDP_PORT}`);
  return p;
}

async function evalInPage(expr) {
  const page = await getSimaPage();
  const ws = new WebSocket(page.webSocketDebuggerUrl);
  let id = 0;
  const pending = new Map();
  const send = (method, params = {}) => new Promise((res, rej) => {
    const mid = ++id;
    pending.set(mid, { res, rej });
    ws.send(JSON.stringify({ id: mid, method, params }));
  });
  ws.addEventListener('message', ev => {
    const d = typeof ev.data === 'string' ? ev.data : Buffer.from(ev.data).toString();
    const m = JSON.parse(d);
    if (m.id && pending.has(m.id)) {
      pending.get(m.id).res(m);
      pending.delete(m.id);
    }
  });
  await new Promise(res => ws.addEventListener('open', res));
  await send('Runtime.enable');
  const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true });
  ws.close();
  if (r.result?.exceptionDetails) {
    throw new Error(JSON.stringify(r.result.exceptionDetails));
  }
  return r.result?.result?.value;
}

(async () => {
  const cmd = process.argv[2] || 'status';
  if (cmd === 'status') {
    const p = await getSimaPage();
    const auth = await evalInPage(`(async () => {
      const r = await fetch('/api/sso/me', { credentials: 'include' });
      return { url: location.href, title: document.title, ssoStatus: r.status };
    })()`);
    console.log(JSON.stringify({ ...auth, tabUrl: p.url }, null, 2));
    return;
  }

  if (cmd === 'get') {
    const apiPath = process.argv[3];
    if (!apiPath) throw new Error('Usage: sima_api.js get <path>');
    const res = await evalInPage(`(async () => {
      const r = await fetch(${JSON.stringify(apiPath)}, { credentials: 'include' });
      const text = await r.text();
      let json = null; try { json = JSON.parse(text); } catch {}
      return { status: r.status, ok: r.ok, data: json ?? text };
    })()`);
    console.log(JSON.stringify(res, null, 2));
    return;
  }

  if (cmd === 'req') {
    const method = (process.argv[3] || 'POST').toUpperCase();
    const apiPath = process.argv[4];
    const bodyArg = process.argv[5];
    if (!apiPath) throw new Error('Usage: sima_api.js req <METHOD> <path> [jsonFileOrLiteral]');
    let bodyObj = null;
    if (bodyArg) {
      const raw = fs.existsSync(bodyArg)
        ? fs.readFileSync(bodyArg, 'utf8').replace(/^\uFEFF/, '')
        : bodyArg;
      bodyObj = JSON.parse(raw);
    }
    const res = await evalInPage(`(async () => {
      const opts = {
        method: ${JSON.stringify(method)},
        credentials: 'include',
        headers: { 'Content-Type': 'application/json' }
      };
      if (${JSON.stringify(bodyObj !== null)}) {
        opts.body = JSON.stringify(${JSON.stringify(bodyObj)});
      }
      const r = await fetch(${JSON.stringify(apiPath)}, opts);
      const text = await r.text();
      let json = null; try { json = JSON.parse(text); } catch {}
      return { status: r.status, ok: r.ok, data: json ?? text };
    })()`);
    console.log(JSON.stringify(res, null, 2));
    if (!res.ok) process.exit(1);
    return;
  }

  throw new Error(`Unknown command: ${cmd}`);
})().catch(e => {
  console.error('ERROR:', e.message || e);
  process.exit(1);
});
