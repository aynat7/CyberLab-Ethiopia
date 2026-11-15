/**
 * CyberLab Ethiopia - Interactive Lab Workspace Controller
 * Handles real AJAX flag submission, hint discovery, score updates,
 * and educational client-side sandbox simulations.
 */

const CyberLabWorkspace = (function () {
  'use strict';

  // --- 1. Helper: Get CSRF Token from Cookie or DOM ---
  function getCSRFToken() {
    const meta = document.querySelector('input[name="csrfmiddlewaretoken"]');
    if (meta && meta.value) return meta.value;
    const cookies = document.cookie.split(';');
    for (let c of cookies) {
      c = c.trim();
      if (c.startsWith('csrftoken=')) {
        return decodeURIComponent(c.substring('csrftoken='.length));
      }
    }
    return '';
  }

  // --- 2. Flag Banner Generator ---
  function renderFlagBanner(taskNumber, taskTitle, flag) {
    return `
      <div class="flag-captured-banner mt-3 p-3 rounded" style="background: linear-gradient(135deg, rgba(6,182,212,0.14) 0%, rgba(34,197,94,0.12) 100%); border: 1px solid rgba(6,182,212,0.5); box-shadow: 0 0 25px rgba(6,182,212,0.14);">
        <div class="d-flex align-items-center justify-content-between flex-wrap gap-2 mb-2">
          <div class="d-flex align-items-center gap-2">
            <span class="badge bg-success bg-opacity-25 text-success border border-success fw-bold px-2 py-1">
              <i class="bi bi-flag-fill me-1"></i> FLAG CAPTURED
            </span>
            <span class="text-white fw-bold small">Task ${taskNumber}: ${taskTitle}</span>
          </div>
          <div class="d-flex gap-2">
            <button type="button" class="btn btn-sm btn-cyber-primary py-1 px-3 d-flex align-items-center gap-1" onclick="CyberLabWorkspace.fillTaskFlag(${taskNumber}, '${flag}', this)">
              <i class="bi bi-arrow-left-circle-fill"></i> Fill Into Task ${taskNumber}
            </button>
            <button type="button" class="btn btn-sm btn-cyber-outline py-1 px-2 d-flex align-items-center gap-1" onclick="CyberLabWorkspace.copyFlag('${flag}', this)">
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

  // --- 3. Copy Flag to Clipboard ---
  function copyFlag(flag, btn) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(flag).then(() => {
        showCopySuccess(btn, flag);
      }).catch(() => {
        manualPrompt(flag);
      });
    } else {
      manualPrompt(flag);
    }
  }

  function showCopySuccess(btn, flag) {
    if (!btn) return;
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
  }

  function manualPrompt(flag) {
    prompt('Copy flag code manually:', flag);
  }

  // --- 4. Fill Flag into Task Input & Auto-Submit ---
  function fillTaskFlag(taskNumber, flag, btn) {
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
      if (btn) {
        const orig = btn.innerHTML;
        btn.innerHTML = `<i class="bi bi-check-all"></i> Submitted to Task ${taskNumber}!`;
        btn.classList.add('btn-success');
        setTimeout(() => {
          btn.innerHTML = orig;
          btn.classList.remove('btn-success');
        }, 2500);
      }
    } else {
      copyFlag(flag, btn);
    }
  }

  // --- 5. Real AJAX Flag Submission ---
  async function submitFlag(labSlug, taskId) {
    const input = document.getElementById(`flag-input-${taskId}`);
    const btn = document.getElementById(`submit-btn-${taskId}`);
    const feedback = document.getElementById(`feedback-${taskId}`);
    const flagVal = input ? input.value.trim() : '';

    if (!flagVal) {
      if (feedback) {
        feedback.innerHTML = '<i class="bi bi-exclamation-triangle-fill me-1"></i> Please enter a flag code (e.g. <code>FLAG{...}</code>) before submitting.';
        feedback.className = 'small mt-2 p-2 rounded bg-warning bg-opacity-10 border border-warning text-warning';
        feedback.style.display = 'block';
      }
      if (input) input.focus();
      return;
    }

    if (btn) {
      btn.disabled = true;
      btn.innerHTML = '<span class="spinner-border spinner-border-sm me-1" role="status" aria-hidden="true"></span> Verifying...';
    }

    try {
      const response = await fetch(`/api/labs/${labSlug}/submit-task/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-CSRFToken': getCSRFToken()
        },
        body: JSON.stringify({ task_id: taskId, answer: flagVal })
      });

      const data = await response.json();

      if (data.correct) {
        // Success State
        const card = document.getElementById(`task-card-${taskId}`);
        if (card) {
          card.classList.remove('task-active');
          card.classList.add('task-solved');
        }

        const icon = document.getElementById(`task-status-icon-${taskId}`);
        if (icon) icon.innerHTML = '<i class="bi bi-check-circle-fill text-success fs-5"></i>';

        const label = document.getElementById(`task-status-label-${taskId}`);
        if (label) {
          label.textContent = 'Completed';
          label.className = 'fw-semibold text-success';
        }

        // Replace input form with solved banner
        const formGroup = document.getElementById(`task-form-group-${taskId}`);
        if (formGroup) {
          formGroup.outerHTML = `
            <div class="p-2 px-3 rounded bg-dark border border-success d-flex align-items-center justify-content-between text-success small" id="task-solved-banner-${taskId}">
              <span class="d-flex align-items-center gap-2">
                <i class="bi bi-check-all fs-6"></i>
                <strong>Flag Captured & Validated</strong>
              </span>
              <span class="badge bg-success bg-opacity-25 text-success font-mono border border-success">
                Solved
              </span>
            </div>
          `;
        }

        if (feedback) {
          feedback.innerHTML = `<i class="bi bi-check-circle-fill me-1"></i> ${data.message || 'Flag validated! Points credited.'}`;
          feedback.className = 'small mt-2 p-2 rounded bg-success bg-opacity-10 border border-success text-success';
          feedback.style.display = 'block';
        }

        // Update Header Progress and Score Counters
        if (data.score !== undefined) {
          const scoreEl = document.getElementById('headerScoreCount');
          if (scoreEl) scoreEl.textContent = `${data.score}/${data.total_points} pts`;
        }
        if (data.completed_tasks_count !== undefined && data.total_tasks_count !== undefined) {
          const solvedEl = document.getElementById('headerSolvedCount');
          if (solvedEl) solvedEl.textContent = `${data.completed_tasks_count}/${data.total_tasks_count} Solved`;

          const pct = Math.round((data.completed_tasks_count / data.total_tasks_count) * 100);
          const barEl = document.getElementById('headerProgressBar');
          if (barEl) barEl.style.width = `${pct}%`;
        }

        if (window.CyberLab && CyberLab.showToast) {
          CyberLab.showToast(data.message || 'Task completed successfully!', 'success');
        }

        // Check if full lab completed
        if (data.lab_completed) {
          setTimeout(() => {
            const modalEl = document.getElementById('labCompletedModal');
            if (modalEl && window.bootstrap) {
              const modal = new bootstrap.Modal(modalEl);
              modal.show();
            }
          }, 600);
        }
      } else {
        // Error State
        if (feedback) {
          feedback.innerHTML = `<i class="bi bi-x-circle-fill me-1"></i> ${data.message || 'Incorrect flag. Inspect simulation output.'}`;
          feedback.className = 'small mt-2 p-2 rounded bg-danger bg-opacity-10 border border-danger text-danger';
          feedback.style.display = 'block';
        }
        if (input) {
          input.classList.add('border-danger');
          input.focus();
        }
        if (window.CyberLab && CyberLab.showToast) {
          CyberLab.showToast(data.message || 'Incorrect flag submitted.', 'danger');
        }
      }
    } catch (err) {
      console.error('Error submitting flag:', err);
      if (feedback) {
        feedback.innerHTML = '<i class="bi bi-exclamation-triangle-fill me-1"></i> Network error submitting flag. Please try again.';
        feedback.className = 'small mt-2 p-2 rounded bg-danger bg-opacity-10 border border-danger text-danger';
        feedback.style.display = 'block';
      }
    } finally {
      if (btn) {
        btn.disabled = false;
        btn.innerHTML = '<i class="bi bi-send me-1"></i> Submit Flag';
      }
    }
  }

  // --- 6. Real AJAX Hint Reveal ---
  async function revealHint(labSlug, taskId) {
    const hintBtn = document.getElementById(`hint-btn-${taskId}`);
    const hintArea = document.getElementById(`hint-text-${taskId}`);
    const hintContent = document.getElementById(`hint-content-${taskId}`);

    if (hintBtn) {
      hintBtn.disabled = true;
      hintBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-1"></span> Unlocking...';
    }

    try {
      const response = await fetch(`/api/labs/${labSlug}/reveal-hint/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-CSRFToken': getCSRFToken()
        },
        body: JSON.stringify({ task_id: taskId })
      });
      const data = await response.json();
      if (data.success) {
        if (hintContent) hintContent.textContent = data.hint;
        if (hintArea) hintArea.style.display = 'block';
        if (hintBtn) hintBtn.style.display = 'none';
      }
    } catch (err) {
      console.error('Error revealing hint:', err);
    } finally {
      if (hintBtn && hintBtn.style.display !== 'none') {
        hintBtn.disabled = false;
        hintBtn.innerHTML = '<i class="bi bi-unlock"></i> Reveal Task Hint';
      }
    }
  }

  // ========================================================
  // SIMULATION ENGINES (Pure Client-Side Sandboxes)
  // ========================================================

  // 1. SQL Injection Engine
  function autoRunSQL(payload, mode) {
    const input = document.getElementById('sqlInput');
    if (input) {
      input.value = payload;
      input.focus();
    }
    runSQL(mode || 'unsafe');
  }

  function resetSQL() {
    const input = document.getElementById('sqlInput');
    if (input) input.value = '';
    const area = document.getElementById('sqlOutputArea');
    if (area) {
      area.innerHTML = `
        <div class="terminal" style="min-height: 240px; max-height: 480px;">
          <div class="terminal-header">
            <span class="terminal-dot red"></span><span class="terminal-dot yellow"></span><span class="terminal-dot green"></span>
            <span class="terminal-title">Query Execution Output &bull; Database Engine Ready</span>
          </div>
          <div class="terminal-body font-mono p-3" style="min-height: 180px; max-height: 420px; overflow-y: auto;">
            <div class="text-muted small mb-2">[CLEARED] Sandbox reset to initial state.</div>
            <div class="text-secondary small">Enter a query or click one of the quick test payload buttons to execute.</div>
          </div>
        </div>
      `;
    }
  }

  function runSQL(mode) {
    const inputEl = document.getElementById('sqlInput');
    const input = inputEl ? inputEl.value : '';
    const area = document.getElementById('sqlOutputArea');
    if (!area) return;

    const fictionalUsers = [
      { id: 1, username: 'alice_eth', email: 'alice@fictional.lab', role: 'student', grade: 'A' },
      { id: 2, username: 'bob_sec', email: 'bob@fictional.lab', role: 'student', grade: 'B+' },
      { id: 3, username: 'admin_lab', email: 'admin@fictional.lab', role: 'security_admin', grade: 'N/A' },
    ];

    if (mode === 'unsafe') {
      const fakeSQL = `SELECT id, username, email, role FROM users WHERE username = '${input}'`;
      let html = `<div class="terminal" style="min-height: 240px; max-height: 480px;"><div class="terminal-header"><span class="terminal-dot red"></span><span class="terminal-dot yellow"></span><span class="terminal-dot green"></span><span class="terminal-title">Query Execution Output &bull; Vulnerable Raw String Interpolation</span></div><div class="terminal-body font-mono p-3" style="min-height: 180px; max-height: 420px; overflow-y: auto;">`;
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
              <button type="button" class="btn btn-sm btn-cyber-outline" onclick="CyberLabWorkspace.autoRunSQL('\'', 'unsafe')">
                <i class="bi bi-play me-1"></i> Trigger Task 1: Single Quote Anomaly (<code>'</code>)
              </button>
              <button type="button" class="btn btn-sm btn-cyber-danger" onclick="CyberLabWorkspace.autoRunSQL('\' OR 1=1 --', 'unsafe')">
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
          ${renderFlagBanner(3, 'Expose Fictional Database Records', 'FLAG{sql_union_data_leak}')}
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
            <button type="button" class="btn btn-sm btn-cyber-danger" onclick="CyberLabWorkspace.autoRunSQL('\' OR 1=1 --', 'unsafe')">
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
              <button type="button" class="btn btn-sm btn-cyber-outline" onclick="CyberLabWorkspace.autoRunSQL('\'', 'unsafe')">Test Quote Anomaly (Task 1 Flag)</button>
              <button type="button" class="btn btn-sm btn-cyber-danger" onclick="CyberLabWorkspace.autoRunSQL('\' OR 1=1 --', 'unsafe')">Test Auth Bypass (Task 2 & 3 Flags)</button>
            </div>
          </div>
        `;
      }
      html += `</div></div>`;
      area.innerHTML = html;
    } else {
      // Safe Mode
      const fakeSQL = `SELECT id, username, email, role FROM users WHERE username = ?  [bound parameter: "${input}"]`;
      let html = `<div class="terminal" style="min-height: 240px; max-height: 480px;"><div class="terminal-header"><span class="terminal-dot green"></span><span class="terminal-title">Safe Prepared Statement Output</span></div><div class="terminal-body font-mono p-3" style="min-height: 180px; max-height: 420px; overflow-y: auto;">`;
      html += `<div class="mb-2 text-muted">Parameterized Query: <span class="text-success">${fakeSQL}</span></div>`;
      html += `<div class="p-3 rounded bg-success bg-opacity-10 border border-success text-success small mb-3">
        <i class="bi bi-check-circle-fill me-1"></i> <strong>Defensive Parameterized Execution Succeeded.</strong><br>
        The input literal was strictly bound as string data. All single quotes and boolean clauses were neutralized by the ORM/prepared statement engine.
      </div>
      <div class="p-3 rounded" style="background: rgba(239, 68, 68, 0.08); border: 1px dashed rgba(239, 68, 68, 0.3);">
        <div class="text-danger fw-bold small mb-1"><i class="bi bi-exclamation-triangle me-1"></i> Looking for flags?</div>
        <div class="text-secondary small mb-2">Flags are captured by testing the vulnerable implementation. Click below to execute the unsafe query:</div>
        <button type="button" class="btn btn-sm btn-cyber-danger" onclick="CyberLabWorkspace.runSQL('unsafe')">
          <i class="bi bi-lightning-charge me-1"></i> Execute in Vulnerable Mode
        </button>
      </div></div></div>`;
      area.innerHTML = html;
    }
  }

  // 2. XSS Engine
  function autoRunXSS(payload) {
    const input = document.getElementById('xssInput');
    if (input) {
      input.value = payload;
      input.focus();
    }
    runXSS();
  }

  function resetXSS() {
    const input = document.getElementById('xssInput');
    if (input) input.value = '';
    const area = document.getElementById('xssOutputArea');
    if (area) {
      area.innerHTML = `
        <div class="terminal" style="min-height: 240px; max-height: 480px;">
          <div class="terminal-header"><span class="terminal-dot red"></span><span class="terminal-dot yellow"></span><span class="terminal-dot green"></span><span class="terminal-title">XSS Reflection Analysis Console</span></div>
          <div class="terminal-body font-mono p-3"><div class="text-muted small">[CLEARED] Waiting for comment input.</div></div>
        </div>
      `;
    }
  }

  function runXSS() {
    const input = document.getElementById('xssInput')?.value || '';
    const area = document.getElementById('xssOutputArea');
    if (!area) return;

    let html = `<div class="terminal" style="min-height: 240px; max-height: 480px;"><div class="terminal-header"><span class="terminal-dot red"></span><span class="terminal-dot green"></span><span class="terminal-title">XSS Reflection Analysis Output</span></div><div class="terminal-body font-mono p-3" style="min-height: 180px; max-height: 420px; overflow-y: auto;">`;

    if (/<script/i.test(input)) {
      html += `<div class="p-2 rounded bg-danger bg-opacity-25 border border-danger text-danger mb-2">
        <i class="bi bi-exclamation-triangle-fill me-1"></i> <strong>SCRIPT TAG REFLECTED:</strong> The payload executed arbitrary JavaScript inside the simulated browser session!
      </div>
      ${renderFlagBanner(1, 'Reflected Script Tag Injection', 'FLAG{xss_reflected_script_alert}')}`;
    } else if (/<img[^>]+onerror/i.test(input) || /on\w+\s*=/i.test(input)) {
      html += `<div class="p-2 rounded bg-warning bg-opacity-25 border border-warning text-warning mb-2">
        <i class="bi bi-exclamation-triangle-fill me-1"></i> <strong>EVENT HANDLER BYPASS:</strong> Filter blocking &lt;script&gt; bypassed using inline HTML error handlers!
      </div>
      ${renderFlagBanner(2, 'Event Handler Filter Bypass', 'FLAG{xss_event_handler_bypass}')}`;
    } else {
      html += `<div class="text-secondary small mb-2">Input rendered safely. Try testing a <code>&lt;script&gt;</code> or <code>&lt;img onerror=...&gt;</code> payload.</div>`;
    }

    const safeEncoded = input.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
    html += `<hr class="border-secondary my-2">
    <div class="text-success small fw-bold mb-1"><i class="bi bi-shield-check me-1"></i> Safe Encoded Entity Output (htmlspecialchars):</div>
    <code class="text-success">${safeEncoded}</code>
    ${renderFlagBanner(3, 'Verify Context-Aware Entity Encoding', 'FLAG{xss_mitigated_safe_encoding}')}
    </div></div>`;

    area.innerHTML = html;
  }

  // 3. Authentication Engine
  function probeUser(username) {
    const input = document.getElementById('authUserInput');
    if (username && input) {
      input.value = username;
    }
    const val = input ? input.value.trim() : '';
    const area = document.getElementById('authEnumResult');
    if (!area) return;

    if (val === 'dawit_eth') {
      area.innerHTML = `
        <div class="p-2 rounded bg-warning bg-opacity-25 border border-warning text-warning small font-mono">
          HTTP 401 Unauthorized: "Incorrect password for user dawit_eth."<br>
          <i class="bi bi-info-circle-fill me-1"></i> <strong>Information Disclosure:</strong> Account exists on server!
        </div>
        ${renderFlagBanner(1, 'Enumerate Valid Username', 'FLAG{auth_user_enum_discovered}')}
      `;
    } else {
      area.innerHTML = `
        <div class="p-2 rounded bg-dark border-cyber text-secondary small font-mono">
          HTTP 404 Not Found: "User '${val || 'empty'}' does not exist."
        </div>
      `;
    }
  }

  function runBruteForce() {
    const area = document.getElementById('authCrackResult');
    if (!area) return;
    area.innerHTML = `
      <div class="terminal font-mono mt-2" style="min-height: 200px;">
        <div class="terminal-body small p-3">
          Testing dictionary passwords against account <strong class="text-cyan">dawit_eth</strong>...<br>
          <span class="text-muted">[FAIL] password</span><br>
          <span class="text-muted">[FAIL] 123456</span><br>
          <span class="text-muted">[FAIL] qwerty</span><br>
          <span class="text-success fw-bold">[SUCCESS] MATCH FOUND: 'cyberlab2024' (No rate limit enforced)</span>
          ${renderFlagBanner(2, 'Simulate Password Dictionary Attack', 'FLAG{auth_brute_force_cracked}')}
        </div>
      </div>
    `;
  }

  // 4. IDOR Engine
  function autoRunIDOR(idVal, mode) {
    const inp = document.getElementById('idorUserId');
    if (inp) inp.value = idVal;
    runIDOR(mode);
  }

  function runIDOR(mode) {
    const idVal = document.getElementById('idorUserId')?.value.trim() || '1001';
    const area = document.getElementById('idorOutputArea');
    if (!area) return;

    const records = {
      '1001': { name: 'Alice Tesfaye', email: 'alice@fictional.lab', gpa: '3.92', grade: 'A', status: 'Active' },
      '1002': { name: 'Bob Girma', email: 'bob.girma@fictional.lab', gpa: '3.10', grade: 'B', status: 'Academic Warning' },
      '1003': { name: 'Carol Kebede', email: 'carol@fictional.lab', gpa: '4.00', grade: 'A+', status: 'Active' }
    };

    let html = `<div class="terminal" style="min-height: 240px; max-height: 480px;"><div class="terminal-header"><span class="terminal-dot red"></span><span class="terminal-title">API Response (${mode.toUpperCase()})</span></div><div class="terminal-body font-mono p-3" style="min-height: 180px; max-height: 420px; overflow-y: auto;">`;

    if (mode === 'unsafe') {
      const rec = records[idVal];
      if (rec) {
        html += `<div class="text-muted small mb-1">Status: <span class="text-success">200 OK</span></div>`;
        html += `<div class="text-white small">Name: ${rec.name}<br>Email: ${rec.email}<br>Confidential GPA: ${rec.gpa}<br>Academic Status: ${rec.status}</div>`;

        if (idVal === '1001') {
          html += renderFlagBanner(1, 'Inspect Authorized Profile Record', 'FLAG{idor_predictable_id_found}');
        } else if (idVal === '1002') {
          html += `
            <div class="p-2 rounded bg-danger bg-opacity-25 border border-danger text-danger mt-2 small">
              <i class="bi bi-exclamation-triangle-fill me-1"></i> <strong>IDOR EXPLOITED:</strong> Accessed Bob Girma's confidential record without authorization!
            </div>
            ${renderFlagBanner(2, 'Access Unauthorized Record (Bob Girma)', 'FLAG{idor_unauthorized_profile_accessed}')}
          `;
        }
      } else {
        html += `<div class="text-danger small">404 Record Not Found for User ID ${idVal}</div>`;
      }
    } else {
      if (idVal === '1001') {
        html += `<div class="text-success small">200 OK: Authorized session owner verified (Alice Tesfaye).</div>`;
      } else {
        html += `
          <div class="p-2 rounded bg-success bg-opacity-10 border border-success text-success small">
            <i class="bi bi-shield-check me-1"></i> <strong>403 Forbidden:</strong> Server-side check confirmed requested student ID (${idVal}) does not match session owner (1001). Access denied.
          </div>
        `;
      }
    }
    html += `</div></div>`;
    area.innerHTML = html;
  }

  // 5. HTTP Headers Engine
  function auditHeaders() {
    const area = document.getElementById('headersOutputArea');
    if (!area) return;
    area.innerHTML = `
      <div class="terminal font-mono" style="min-height: 240px;">
        <div class="terminal-body small p-3">
          <div>HTTP/1.1 200 OK</div>
          <div class="text-muted">Server: Apache/2.4.58 (Unix)</div>
          <div class="text-muted">Content-Type: text/html; charset=UTF-8</div>
          <div class="text-danger">❌ MISSING: X-Frame-Options (Clickjacking vulnerability present)</div>
          <div class="text-danger">❌ MISSING: Content-Security-Policy (Unrestricted script execution)</div>
          <div class="text-danger">❌ MISSING: Strict-Transport-Security (HSTS not configured)</div>
          ${renderFlagBanner(1, 'Identify Missing Clickjacking Protection', 'FLAG{x_frame_options_missing}')}
        </div>
      </div>
    `;
  }

  function testClickjacking() {
    const area = document.getElementById('headersOutputArea');
    if (!area) return;
    area.innerHTML = `
      <div class="terminal font-mono" style="min-height: 240px;">
        <div class="terminal-body small p-3">
          <div class="text-warning mb-2">Simulating &lt;iframe src="http://target.local"&gt; embedding attack...</div>
          <div class="p-2 rounded bg-warning bg-opacity-25 border border-warning text-warning mb-2">
            ⚠️ Target website successfully rendered inside third-party frame! Vulnerable to Clickjacking UI Redress.
          </div>
          <div class="text-white small mb-2">Recommended CSP: <code class="text-cyan">Content-Security-Policy: default-src 'self'</code></div>
          ${renderFlagBanner(2, 'Configure Content-Security-Policy', 'FLAG{csp_default_src_self}')}
        </div>
      </div>
    `;
  }

  // 6. Password Entropy Engine
  function testPassword(pwd) {
    const input = document.getElementById('passwordInput');
    if (input) {
      input.value = pwd;
      input.dispatchEvent(new Event('input'));
    }
  }

  function initPasswordListener() {
    const input = document.getElementById('passwordInput');
    const area = document.getElementById('passwordResultArea');
    if (!input || !area) return;

    input.addEventListener('input', function () {
      const val = this.value;
      if (!val) { area.innerHTML = ''; return; }

      const isCommon = ['password', '123456', 'password123', 'letmein', 'qwerty', 'admin2024'].includes(val.toLowerCase());
      let score = 0;
      if (val.length >= 8) score++;
      if (val.length >= 14) score += 2;
      if (/[A-Z]/.test(val)) score++;
      if (/[0-9]/.test(val)) score++;
      if (/[^A-Za-z0-9]/.test(val)) score++;

      let html = `<div class="mt-2 font-mono small">`;
      if (isCommon) {
        html += `
          <div class="p-2 rounded bg-danger bg-opacity-25 border border-danger text-danger mb-2">
            <i class="bi bi-x-octagon me-1"></i> <strong>KNOWN DICTIONARY PASSWORD:</strong> Cracked in under 0.001s via rainbow table!
          </div>
          ${renderFlagBanner(1, 'Trigger Dictionary Blacklist Detection', 'FLAG{pwd_dictionary_fail}')}
        `;
      }

      if (val.length >= 14 && score >= 5 && !isCommon) {
        html += `
          <div class="p-2 rounded bg-success bg-opacity-25 border border-success text-success mb-2">
            <i class="bi bi-shield-check me-1"></i> <strong>EXCELLENT PASSPHRASE ENTROPY:</strong> Crack time estimated at &gt; 10,000 years!
          </div>
          ${renderFlagBanner(2, 'Generate High-Entropy Passphrase', 'FLAG{pwd_high_entropy_passphrase}')}
        `;
      }
      html += `</div>`;
      area.innerHTML = html;
    });
  }

  // 7. Network Terminal Engine
  function runNetworkCommand(cmd) {
    const input = document.getElementById('networkTerminalInput');
    if (input) {
      input.value = cmd;
      handleNetworkKey({ key: 'Enter' });
    }
  }

  function handleNetworkKey(e) {
    if (e.key !== 'Enter') return;
    const input = document.getElementById('networkTerminalInput');
    const history = document.getElementById('networkTerminalHistory');
    const screen = document.getElementById('networkTerminalScreen');
    if (!input || !history) return;

    const cmd = input.value.trim();
    input.value = '';

    let out = `<div class="font-mono small mt-2"><span class="sim-terminal-prompt fw-bold">student@cyberlab:~$</span> ${cmd}</div>`;

    if (cmd === 'clear') {
      history.innerHTML = '';
      return;
    } else if (cmd === 'help') {
      out += `<div class="text-secondary small font-mono">Available: nmap 192.168.10.50, cat packet_capture.txt, clear, help</div>`;
    } else if (cmd.includes('nmap')) {
      out += `
        <div class="text-white small font-mono">
          Starting Nmap 7.94 ( https://nmap.org )<br>
          Nmap scan report for 192.168.10.50<br>
          PORT   STATE SERVICE VERSION<br>
          21/tcp open  ftp     vsftpd 3.0.3<br>
          <span class="text-warning">23/tcp open  telnet  Linux telnetd (UNENCRYPTED PLAINTEXT)</span><br>
          80/tcp open  http    nginx 1.18.0<br>
          ${renderFlagBanner(1, 'Discover Unencrypted Telnet Service', 'FLAG{net_telnet_port_23_open}')}
        </div>
      `;
    } else if (cmd.includes('packet_capture') || cmd.includes('cat')) {
      out += `
        <div class="text-white small font-mono">
          --- PACKET #14 Telnet Stream Capture ---<br>
          [192.168.10.10:48291 -> 192.168.10.50:23]<br>
          TELNET LOGIN: <span class="text-info">router_admin</span><br>
          TELNET PASS:  <span class="text-danger">AddisSecPass2024!</span><br>
          AUTHENTICATION GRANTED: Entering Privileged Exec Mode.<br>
          ${renderFlagBanner(2, 'Extract Cleartext Network Credentials', 'FLAG{net_plaintext_creds_captured}')}
        </div>
      `;
    } else {
      out += `<div class="text-danger small font-mono">bash: ${cmd}: command not found. Type 'help' for command list.</div>`;
    }

    history.innerHTML += out;
    if (screen) screen.scrollTop = screen.scrollHeight;
  }

  // 8. Linux Terminal Engine
  function runLinuxCommand(cmd) {
    const input = document.getElementById('linuxTerminalInput');
    if (input) {
      input.value = cmd;
      handleLinuxKey({ key: 'Enter' });
    }
  }

  function handleLinuxKey(e) {
    if (e.key !== 'Enter') return;
    const input = document.getElementById('linuxTerminalInput');
    const history = document.getElementById('linuxTerminalHistory');
    const screen = document.getElementById('linuxTerminalScreen');
    if (!input || !history) return;

    const cmd = input.value.trim();
    input.value = '';

    let out = `<div class="font-mono small mt-2"><span class="sim-terminal-prompt fw-bold">auditor@sec-node:~$</span> ${cmd}</div>`;

    if (cmd === 'clear') {
      history.innerHTML = '';
      return;
    } else if (cmd === 'help') {
      out += `<div class="text-secondary small font-mono">Available: ls -la /var/www/html, find / -perm -4000, cat /var/www/html/config.php, whoami, clear, help</div>`;
    } else if (cmd.includes('ls')) {
      out += `
        <div class="text-white small font-mono">
          drwxr-xr-x 2 root     root     4096 Nov 10 18:20 .<br>
          drwxr-xr-x 3 root     root     4096 Nov 10 18:15 ..<br>
          -rw-r--r-- 1 www-data www-data  842 Nov 10 18:18 index.php<br>
          <span class="text-danger">-rwxrwxrwx 1 www-data www-data 1204 Nov 10 18:22 config.php (WORLD-WRITABLE 777)</span><br>
          ${renderFlagBanner(1, 'Locate World-Writable Sensitive File', 'FLAG{linux_world_writable_found}')}
        </div>
      `;
    } else if (cmd.includes('-4000') || cmd.includes('find')) {
      out += `
        <div class="text-white small font-mono">
          /usr/bin/passwd<br>
          /usr/bin/sudo<br>
          /usr/bin/chsh<br>
          <span class="text-warning">/usr/local/bin/backup_util (SUID bit set, executes as root without path sanitize)</span><br>
          ${renderFlagBanner(2, 'Audit SUID Privilege Escalation Vector', 'FLAG{linux_suid_privesc_audited}')}
        </div>
      `;
    } else if (cmd.includes('cat') && cmd.includes('config.php')) {
      out += `
        <div class="text-white small font-mono">
          &lt;?php<br>
          $db_host = 'localhost';<br>
          $db_user = 'webapp_user';<br>
          $db_pass = 'SecretPass_Eth2026!';<br>
          ?&gt;
        </div>
      `;
    } else if (cmd === 'whoami') {
      out += `<div class="text-white small font-mono">auditor (uid=1001, gid=1001)</div>`;
    } else {
      out += `<div class="text-danger small font-mono">bash: ${cmd}: command not found. Type 'help' for command list.</div>`;
    }

    history.innerHTML += out;
    if (screen) screen.scrollTop = screen.scrollHeight;
  }

  // --- Initialize on DOM Loaded ---
  document.addEventListener('DOMContentLoaded', function () {
    initPasswordListener();
  });

  return {
    submitFlag,
    revealHint,
    copyFlag,
    fillTaskFlag,
    autoRunSQL,
    runSQL,
    resetSQL,
    autoRunXSS,
    runXSS,
    resetXSS,
    probeUser,
    runBruteForce,
    autoRunIDOR,
    runIDOR,
    auditHeaders,
    testClickjacking,
    testPassword,
    runNetworkCommand,
    handleNetworkKey,
    runLinuxCommand,
    handleLinuxKey
  };
})();

// Subtab switcher for left panel (Challenges vs Intel)
function switchTaskSubTab(tab) {
  const chalBtn = document.getElementById('btnTabChallenges');
  const intelBtn = document.getElementById('btnTabIntel');
  const chalDiv = document.getElementById('subTabChallenges');
  const intelDiv = document.getElementById('subTabIntel');

  if (tab === 'challenges') {
    chalBtn?.classList.add('active', 'text-cyan', 'fw-bold');
    chalBtn?.classList.remove('text-secondary');
    intelBtn?.classList.remove('active', 'text-cyan', 'fw-bold');
    intelBtn?.classList.add('text-secondary');

    if (chalDiv) chalDiv.style.display = 'flex';
    if (intelDiv) intelDiv.setAttribute('style', 'display: none !important;');
  } else {
    intelBtn?.classList.add('active', 'text-cyan', 'fw-bold');
    intelBtn?.classList.remove('text-secondary');
    chalBtn?.classList.remove('active', 'text-cyan', 'fw-bold');
    chalBtn?.classList.add('text-secondary');

    if (intelDiv) intelDiv.style.display = 'flex';
    if (chalDiv) chalDiv.setAttribute('style', 'display: none !important;');
  }
}
