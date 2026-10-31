'use strict';
function escapeHtml(str) {
  if (str === null || str === undefined) return '';
  return String(str).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&#039;');
}

const SQLInjectionLab = {
  fictionalUsers: [
    { id:1, username:'alice_eth',  email:'alice@fictional.lab',  role:'student' },
    { id:2, username:'bob_sec',    email:'bob@fictional.lab',    role:'student' },
    { id:3, username:'admin_lab',  email:'admin@fictional.lab',  role:'admin'   },
  ],
  injectionPatterns: [/'\s*or\s*'1'\s*=\s*'1/i, /'\s*or\s*1\s*=\s*1/i, /'\s*--/i, /'\s*#/i, /union\s+select/i, /'\s*or\s*'/i],
  simulateUnsafe(input) {
    const fakeSQL = `SELECT * FROM users WHERE username = '${input}'`;
    const isInjection = this.injectionPatterns.some(p => p.test(input));
    if (isInjection) return { vulnerable:true, query:fakeSQL, message:'⚠️ INJECTION DETECTED! In a vulnerable app, this would expose all records.', leaked:this.fictionalUsers };
    const found = this.fictionalUsers.find(u => u.username === input);
    return { vulnerable:false, query:fakeSQL, message:found ? `User found: ${found.username}` : 'No user found.', result:found||null };
  },
  simulateSafe(input) {
    const fakeSQL = `SELECT * FROM users WHERE username = ?  -- [param: safely bound]`;
    const found = this.fictionalUsers.find(u => u.username === input);
    return { vulnerable:false, query:fakeSQL, message:found ? `User found: ${found.username} (safe query)` : `No match for "${escapeHtml(input)}" — injection attempts ignored.`, result:found||null };
  },
  renderResult(id, result) {
    const el = document.getElementById(id); if (!el) return;
    let html = `<div class="terminal mt-3"><div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span><span class="ms-2 small">Query Output</span></div><div class="terminal-body">`;
    html += `<div class="mb-2 small text-muted">Query: <code class="text-warning">${escapeHtml(result.query)}</code></div>`;
    if (result.vulnerable) {
      html += `<div class="lab-error p-2 rounded mb-2">${escapeHtml(result.message)}</div>`;
      if (result.leaked) { html += `<div class="text-danger small mb-1">All ${result.leaked.length} fictional records exposed:</div>`; result.leaked.forEach(u => { html += `<div class="text-warning font-mono small">id=${u.id} | ${u.username} | ${u.email} | ${u.role}</div>`; }); }
    } else { html += `<div class="lab-success p-2 rounded">${escapeHtml(result.message)}</div>`; if (result.result) html += `<div class="text-success font-mono small mt-1">${escapeHtml(JSON.stringify(result.result))}</div>`; }
    html += '</div></div>'; el.innerHTML = html;
  },
  init() {
    const ub = document.getElementById('sql-unsafe-submit'); const sb = document.getElementById('sql-safe-submit');
    if (ub) ub.addEventListener('click', () => { const v = document.getElementById('sql-input')?.value||''; this.renderResult('sql-result', this.simulateUnsafe(v)); });
    if (sb) sb.addEventListener('click', () => { const v = document.getElementById('sql-input')?.value||''; this.renderResult('sql-result', this.simulateSafe(v)); });
  }
};

const XSSLab = {
  check(input) {
    const isXSS = [/<script/i, /javascript:/i, /on\w+\s*=/i, /<img[^>]+onerror/i].some(p => p.test(input));
    return { isXSS, safe: escapeHtml(input), message: isXSS ? '⚠️ XSS payload detected! Would execute in vulnerable app.' : 'No XSS pattern detected.' };
  },
  renderResult(id, input) {
    const el = document.getElementById(id); if (!el) return;
    const r = this.check(input);
    el.innerHTML = `<div class="row mt-3">
      <div class="col-md-6 mb-3"><div class="terminal"><div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span><span class="ms-2 small">❌ Unsafe (never do this)</span></div><div class="terminal-body"><code class="text-danger">${escapeHtml(input)}</code>${r.isXSS ? '<div class="lab-error mt-2 p-2 rounded small">Script would execute!</div>' : '<div class="text-muted mt-2 small">Rendered as-is</div>'}</div></div></div>
      <div class="col-md-6 mb-3"><div class="terminal"><div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span><span class="ms-2 small">✅ Safe (htmlspecialchars)</span></div><div class="terminal-body"><code class="text-success">${escapeHtml(r.safe)}</code><div class="lab-success mt-2 p-2 rounded small">No execution — safely encoded</div></div></div></div>
    </div><div class="p-3 rounded border-cyber mt-2 small">${escapeHtml(r.message)}</div>`;
  },
  init() { const b = document.getElementById('xss-submit'); if (b) b.addEventListener('click', () => { const v = document.getElementById('xss-input')?.value||''; this.renderResult('xss-result', v); }); }
};

const PasswordLab = {
  weak: ['password','123456','qwerty','letmein','admin','welcome','monkey','dragon','111111','abc123','password1'],
  check(pw) {
    let score = 0; const fb = [];
    if (pw.length >= 8) score++; else fb.push('Use at least 8 characters');
    if (pw.length >= 12) score++; else fb.push('12+ characters is much stronger');
    if (/[A-Z]/.test(pw)) score++; else fb.push('Add uppercase letters');
    if (/[a-z]/.test(pw)) score++; else fb.push('Add lowercase letters');
    if (/[0-9]/.test(pw)) score++; else fb.push('Add numbers');
    if (/[^A-Za-z0-9]/.test(pw)) score++; else fb.push('Add special characters (!@#$...)');
    if (this.weak.includes(pw.toLowerCase())) { score = 0; fb.unshift('This is a commonly known weak password!'); }
    const levels = ['Very Weak','Weak','Fair','Good','Strong','Very Strong','Excellent'];
    const colors = ['#ff4757','#ff4757','#ff6b35','#f7b731','#00ff88','#00d4ff','#1a6ef7'];
    return { score, level: levels[Math.min(score,6)], color: colors[Math.min(score,6)], pct: Math.round((score/6)*100), fb };
  },
  init() {
    const input = document.getElementById('password-check-input'); const result = document.getElementById('password-strength-result');
    if (input && result) input.addEventListener('input', () => {
      const s = this.check(input.value);
      result.innerHTML = `<div class="mb-2"><div class="d-flex justify-content-between mb-1"><span style="color:${s.color}">${escapeHtml(s.level)}</span><span class="text-muted">${s.pct}%</span></div><div class="progress" style="height:8px;background:#1e2d4a"><div class="progress-bar" style="width:${s.pct}%;background:${s.color};transition:width 0.3s ease"></div></div></div>${s.fb.length ? '<ul class="mb-0 small text-muted">' + s.fb.map(f=>`<li>${escapeHtml(f)}</li>`).join('') + '</ul>' : '<p class="text-success small mb-0">✓ Strong password!</p>'}`;
    });
  }
};

const IDORLab = {
  profiles: { 1001:{name:'Alice Tesfaye',email:'alice@fictional.lab',grade:'A'}, 1002:{name:'Bob Girma',email:'bob@fictional.lab',grade:'B'}, 1003:{name:'Carol Kebede',email:'carol@fictional.lab',grade:'A+'} },
  currentUser: 1001,
  unsafeAccess(id) { const p = this.profiles[id]; return p ? {ok:true,p,msg:'⚠️ Profile returned — no authorization check!'} : {ok:false,msg:'Profile not found.'}; },
  safeAccess(id) { if (parseInt(id) !== this.currentUser) return {ok:false,blocked:true,msg:'403 Forbidden: Server-side authorization check blocked this request.'}; const p = this.profiles[id]; return p ? {ok:true,p,msg:'Authorized — your own profile.'} : {ok:false,msg:'Not found.'}; },
  render(id, r, mode) {
    const el = document.getElementById(id); if (!el) return;
    let html = `<div class="terminal mt-3"><div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span><span class="ms-2 small">Server Response (${escapeHtml(mode)})</span></div><div class="terminal-body">`;
    if (r.blocked) html += `<div class="lab-success p-2 rounded">${escapeHtml(r.msg)}</div>`;
    else if (r.ok) { html += `<div class="${mode==='unsafe'?'lab-error':'lab-success'} p-2 rounded mb-2">${escapeHtml(r.msg)}</div>`; if(r.p) html += `<div class="font-mono small">Name: ${escapeHtml(r.p.name)}<br>Email: ${escapeHtml(r.p.email)}<br>Grade: ${escapeHtml(r.p.grade)}</div>`; }
    else html += `<div class="lab-error p-2 rounded">${escapeHtml(r.msg)}</div>`;
    html += '</div></div>'; el.innerHTML = html;
  },
  init() {
    const ub = document.getElementById('idor-unsafe-submit'); const sb = document.getElementById('idor-safe-submit');
    if (ub) ub.addEventListener('click', () => { const v = document.getElementById('idor-user-id')?.value; this.render('idor-result', this.unsafeAccess(v), 'unsafe'); });
    if (sb) sb.addEventListener('click', () => { const v = document.getElementById('idor-user-id')?.value; this.render('idor-result', this.safeAccess(v), 'safe'); });
  }
};

const HeadersLab = {
  headers: {
    'Content-Security-Policy': { value:"default-src 'self'; script-src 'self'", desc:'Prevents XSS by controlling which resources load' },
    'X-Content-Type-Options':  { value:'nosniff', desc:'Prevents MIME type sniffing attacks' },
    'X-Frame-Options':         { value:'DENY', desc:'Prevents clickjacking attacks via iframes' },
    'Strict-Transport-Security':{ value:'max-age=31536000; includeSubDomains', desc:'Forces HTTPS connections' },
    'Referrer-Policy':         { value:'no-referrer-when-downgrade', desc:'Controls referrer info sent with requests' },
    'Permissions-Policy':      { value:'geolocation=(), microphone=()', desc:'Controls browser feature access' },
  },
  init() {
    const el = document.getElementById('headers-display'); if (!el) return;
    let html = '<div class="terminal"><div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span><span class="ms-2 small">Recommended Security Headers</span></div><div class="terminal-body">';
    Object.entries(this.headers).forEach(([h,{value,desc}]) => { html += `<div class="mb-3"><div class="font-mono"><span class="text-cyan">${escapeHtml(h)}</span>: <span class="text-warning">${escapeHtml(value)}</span></div><div class="text-muted small ms-3">→ ${escapeHtml(desc)}</div></div>`; });
    html += '</div></div>'; el.innerHTML = html;
  }
};

const AuthLab = {
  weakPasswords: ['password','123456','qwerty','letmein','admin','password123','iloveyou','monkey','dragon'],
  bruteAttempts: 0,
  bruteTimer: null,

  analyseStorage() {
    const pw = document.getElementById('auth-pw-input')?.value || '';
    const el = document.getElementById('auth-storage-result'); if (!el) return;
    if (!pw) { el.innerHTML = '<div class="lab-error p-2 rounded small">Please enter a password.</div>'; return; }

    const isWeak = this.weakPasswords.includes(pw.toLowerCase());
    const fakeMd5 = this._fakeMd5(pw);
    const fakeSha1 = this._fakeSha1(pw);
    const bcryptPreview = '$2y$12$' + Array.from({length:53}, () => 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789./'.charAt(Math.floor(Math.random()*64))).join('');

    el.innerHTML = `<div class="row g-3 mt-1">
      <div class="col-md-4">
        <div class="terminal">
          <div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span><span class="ms-2 small">❌ Plaintext</span></div>
          <div class="terminal-body">
            <code class="text-danger">${escapeHtml(pw)}</code>
            <div class="lab-error mt-2 p-2 rounded small">One breach = every account exposed</div>
          </div>
        </div>
      </div>
      <div class="col-md-4">
        <div class="terminal">
          <div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span><span class="ms-2 small">⚠️ MD5 (broken)</span></div>
          <div class="terminal-body">
            <code class="text-warning" style="font-size:0.72rem;word-break:break-all">${escapeHtml(fakeMd5)}</code>
            <div class="lab-error mt-2 p-2 rounded small">${isWeak ? 'In real rainbow tables — cracked instantly!' : 'Reversible via GPU cracking in seconds/minutes'}</div>
          </div>
        </div>
      </div>
      <div class="col-md-4">
        <div class="terminal">
          <div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span><span class="ms-2 small">✅ bcrypt (safe)</span></div>
          <div class="terminal-body">
            <code class="text-success" style="font-size:0.65rem;word-break:break-all">${escapeHtml(bcryptPreview)}</code>
            <div class="lab-success mt-2 p-2 rounded small">Salted + slow hash. Unique per-user even for same password.</div>
          </div>
        </div>
      </div>
    </div>`;
  },

  simulateSessionFixation() {
    const el = document.getElementById('auth-session-result'); if (!el) return;
    el.innerHTML = `<div class="terminal mt-2"><div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span><span class="ms-2 small">Session Fixation Attack (Fictional)</span></div><div class="terminal-body">
      <div class="text-danger mb-2 small">1. Attacker crafts link: https://site.example/?PHPSESSID=ATTACKER_FIXED_ID</div>
      <div class="text-warning mb-2 small">2. Victim clicks link → server reuses the attacker-supplied session ID</div>
      <div class="text-danger mb-2 small">3. Victim logs in → their authenticated session now has ATTACKER_FIXED_ID</div>
      <div class="text-warning mb-2 small">4. Attacker uses same session ID → FULL account access without credentials</div>
      <div class="lab-error p-2 rounded mt-2">Root cause: Server did not regenerate the session ID on login.</div>
      <div class="lab-success p-2 rounded mt-2">Fix: Call <code>session_regenerate_id(true)</code> immediately after successful login.</div>
    </div></div>`;
  },

  simulateSecureSession() {
    const el = document.getElementById('auth-session-result'); if (!el) return;
    el.innerHTML = `<div class="terminal mt-2"><div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span><span class="ms-2 small">✅ Secure Session Configuration</span></div><div class="terminal-body">
      <code class="text-success">// php.ini or runtime settings
session.cookie_httponly = 1     // JS cannot read the cookie
session.cookie_secure   = 1     // HTTPS only
session.cookie_samesite = Strict // Blocks cross-site requests
session.use_strict_mode = 1     // Rejects externally set session IDs
session.gc_maxlifetime  = 1800  // 30-minute idle timeout

// After login:
session_regenerate_id(true);    // New ID, destroys old one</code>
      <div class="lab-success p-2 rounded mt-3">All controls applied — session fixation and hijacking are prevented.</div>
    </div></div>`;
  },

  resetBruteForce() {
    this.bruteAttempts = 0;
    if (this.bruteTimer) { clearInterval(this.bruteTimer); this.bruteTimer = null; }
    const el = document.getElementById('auth-brute-result'); if (el) el.innerHTML = '';
  },

  startBruteForce(rateLimit) {
    this.resetBruteForce();
    const el = document.getElementById('auth-brute-result'); if (!el) return;
    const wordlist = ['password','123456','qwerty','letmein','admin','monkey','dragon',
                      'iloveyou','welcome','sunshine','abc123','trustno1','letmein1','s3cr3t'];
    const secret = 'sunshine'; // fictional target password
    let idx = 0; let blocked = false;
    el.innerHTML = `<div class="terminal mt-2"><div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span>
      <span class="ms-2 small">${rateLimit ? '✅ Rate-Limited Login Endpoint' : '❌ Unprotected Login Endpoint'}</span></div>
      <div class="terminal-body" id="brute-output"></div></div>`;

    const out = document.getElementById('brute-output');
    this.bruteTimer = setInterval(() => {
      if (idx >= wordlist.length || blocked) { clearInterval(this.bruteTimer); return; }
      this.bruteAttempts++;
      const pw = wordlist[idx++];
      const hit = pw === secret;
      const line = document.createElement('div');
      line.className = 'font-mono small mb-1';

      if (rateLimit && this.bruteAttempts > 5) {
        line.innerHTML = `<span class="text-success">🛡️ Attempt #${this.bruteAttempts}: 429 Too Many Requests — account locked for 15 min.</span>`;
        out.appendChild(line); clearInterval(this.bruteTimer); blocked = true; return;
      }

      line.innerHTML = hit
        ? `<span class="text-danger">💥 Attempt #${this.bruteAttempts}: "${escapeHtml(pw)}" → LOGIN SUCCESS (fictional account cracked!)</span>`
        : `<span class="text-muted">Attempt #${this.bruteAttempts}: "${escapeHtml(pw)}" → Invalid credentials</span>`;
      out.appendChild(line);
      out.scrollTop = out.scrollHeight;
      if (hit) clearInterval(this.bruteTimer);
    }, rateLimit ? 400 : 150);
  },

  _fakeMd5(s) {
    // Deterministic fake hex string based on input (NOT a real hash — educational display only)
    let h = 0x811c9dc5;
    for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = (h * 0x01000193) >>> 0; }
    return (h.toString(16).padStart(8,'0') + ((h*7)>>>0).toString(16).padStart(8,'0') +
            ((h*13)>>>0).toString(16).padStart(8,'0') + ((h*31)>>>0).toString(16).padStart(8,'0'));
  },
  _fakeSha1(s) {
    let h = 0xdeadbeef;
    for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = (h * 0x10375) >>> 0; }
    return (h.toString(16).padStart(8,'0')).repeat(5).substring(0, 40);
  }
};

document.addEventListener('DOMContentLoaded', () => {
  if (document.getElementById('sql-unsafe-submit')) SQLInjectionLab.init();
  if (document.getElementById('xss-submit'))         XSSLab.init();
  if (document.getElementById('password-check-input')) PasswordLab.init();
  if (document.getElementById('idor-unsafe-submit')) IDORLab.init();
  if (document.getElementById('headers-display'))    HeadersLab.init();
  // AuthLab is triggered by inline onclick handlers in auth-security-lab.php
  // It attaches no auto-init event listeners, so no explicit init() call needed.
});
