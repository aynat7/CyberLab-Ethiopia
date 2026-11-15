NEW_JS_BLOCK = """// 2. XSS Simulation
function autoFillAndRunXSS(payload) {
  const inp = document.getElementById('xss-input');
  if (inp) {
    inp.value = payload;
    inp.focus();
  }
  runXSSSimulation();
}

function runXSSSimulation() {
  const input = document.getElementById('xss-input')?.value || '';
  const area = document.getElementById('xss-result-area');
  if (!area) return;

  let html = `<div class="terminal" style="min-height:220px; max-height:380px;"><div class="terminal-header"><span class="terminal-dot red"></span><span class="terminal-dot green"></span><span class="terminal-title">XSS Reflection Analysis Output</span></div><div class="terminal-body font-mono" style="min-height:160px; max-height:320px; overflow-y:auto;">`;

  if (/<script/i.test(input)) {
    html += `<div class="p-2 rounded bg-danger bg-opacity-25 border border-danger text-danger mb-2">
      <i class="bi bi-exclamation-triangle-fill me-1"></i> <strong>SCRIPT TAG REFLECTED:</strong> The payload executed arbitrary JavaScript inside the simulated browser session!
    </div>
    ${renderFlagBanner(1, 'Reflected Script Execution', 'FLAG{xss_reflected_script_alert}')}`;
  } else if (/<img[^>]+onerror/i.test(input) || /on\w+\s*=/i.test(input)) {
    html += `<div class="p-2 rounded bg-warning bg-opacity-25 border border-warning text-warning mb-2">
      <i class="bi bi-exclamation-triangle-fill me-1"></i> <strong>EVENT HANDLER BYPASS:</strong> Filter blocking &lt;script&gt; bypassed using inline HTML error handlers!
    </div>
    ${renderFlagBanner(2, 'Event Handler Filter Bypass', 'FLAG{xss_event_handler_bypass}')}`;
  } else {
    html += `<div class="text-secondary small mb-2">Input rendered safely. Try testing a <code>&lt;script&gt;</code> or <code>&lt;img onerror=...&gt;</code> payload.</div>`;
  }

  // Safe encoding comparison
  const safeEncoded = input.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  html += `<hr class="border-secondary my-2">
  <div class="text-success small fw-bold mb-1"><i class="bi bi-shield-check me-1"></i> Safe Encoded Entity Output (htmlspecialchars):</div>
  <code class="text-success">${safeEncoded}</code>
  ${renderFlagBanner(3, 'Defensive Output Encoding', 'FLAG{xss_mitigated_safe_encoding}')}
  </div></div>`;

  area.innerHTML = html;
  setTimeout(() => { area.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); }, 40);
}

// 3. Authentication Security Simulation
function probeSpecificUser(username) {
  const inp = document.getElementById('auth-user-input');
  if (inp) {
    inp.value = username;
    inp.focus();
  }
  probeAuthUser();
}

function probeAuthUser() {
  const user = document.getElementById('auth-user-input')?.value.trim() || '';
  const area = document.getElementById('auth-enum-result');
  if (!area) return;

  if (user === 'dawit_eth') {
    area.innerHTML = `<div class="p-2 rounded bg-warning bg-opacity-25 border border-warning text-warning small font-mono">
      HTTP 401 Unauthorized: "Incorrect password for user dawit_eth."<br>
      <i class="bi bi-info-circle-fill me-1"></i> <strong>Information Disclosure:</strong> Account exists on server!
    </div>
    ${renderFlagBanner(1, 'Username Enumeration Discovered', 'FLAG{auth_user_enum_discovered}')}`;
  } else {
    area.innerHTML = `<div class="p-2 rounded bg-dark border-cyber text-secondary small font-mono">
      HTTP 404 Not Found: "User '${user}' does not exist."
    </div>`;
  }
}

function runDictionaryAttack() {
  const area = document.getElementById('auth-crack-result');
  if (!area) return;
  area.innerHTML = `<div class="terminal font-mono mt-2" style="min-height:200px;"><div class="terminal-body small">
    Testing dictionary passwords against account <strong class="text-cyan">dawit_eth</strong>...<br>
    <span class="text-muted">[FAIL] password</span><br>
    <span class="text-muted">[FAIL] 123456</span><br>
    <span class="text-muted">[FAIL] qwerty</span><br>
    <span class="text-success fw-bold">[SUCCESS] MATCH FOUND: 'cyberlab2024' (No rate limit enforced)</span>
    ${renderFlagBanner(2, 'Weak Password Brute-Force Cracked', 'FLAG{auth_brute_force_cracked}')}
  </div></div>`;
  setTimeout(() => { area.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); }, 40);
}

// 4. IDOR Simulation
function autoFillAndRunIDOR(idVal, mode) {
  const inp = document.getElementById('idor-user-id');
  if (inp) {
    inp.value = idVal;
  }
  runIDORSimulation(mode);
}

function runIDORSimulation(mode) {
  const idVal = document.getElementById('idor-user-id')?.value.trim() || '1001';
  const area = document.getElementById('idor-result-area');
  if (!area) return;

  const records = {
    '1001': { name: 'Alice Tesfaye', email: 'alice@fictional.lab', gpa: '3.92', grade: 'A', status: 'Active' },
    '1002': { name: 'Bob Girma', email: 'bob.girma@fictional.lab', gpa: '3.10', grade: 'B', status: 'Academic Warning' },
    '1003': { name: 'Carol Kebede', email: 'carol@fictional.lab', gpa: '4.00', grade: 'A+', status: 'Active' }
  };

  let html = `<div class="terminal mt-3" style="min-height:220px; max-height:380px;"><div class="terminal-header"><span class="terminal-dot red"></span><span class="terminal-title">API Response (${mode.toUpperCase()})</span></div><div class="terminal-body font-mono" style="min-height:160px; max-height:320px; overflow-y:auto;">`;

  if (mode === 'unsafe') {
    const rec = records[idVal];
    if (rec) {
      html += `<div class="text-muted small mb-1">Status: <span class="text-success">200 OK</span></div>`;
      html += `<div class="text-white small">Name: ${rec.name}<br>Email: ${rec.email}<br>Confidential GPA: ${rec.gpa}<br>Academic Status: ${rec.status}</div>`;

      if (idVal === '1001') {
        html += renderFlagBanner(1, 'Predictable Object ID Found', 'FLAG{idor_predictable_id_found}');
      } else if (idVal === '1002') {
        html += `<div class="p-2 rounded bg-danger bg-opacity-25 border border-danger text-danger mt-2 small">
          <i class="bi bi-exclamation-triangle-fill me-1"></i> <strong>IDOR EXPLOITED:</strong> Accessed Bob Girma's confidential record without authorization!
        </div>
        ${renderFlagBanner(2, 'Unauthorized Profile Accessed', 'FLAG{idor_unauthorized_profile_accessed}')}`;
      }
    } else {
      html += `<div class="text-danger small">404 Record Not Found for User ID ${idVal}</div>`;
    }
  } else {
    // Safe
    if (idVal === '1001') {
      html += `<div class="text-success small">200 OK: Authorized session owner verified (Alice Tesfaye).</div>`;
    } else {
      html += `<div class="p-2 rounded bg-success bg-opacity-10 border border-success text-success small">
        <i class="bi bi-shield-check me-1"></i> <strong>403 Forbidden:</strong> Server-side check confirmed requested student ID (${idVal}) does not match session owner (1001). Access denied.
      </div>`;
    }
  }
  html += `</div></div>`;
  area.innerHTML = html;
  setTimeout(() => { area.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); }, 40);
}

// 5. HTTP Headers Simulation
function auditHTTPHeaders() {
  const area = document.getElementById('headers-audit-area');
  if (!area) return;

  area.innerHTML = `<div class="terminal font-mono mt-3" style="min-height:240px;"><div class="terminal-body small">
    <div>HTTP/1.1 200 OK</div>
    <div class="text-muted">Server: Apache/2.4.58 (Unix)</div>
    <div class="text-muted">Content-Type: text/html; charset=UTF-8</div>
    <div class="text-danger">❌ MISSING: X-Frame-Options (Clickjacking vulnerability present)</div>
    <div class="text-danger">❌ MISSING: Content-Security-Policy (Unrestricted script execution)</div>
    <div class="text-danger">❌ MISSING: Strict-Transport-Security (HSTS not configured)</div>
    ${renderFlagBanner(1, 'Missing Anti-Clickjacking Header', 'FLAG{x_frame_options_missing}')}
  </div></div>`;
  setTimeout(() => { area.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); }, 40);
}

function testClickjackingFrame() {
  const area = document.getElementById('headers-audit-area');
  if (!area) return;

  area.innerHTML = `<div class="terminal font-mono mt-3" style="min-height:240px;"><div class="terminal-body small">
    <div class="text-warning mb-2">Simulating &lt;iframe src="http://target.local"&gt; embedding attack...</div>
    <div class="p-2 rounded bg-warning bg-opacity-25 border border-warning text-warning mb-2">
      ⚠️ Target website successfully rendered inside third-party frame! Vulnerable to Clickjacking UI Redress.
    </div>
    <div class="text-white small mb-2">Recommended CSP: <code class="text-cyan">Content-Security-Policy: default-src 'self'</code></div>
    ${renderFlagBanner(2, 'Restrictive CSP Configured', 'FLAG{csp_default_src_self}')}
  </div></div>`;
  setTimeout(() => { area.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); }, 40);
}

// 6. Password Entropy Evaluator
function testCandidatePassword(pwd) {
  const inp = document.getElementById('password-check-input');
  if (inp) {
    inp.value = pwd;
    inp.dispatchEvent(new Event('input'));
  }
}

const pwInput = document.getElementById('password-check-input');
if (pwInput) {
  pwInput.addEventListener('input', function() {
    const val = this.value;
    const res = document.getElementById('password-strength-result');
    if (!res) return;

    if (!val) { res.innerHTML = ''; return; }

    const isCommon = ['password', '123456', 'password123', 'letmein', 'qwerty', 'admin2024'].includes(val.toLowerCase());
    let score = 0;
    if (val.length >= 8) score++;
    if (val.length >= 14) score += 2;
    if (/[A-Z]/.test(val)) score++;
    if (/[0-9]/.test(val)) score++;
    if (/[^A-Za-z0-9]/.test(val)) score++;

    let html = `<div class="mt-2 font-mono small">`;
    if (isCommon) {
      html += `<div class="p-2 rounded bg-danger bg-opacity-25 border border-danger text-danger mb-2">
        <i class="bi bi-x-octagon me-1"></i> <strong>KNOWN DICTIONARY PASSWORD:</strong> Easily cracked in under 0.001 seconds via rainbow table!
      </div>
      ${renderFlagBanner(1, 'Dictionary Password Failure', 'FLAG{pwd_dictionary_fail}')}`;
    }

    if (val.length >= 14 && score >= 5 && !isCommon) {
      html += `<div class="p-2 rounded bg-success bg-opacity-25 border border-success text-success mb-2">
        <i class="bi bi-shield-check me-1"></i> <strong>EXCELLENT PASSPHRASE ENTROPY:</strong> Crack time estimated at &gt; 10,000 years!
      </div>
      ${renderFlagBanner(2, 'High Entropy Passphrase Built', 'FLAG{pwd_high_entropy_passphrase}')}`;
    }

    html += `</div>`;
    res.innerHTML = html;
  });
}

// 7. Network Terminal Simulation
function runNetworkCmd(cmd) {
  const inp = document.getElementById('networkTerminalInput');
  if (inp) {
    inp.value = cmd;
    handleNetworkTerminal({ key: 'Enter' });
  }
}

function handleNetworkTerminal(e) {
  if (e.key !== 'Enter') return;
  const input = document.getElementById('networkTerminalInput');
  const history = document.getElementById('networkTerminalHistory');
  const screen = document.getElementById('networkTerminalScreen');
  const cmd = input.value.trim();
  input.value = '';

  let out = `<div class="font-mono small mt-2"><span class="sim-terminal-prompt fw-bold">student@cyberlab:~$</span> ${cmd}</div>`;

  if (cmd === 'clear') {
    history.innerHTML = '';
    return;
  } else if (cmd === 'help') {
    out += `<div class="text-secondary small font-mono">Available: nmap 192.168.10.50, cat packet_capture.txt, clear, help</div>`;
  } else if (cmd.includes('nmap')) {
    out += `<div class="text-white small font-mono">
      Starting Nmap 7.94 ( https://nmap.org ) at 2026-11-10 19:30<br>
      Nmap scan report for 192.168.10.50<br>
      Host is up (0.0012s latency).<br>
      PORT   STATE SERVICE VERSION<br>
      21/tcp open  ftp     vsftpd 3.0.3<br>
      <span class="text-warning">23/tcp open  telnet  Linux telnetd (UNENCRYPTED PLAINTEXT)</span><br>
      80/tcp open  http    nginx 1.18.0<br>
      ${renderFlagBanner(1, 'Unencrypted Telnet Port 23 Open', 'FLAG{net_telnet_port_23_open}')}
    </div>`;
  } else if (cmd.includes('packet_capture') || cmd.includes('cat')) {
    out += `<div class="text-white small font-mono">
      --- PACKET #14 Telnet Stream Capture ---<br>
      [192.168.10.10:48291 -> 192.168.10.50:23]<br>
      TELNET LOGIN: <span class="text-info">router_admin</span><br>
      TELNET PASS:  <span class="text-danger">AddisSecPass2024!</span><br>
      AUTHENTICATION GRANTED: Entering Privileged Exec Mode.<br>
      ${renderFlagBanner(2, 'Plaintext Credentials Captured', 'FLAG{net_plaintext_creds_captured}')}
    </div>`;
  } else {
    out += `<div class="text-danger small font-mono">bash: ${cmd}: command not found. Type 'help' for command list.</div>`;
  }

  history.innerHTML += out;
  if (screen) screen.scrollTop = screen.scrollHeight;
}

// 8. Linux Terminal Simulation
function runLinuxCmd(cmd) {
  const inp = document.getElementById('linuxTerminalInput');
  if (inp) {
    inp.value = cmd;
    handleLinuxTerminal({ key: 'Enter' });
  }
}

function handleLinuxTerminal(e) {
  if (e.key !== 'Enter') return;
  const input = document.getElementById('linuxTerminalInput');
  const history = document.getElementById('linuxTerminalHistory');
  const screen = document.getElementById('linuxTerminalScreen');
  const cmd = input.value.trim();
  input.value = '';

  let out = `<div class="font-mono small mt-2"><span class="sim-terminal-prompt fw-bold">auditor@sec-node:~$</span> ${cmd}</div>`;

  if (cmd === 'clear') {
    history.innerHTML = '';
    return;
  } else if (cmd === 'help') {
    out += `<div class="text-secondary small font-mono">Available: ls -la /var/www/html, find / -perm -4000, cat /var/www/html/config.php, whoami, clear, help</div>`;
  } else if (cmd.includes('ls')) {
    out += `<div class="text-white small font-mono">
      drwxr-xr-x 2 root     root     4096 Nov 10 18:20 .<br>
      drwxr-xr-x 3 root     root     4096 Nov 10 18:15 ..<br>
      -rw-r--r-- 1 www-data www-data  842 Nov 10 18:18 index.php<br>
      <span class="text-danger">-rwxrwxrwx 1 www-data www-data 1204 Nov 10 18:22 config.php (WORLD-WRITABLE 777)</span><br>
      ${renderFlagBanner(1, 'World-Writable Config Located', 'FLAG{linux_world_writable_found}')}
    </div>`;
  } else if (cmd.includes('-4000') || cmd.includes('find')) {
    out += `<div class="text-white small font-mono">
      /usr/bin/passwd<br>
      /usr/bin/sudo<br>
      /usr/bin/chsh<br>
      <span class="text-warning">/usr/local/bin/backup_util (SUID bit set, executes as root without path sanitize)</span><br>
      ${renderFlagBanner(2, 'SUID Binary Privilege Escalation', 'FLAG{linux_suid_privesc_audited}')}
    </div>`;
  } else if (cmd.includes('cat') && cmd.includes('config.php')) {
    out += `<div class="text-white small font-mono">
      &lt;?php<br>
      $db_host = 'localhost';<br>
      $db_user = 'webapp_user';<br>
      $db_pass = 'SecretPass_Eth2026!';<br>
      ?&gt;
    </div>`;
  } else if (cmd === 'whoami') {
    out += `<div class="text-white small font-mono">auditor (uid=1001, gid=1001)</div>`;
  } else {
    out += `<div class="text-danger small font-mono">bash: ${cmd}: command not found. Type 'help' for command list.</div>`;
  }

  history.innerHTML += out;
  if (screen) screen.scrollTop = screen.scrollHeight;
}
"""

with open('frontend/templates/labs/lab_workspace.html', 'r', encoding='utf-8') as f:
    text = f.read()

start_marker = '// 2. XSS Simulation\nfunction runXSSSimulation()'
end_marker = '</script>\n{% endblock %}'

start_idx = text.find(start_marker)
end_idx = text.rfind(end_marker)

assert start_idx != -1, "start_marker not found"
assert end_idx != -1, "end_marker not found"

updated = text[:start_idx] + NEW_JS_BLOCK + "\n" + text[end_idx:]

with open('frontend/templates/labs/lab_workspace.html', 'w', encoding='utf-8') as f:
    f.write(updated)

print("SUCCESS: lab_workspace.html JavaScript engines updated cleanly!")

