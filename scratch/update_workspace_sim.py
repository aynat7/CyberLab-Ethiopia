import os

NEW_BLOCK = """// ==========================================
// FLAG CAPTURE HELPERS & INTERACTIVE CONTROLS
// ==========================================

function copyFlagToClipboard(flag, btn) {
  navigator.clipboard.writeText(flag).then(() => {
    const originalText = btn.innerHTML;
    btn.innerHTML = '<i class="bi bi-check2"></i> Copied!';
    btn.classList.add('btn-success');
    btn.classList.remove('btn-cyber-outline');
    setTimeout(() => {
      btn.innerHTML = originalText;
      btn.classList.remove('btn-success');
      btn.classList.add('btn-cyber-outline');
    }, 2000);
    if (window.CyberLab && CyberLab.showToast) {
      CyberLab.showToast(`Flag copied: ${flag}`, 'success');
    }
  }).catch(() => {
    prompt('Copy flag code manually:', flag);
  });
}

function autoFillTaskFlag(taskNumber, flag, btn) {
  const input = document.querySelector(`input[data-task-number="${taskNumber}"]`);
  if (input) {
    input.value = flag;
    input.scrollIntoView({ behavior: 'smooth', block: 'center' });
    input.classList.add('border-success');
    const taskId = input.id.replace('flag-input-', '');
    const submitBtn = document.getElementById(`submit-btn-${taskId}`);
    if (submitBtn) {
      submitBtn.click();
    }
    const orig = btn.innerHTML;
    btn.innerHTML = '<i class="bi bi-check-all"></i> Submitted to Task ' + taskNumber + '!';
    btn.classList.add('btn-success');
    setTimeout(() => {
      btn.innerHTML = orig;
      btn.classList.remove('btn-success');
    }, 2500);
  } else {
    copyFlagToClipboard(flag, btn);
  }
}

function renderFlagBanner(taskNumber, taskTitle, flag) {
  return `
    <div class="flag-captured-banner mt-3 p-3 rounded" style="background: linear-gradient(135deg, rgba(6,182,212,0.14) 0%, rgba(34,197,94,0.12) 100%); border: 1px solid rgba(6,182,212,0.5); box-shadow: 0 0 25px rgba(6,182,212,0.12);">
      <div class="d-flex align-items-center justify-content-between flex-wrap gap-2 mb-2">
        <div class="d-flex align-items-center gap-2">
          <span class="badge bg-success bg-opacity-25 text-success border border-success fw-bold px-2 py-1">
            <i class="bi bi-flag-fill me-1"></i> FLAG CAPTURED
          </span>
          <span class="text-white fw-bold small">Task ${taskNumber}: ${taskTitle}</span>
        </div>
        <div class="d-flex gap-2">
          <button type="button" class="btn btn-sm btn-cyber-primary py-1 px-3 d-flex align-items-center gap-1" onclick="autoFillTaskFlag(${taskNumber}, '${flag}', this)">
            <i class="bi bi-arrow-left-circle-fill"></i> Fill Into Task ${taskNumber}
          </button>
          <button type="button" class="btn btn-sm btn-cyber-outline py-1 px-2 d-flex align-items-center gap-1" onclick="copyFlagToClipboard('${flag}', this)">
            <i class="bi bi-clipboard"></i> Copy Flag
          </button>
        </div>
      </div>
      <div class="d-flex align-items-center gap-2 mt-2">
        <span class="text-muted small">FLAG:</span>
        <code class="flag-code-large font-mono px-3 py-1 rounded" style="background: #050811; border: 1px solid #22C55E; color: #22C55E; font-size: 1rem; font-weight: 700; letter-spacing: 0.05em; user-select: all;">${flag}</code>
      </div>
    </div>
  `;
}

function autoFillAndRunSQL(payload, mode) {
  const inp = document.getElementById('sql-input');
  if (inp) {
    inp.value = payload;
    inp.focus();
  }
  runSQLSimulation(mode || 'unsafe');
}

// ==========================================
// LAB SIMULATION ENGINES (Purely Sandboxed Client-Side)
// ==========================================

// 1. SQL Injection Simulation
function runSQLSimulation(mode) {
  const inputEl = document.getElementById('sql-input');
  const input = inputEl ? inputEl.value : '';
  const area = document.getElementById('sql-result-area');
  if (!area) return;

  const fictionalUsers = [
    { id: 1, username: 'alice_eth', email: 'alice@fictional.lab', role: 'student', grade: 'A' },
    { id: 2, username: 'bob_sec', email: 'bob@fictional.lab', role: 'student', grade: 'B+' },
    { id: 3, username: 'admin_lab', email: 'admin@fictional.lab', role: 'security_admin', grade: 'N/A' },
  ];

  if (mode === 'unsafe') {
    const fakeSQL = `SELECT id, username, email, role FROM users WHERE username = '${input}'`;
    let html = `<div class="terminal mt-3" style="min-height:300px;"><div class="terminal-header"><span class="terminal-dot red"></span><span class="terminal-dot yellow"></span><span class="terminal-dot green"></span><span class="terminal-title">Query Execution Output &bull; Vulnerable Raw String Interpolation</span></div><div class="terminal-body font-mono">`;
    html += `<div class="mb-3 text-muted" style="border-bottom: 1px solid #1E293B; padding-bottom: 0.5rem;">Generated SQL: <span class="text-warning fw-bold">${fakeSQL}</span></div>`;

    const trimmed = input.trim();
    const hasQuote = trimmed.includes("'") || trimmed.includes('"');
    const isTautology = (/'\s*or\s*1\s*=\s*1/i.test(trimmed)) || (/'\s*or\s*'1'\s*=\s*'1/i.test(trimmed)) || (/'\s*or\s*true/i.test(trimmed)) || (/'\s*or\s*admin/i.test(trimmed)) || (trimmed.toLowerCase().includes('union') && trimmed.toLowerCase().includes('select'));

    if (trimmed === '') {
      html += `
        <div class="p-3 rounded mb-3" style="background: rgba(245, 158, 11, 0.08); border: 1px solid rgba(245, 158, 11, 0.3);">
          <div class="text-warning fw-bold small mb-1"><i class="bi bi-info-circle-fill me-1"></i> Empty Query Executed</div>
          <div class="text-secondary small mb-2">No username parameter was supplied. The query returned 0 rows. To provoke vulnerabilities and capture flags, click one of the automated payload triggers below:</div>
          <div class="d-flex gap-2 flex-wrap">
            <button type="button" class="btn btn-sm btn-cyber-outline" onclick="autoFillAndRunSQL('\'', 'unsafe')">
              <i class="bi bi-play me-1"></i> Trigger Task 1: Single Quote Anomaly (<code>'</code>)
            </button>
            <button type="button" class="btn btn-sm btn-cyber-danger" onclick="autoFillAndRunSQL('\' OR 1=1 --', 'unsafe')">
              <i class="bi bi-bug me-1"></i> Trigger Task 2 & 3: Auth Bypass & Union Leak (<code>' OR 1=1 --</code>)
            </button>
          </div>
        </div>
      `;
    } else if (isTautology) {
      html += `
        <div class="p-2 rounded bg-danger bg-opacity-25 border border-danger text-danger mb-2">
          <i class="bi bi-exclamation-diamond-fill me-1"></i> <strong>CRITICAL: BOOLEAN TAUTOLOGY TRIGGERED!</strong><br>
          <span class="small">The WHERE condition evaluated to <code>TRUE</code> for all rows in the users table, bypassing access controls.</span>
        </div>
        <div class="text-white small fw-bold mb-1">Exposed Database Records:</div>
        <div class="table-responsive mb-2">
          <table class="table table-sm table-dark table-bordered mb-0" style="font-size:0.75rem;">
            <thead><tr class="text-cyan"><th>id</th><th>username</th><th>email</th><th>role</th><th>grade</th></tr></thead>
            <tbody>
      `;
      fictionalUsers.forEach(u => {
        html += `<tr><td>${u.id}</td><td class="text-warning font-mono">${u.username}</td><td>${u.email}</td><td><span class="badge bg-secondary">${u.role}</span></td><td>${u.grade}</td></tr>`;
      });
      html += `
            </tbody>
          </table>
        </div>
        ${renderFlagBanner(2, 'Bypass Query Logic with Tautology', 'FLAG{sql_bypass_auth_success}')}
        ${renderFlagBanner(3, 'Extract Unauthorized Data', 'FLAG{sql_union_data_leak}')}
        ${renderFlagBanner(1, 'Provoke SQL Anomaly with Single Quote', 'FLAG{sql_quote_syntax_error}')}
      `;
    } else if (hasQuote) {
      html += `
        <div class="p-2 rounded bg-danger bg-opacity-25 border border-danger text-danger mb-2">
          <i class="bi bi-x-octagon-fill me-1"></i> <strong>ERROR 1064 (42000):</strong> You have an error in your SQL syntax near <code>''' at line 1</code>.
        </div>
        <div class="text-secondary small mb-2">
          The single quote successfully broke outside of the string literal boundary, exposing database syntax errors to the client!
        </div>
        ${renderFlagBanner(1, 'Provoke SQL Anomaly with Single Quote', 'FLAG{sql_quote_syntax_error}')}
        <div class="p-3 rounded mt-3" style="background: rgba(6,182,212,0.06); border: 1px dashed rgba(6,182,212,0.3);">
          <div class="text-cyan fw-bold small mb-1">Next Step for Task 2 & 3:</div>
          <div class="text-muted small mb-2">Now construct a boolean tautology to dump all records from the table:</div>
          <button type="button" class="btn btn-sm btn-cyber-danger" onclick="autoFillAndRunSQL('\' OR 1=1 --', 'unsafe')">
            <i class="bi bi-bug me-1"></i> Run Tautology Payload: <code>' OR 1=1 --</code>
          </button>
        </div>
      `;
    } else {
      const found = fictionalUsers.find(u => u.username.toLowerCase() === trimmed.toLowerCase());
      if (found) {
        html += `<div class="text-success small mb-2"><i class="bi bi-check-circle me-1"></i> Record found: <strong>${found.username}</strong> (${found.email}) [Role: ${found.role}]</div>`;
      } else {
        html += `<div class="text-secondary small mb-2">No records match "<code>${trimmed}</code>". CyberBank returned zero rows.</div>`;
      }
      html += `
        <div class="p-3 rounded mt-2" style="background: rgba(6,182,212,0.06); border: 1px dashed rgba(6,182,212,0.3);">
          <div class="text-cyan fw-bold small mb-1"><i class="bi bi-lightbulb me-1"></i> Exploit Instruction:</div>
          <p class="text-secondary small mb-2">Normal usernames execute cleanly without triggering vulnerabilities. Test an injection payload to reveal flags:</p>
          <div class="d-flex gap-2 flex-wrap">
            <button type="button" class="btn btn-sm btn-cyber-outline" onclick="autoFillAndRunSQL('\'', 'unsafe')">Test Quote Anomaly (Task 1 Flag)</button>
            <button type="button" class="btn btn-sm btn-cyber-danger" onclick="autoFillAndRunSQL('\' OR 1=1 --', 'unsafe')">Test Auth Bypass (Task 2 & 3 Flags)</button>
          </div>
        </div>
      `;
    }
    html += `</div></div>`;
    area.innerHTML = html;
  } else {
    // Safe Prepared Statement Execution
    const fakeSQL = `SELECT id, username, email, role FROM users WHERE username = ?  [bound parameter: "${input}"]`;
    let html = `<div class="terminal mt-3" style="min-height:300px;"><div class="terminal-header"><span class="terminal-dot green"></span><span class="terminal-title">Safe Prepared Statement Output</span></div><div class="terminal-body font-mono">`;
    html += `<div class="mb-2 text-muted">Parameterized Query: <span class="text-success">${fakeSQL}</span></div>`;
    html += `<div class="p-3 rounded bg-success bg-opacity-10 border border-success text-success small mb-3">
      <i class="bi bi-check-circle-fill me-1"></i> <strong>Defensive Parameterized Execution Succeeded.</strong><br>
      The input literal was strictly bound as string data. All single quotes and boolean clauses were neutralized by the ORM/prepared statement engine.
    </div>
    <div class="p-3 rounded" style="background: rgba(239, 68, 68, 0.08); border: 1px dashed rgba(239, 68, 68, 0.3);">
      <div class="text-danger fw-bold small mb-1"><i class="bi bi-exclamation-triangle me-1"></i> Looking for flags?</div>
      <div class="text-secondary small mb-2">Flags are captured by testing the vulnerable implementation. Click below to execute the unsafe query:</div>
      <button type="button" class="btn btn-sm btn-cyber-danger" onclick="runSQLSimulation('unsafe')">
        <i class="bi bi-lightning-charge me-1"></i> Execute in Vulnerable Mode
      </button>
    </div></div></div>`;
    area.innerHTML = html;
  }
}

// 2. XSS Simulation
function runXSSSimulation() {
  const input = document.getElementById('xss-input')?.value || '';
  const area = document.getElementById('xss-result-area');
  if (!area) return;

  let html = `<div class="terminal mt-3" style="min-height:280px;"><div class="terminal-header"><span class="terminal-dot red"></span><span class="terminal-dot green"></span><span class="terminal-title">XSS Reflection Analysis</span></div><div class="terminal-body font-mono">`;

  if (/<script/i.test(input)) {
    html += `<div class="p-2 rounded bg-danger bg-opacity-25 border border-danger text-danger mb-2">
      <i class="bi bi-exclamation-triangle-fill me-1"></i> SCRIPT TAG REFLECTED: The payload would execute arbitrary script inside the victim's browser session!
    </div>
    ${renderFlagBanner(1, 'Reflected Script Execution', 'FLAG{xss_reflected_script_alert}')}`;
  } else if (/<img[^>]+onerror/i.test(input) || /on\w+\s*=/i.test(input)) {
    html += `<div class="p-2 rounded bg-warning bg-opacity-25 border border-warning text-warning mb-2">
      <i class="bi bi-exclamation-triangle-fill me-1"></i> EVENT HANDLER BYPASS: Filter blocking &lt;script&gt; bypassed using inline HTML error handlers!
    </div>
    ${renderFlagBanner(2, 'Event Handler Bypass', 'FLAG{xss_event_handler_bypass}')}`;
  } else {
    html += `<div class="text-secondary small mb-2">Input rendered safely. Try testing a &lt;script&gt; or &lt;img onerror=...&gt; payload.</div>`;
  }

  // Safe encoding comparison
  const safeEncoded = input.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  html += `<hr class="border-secondary my-2">
  <div class="text-success small fw-bold mb-1"><i class="bi bi-shield-check me-1"></i> Safe Encoded Entity Output (htmlspecialchars):</div>
  <code class="text-success">${safeEncoded}</code>
  ${renderFlagBanner(3, 'Defensive Output Encoding', 'FLAG{xss_mitigated_safe_encoding}')}
  </div></div>`;

  area.innerHTML = html;
}

// 3. Authentication Security Simulation
function probeAuthUser() {
  const user = document.getElementById('auth-user-input')?.value.trim() || '';
  const area = document.getElementById('auth-enum-result');
  if (!area) return;

  if (user === 'dawit_eth') {
    area.innerHTML = `<div class="p-2 rounded bg-warning bg-opacity-25 border border-warning text-warning small font-mono">
      HTTP 401 Unauthorized: "Incorrect password for user dawit_eth."<br>
      <i class="bi bi-info-circle-fill me-1"></i> Information disclosure: User account exists on server!
    </div>
    ${renderFlagBanner(1, 'User Account Enumeration', 'FLAG{auth_user_enum_discovered}')}`;
  } else {
    area.innerHTML = `<div class="p-2 rounded bg-dark border-cyber text-secondary small font-mono">
      HTTP 404 Not Found: "User does not exist."
    </div>`;
  }
}

function runDictionaryAttack() {
  const area = document.getElementById('auth-crack-result');
  if (!area) return;
  area.innerHTML = `<div class="terminal font-mono mt-3" style="min-height:240px;"><div class="terminal-body small">
    Testing dictionary passwords against dawit_eth...<br>
    [FAIL] password<br>
    [FAIL] 123456<br>
    [FAIL] qwerty<br>
    <span class="text-success fw-bold">[SUCCESS] MATCH FOUND: 'cyberlab2024' (No rate limit enforced)</span>
    ${renderFlagBanner(2, 'Weak Password Brute-Force', 'FLAG{auth_brute_force_cracked}')}
  </div></div>`;
}

// 4. IDOR Simulation
function runIDORSimulation(mode) {
  const idVal = document.getElementById('idor-user-id')?.value.trim() || '1001';
  const area = document.getElementById('idor-result-area');
  if (!area) return;

  const records = {
    '1001': { name: 'Alice Tesfaye', email: 'alice@fictional.lab', gpa: '3.92', grade: 'A', status: 'Active' },
    '1002': { name: 'Bob Girma', email: 'bob.girma@fictional.lab', gpa: '3.10', grade: 'B', status: 'Academic Warning' },
    '1003': { name: 'Carol Kebede', email: 'carol@fictional.lab', gpa: '4.00', grade: 'A+', status: 'Active' }
  };

  let html = `<div class="terminal mt-3" style="min-height:280px;"><div class="terminal-header"><span class="terminal-dot red"></span><span class="terminal-title">API Response (${mode.toUpperCase()})</span></div><div class="terminal-body font-mono">`;

  if (mode === 'unsafe') {
    const rec = records[idVal];
    if (rec) {
      html += `<div class="text-muted small mb-1">Status: <span class="text-success">200 OK</span></div>`;
      html += `<div class="text-white small">Name: ${rec.name}<br>Email: ${rec.email}<br>Confidential GPA: ${rec.gpa}<br>Academic Status: ${rec.status}</div>`;

      if (idVal === '1001') {
        html += renderFlagBanner(1, 'Predictable ID Discovery', 'FLAG{idor_predictable_id_found}');
      } else if (idVal === '1002') {
        html += `<div class="p-2 rounded bg-danger bg-opacity-25 border border-danger text-danger mt-2 small">
          <i class="bi bi-exclamation-triangle-fill me-1"></i> IDOR EXPLOITED: Accessed Bob Girma's record without being authenticated as Bob Girma!
        </div>
        ${renderFlagBanner(2, 'Unauthorized Profile Access', 'FLAG{idor_unauthorized_profile_accessed}')}`;
      }
    } else {
      html += `<div class="text-danger small">404 Record Not Found</div>`;
    }
  } else {
    // Safe
    if (idVal === '1001') {
      html += `<div class="text-success small">200 OK: Authorized session owner verified (Alice Tesfaye).</div>`;
    } else {
      html += `<div class="p-2 rounded bg-success bg-opacity-10 border border-success text-success small">
        <i class="bi bi-shield-check me-1"></i> 403 Forbidden: Server-side check confirmed requested student ID (${idVal}) does not match session owner (1001). Access denied.
      </div>`;
    }
  }
  html += `</div></div>`;
  area.innerHTML = html;
}
"""

with open('frontend/templates/labs/lab_workspace.html', 'r', encoding='utf-8') as f:
    text = f.read()

start_marker = '// 1. SQL Injection Simulation'
end_marker = '// 5. HTTP Headers Simulation'

start_idx = text.find(start_marker)
end_idx = text.find(end_marker)

assert start_idx != -1, "start_marker not found"
assert end_idx != -1, "end_marker not found"

updated = text[:start_idx] + NEW_BLOCK + "\n\n" + text[end_idx:]

with open('frontend/templates/labs/lab_workspace.html', 'w', encoding='utf-8') as f:
    f.write(updated)

print("SUCCESS: lab_workspace.html updated successfully!")

