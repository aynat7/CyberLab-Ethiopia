import re

with open('frontend/templates/labs/lab_workspace.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. UPGRADE XSS SIMULATION MARKUP
old_xss_markup = """    {% elif lab.slug == 'xss-lab' %}
      <!-- 2. XSS Simulation -->
      <div class="card-cyber p-4 mb-4">
        <h3 class="h6 text-white fw-bold mb-3 d-flex align-items-center gap-2">
          <i class="bi bi-code-slash text-cyan"></i> Addis Forum Comment Injection Sandbox
        </h3>
        <p class="text-secondary small mb-3">
          Enter community comments to test reflected script execution and filter bypasses.
        </p>

        <div class="p-3 rounded bg-surface border-cyber mb-3">
          <label class="form-label small text-muted">Post Comment Input:</label>
          <div class="input-group mb-2">
            <input type="text" id="xss-input" class="form-control form-control-cyber font-mono" placeholder="Try: <script>alert('XSS')</script> or <img src=x onerror=alert(1)>">
          </div>
          <button id="xss-submit" class="btn btn-cyber-primary btn-sm" onclick="runXSSSimulation()">
            <i class="bi bi-play-circle me-1"></i> Test Comment Output
          </button>
        </div>

        <div id="xss-result-area"></div>
      </div>"""

new_xss_markup = """    {% elif lab.slug == 'xss-lab' %}
      <!-- 2. XSS Simulation -->
      <div class="card-cyber p-3 p-md-4 mb-4">
        <div class="d-flex justify-content-between align-items-center mb-2 flex-wrap gap-2">
          <h3 class="h6 text-white fw-bold mb-0 d-flex align-items-center gap-2">
            <i class="bi bi-code-slash text-cyan"></i> Addis Forum Comment Injection Sandbox
          </h3>
          <span class="badge bg-danger bg-opacity-25 text-danger border border-danger small">
            <i class="bi bi-exclamation-triangle-fill me-1"></i> Reflected XSS Sandbox
          </span>
        </div>
        <p class="text-secondary small mb-3">
          Enter community comments to test reflected script execution and filter bypasses against the fictional Addis Forum server.
        </p>

        <!-- Quick 1-Click Payloads Toolbar -->
        <div class="p-2 px-3 rounded bg-surface border-cyber mb-3">
          <div class="d-flex align-items-center justify-content-between mb-2 flex-wrap gap-1">
            <span class="text-white small fw-bold" style="font-size:0.75rem;">
              <i class="bi bi-lightning-charge-fill text-warning me-1"></i> Quick Test Payloads:
            </span>
            <span class="text-muted small" style="font-size:0.7rem;">Click to load & execute payload:</span>
          </div>
          <div class="d-flex gap-2 flex-wrap">
            <button type="button" class="btn btn-sm btn-cyber-outline py-1 px-2" style="font-size:0.75rem;" onclick="autoFillAndRunXSS('<script>alert(\\'XSS\\')<\\/script>')">
              <i class="bi bi-play me-1"></i> <strong>Task 1:</strong> Script Tag (<code>&lt;script&gt;</code>)
            </button>
            <button type="button" class="btn btn-sm btn-cyber-danger py-1 px-2" style="font-size:0.75rem;" onclick="autoFillAndRunXSS('<img src=x onerror=alert(1)>')">
              <i class="bi bi-bug me-1"></i> <strong>Task 2:</strong> Event Handler (<code>&lt;img onerror&gt;</code>)
            </button>
            <button type="button" class="btn btn-sm btn-cyber-ghost py-1 px-2" style="font-size:0.75rem;" onclick="autoFillAndRunXSS('Hello from Addis Ababa cybersecurity team!')">
              <i class="bi bi-shield-check me-1"></i> Plain Comment (Safe Text)
            </button>
          </div>
        </div>

        <!-- Output Terminal -->
        <div id="xss-result-area" class="mb-3" style="scroll-margin-top: 80px;">
          <div class="terminal" style="min-height: 200px; max-height: 380px;">
            <div class="terminal-header">
              <span class="terminal-dot red"></span><span class="terminal-dot yellow"></span><span class="terminal-dot green"></span>
              <span class="terminal-title">XSS Reflection Analysis &bull; Browser Engine Ready</span>
            </div>
            <div class="terminal-body font-mono" style="min-height: 150px; max-height: 320px; overflow-y: auto;">
              <div class="text-muted small mb-2">
                [ENGINE READY] Reflected comment parser active on endpoint: <span class="text-cyan">/addis-forum/post-comment</span>
              </div>
              <div class="p-2 px-3 rounded mb-2" style="background: rgba(6,182,212,0.06); border: 1px dashed rgba(6,182,212,0.3);">
                <div class="text-cyan fw-bold small mb-1"><i class="bi bi-terminal me-1"></i> Target Objectives:</div>
                <div class="text-secondary small" style="font-size:0.78rem;">
                  1. Trigger reflected script execution via a <code>&lt;script&gt;</code> tag to capture <strong>Task 1 Flag</strong>.<br>
                  2. Bypass standard keyword filters using inline event handlers like <code>&lt;img onerror&gt;</code> for <strong>Task 2 Flag</strong>.<br>
                  3. Observe how defensive entity encoding sanitizes the output for <strong>Task 3 Flag</strong>.
                </div>
              </div>
              <div class="d-flex gap-2 flex-wrap mt-2">
                <button type="button" class="btn btn-sm btn-cyber-outline py-1 px-3" onclick="autoFillAndRunXSS('<script>alert(\\'XSS\\')<\\/script>')">
                  <i class="bi bi-play-circle me-1"></i> Run Task 1 Script Test
                </button>
                <button type="button" class="btn btn-sm btn-cyber-danger py-1 px-3" onclick="autoFillAndRunXSS('<img src=x onerror=alert(1)>')">
                  <i class="bi bi-bug me-1"></i> Run Task 2 Filter Bypass Test
                </button>
              </div>
            </div>
          </div>
        </div>

        <div class="p-3 rounded bg-surface border-cyber">
          <label class="form-label small text-muted mb-1" for="xss-input">Post Comment Input:</label>
          <div class="input-group mb-2">
            <span class="input-group-text bg-dark border-cyber text-cyan font-mono"><i class="bi bi-code"></i></span>
            <input type="text" id="xss-input" class="form-control form-control-cyber font-mono" placeholder="Try: <script>alert('XSS')</script> or <img src=x onerror=alert(1)>" onkeydown="if(event.key==='Enter') runXSSSimulation()">
          </div>
          <button id="xss-submit" class="btn btn-cyber-primary btn-sm" onclick="runXSSSimulation()">
            <i class="bi bi-play-circle me-1"></i> Test Comment Output
          </button>
        </div>
      </div>"""

if old_xss_markup in content:
    content = content.replace(old_xss_markup, new_xss_markup)
    print("Replaced XSS markup")
else:
    print("WARNING: old_xss_markup not found directly")

# 2. UPGRADE AUTH LAB MARKUP
old_auth_markup = """    {% elif lab.slug == 'auth-security-lab' %}
      <!-- 3. Authentication Security Simulation -->
      <div class="card-cyber p-4 mb-4">
        <h3 class="h6 text-white fw-bold mb-3 d-flex align-items-center gap-2">
          <i class="bi bi-key-fill text-cyan"></i> Enterprise Login & User Enumeration Console
        </h3>
        <p class="text-secondary small mb-3">
          Test usernames to analyze server response messages and run a simulated dictionary attack against the discovered account.
        </p>

        <div class="row g-3 mb-3">
          <div class="col-md-6">
            <div class="p-3 rounded bg-surface border-cyber">
              <label class="form-label small text-muted">Username Enumeration Probe:</label>
              <div class="input-group mb-2">
                <input type="text" id="auth-user-input" class="form-control form-control-cyber font-mono" placeholder="Try: admin, guest, or dawit_eth">
              </div>
              <button class="btn btn-cyber-outline btn-sm w-100" onclick="probeAuthUser()">
                <i class="bi bi-person-check me-1"></i> Probe Username
              </button>
              <div id="auth-enum-result" class="mt-2"></div>
            </div>
          </div>

          <div class="col-md-6">
            <div class="p-3 rounded bg-surface border-cyber">
              <label class="form-label small text-muted">Simulate Dictionary Attack:</label>
              <div class="text-muted small mb-2" style="font-size:0.75rem;">Target: <strong class="text-cyan" id="authTargetUser">dawit_eth</strong></div>
              <button class="btn btn-cyber-danger btn-sm w-100" onclick="runDictionaryAttack()">
                <i class="bi bi-unlock-fill me-1"></i> Run Simulated Wordlist
              </button>
              <div id="auth-crack-result" class="mt-2"></div>
            </div>
          </div>
        </div>
      </div>"""

new_auth_markup = """    {% elif lab.slug == 'auth-security-lab' %}
      <!-- 3. Authentication Security Simulation -->
      <div class="card-cyber p-3 p-md-4 mb-4">
        <div class="d-flex justify-content-between align-items-center mb-2 flex-wrap gap-2">
          <h3 class="h6 text-white fw-bold mb-0 d-flex align-items-center gap-2">
            <i class="bi bi-key-fill text-cyan"></i> Enterprise Login & User Enumeration Console
          </h3>
          <span class="badge bg-danger bg-opacity-25 text-danger border border-danger small">
            <i class="bi bi-exclamation-triangle-fill me-1"></i> Authentication Vulnerability Sandbox
          </span>
        </div>
        <p class="text-secondary small mb-3">
          Probe usernames to analyze differential error messages (user enumeration) and execute a simulated dictionary attack against the identified account.
        </p>

        <!-- Quick Probe Toolbar -->
        <div class="p-2 px-3 rounded bg-surface border-cyber mb-3">
          <div class="d-flex align-items-center justify-content-between mb-2 flex-wrap gap-1">
            <span class="text-white small fw-bold" style="font-size:0.75rem;">
              <i class="bi bi-lightning-charge-fill text-warning me-1"></i> Quick Test Accounts:
            </span>
            <span class="text-muted small" style="font-size:0.7rem;">Click to probe username immediately:</span>
          </div>
          <div class="d-flex gap-2 flex-wrap">
            <button type="button" class="btn btn-sm btn-cyber-outline py-1 px-2" style="font-size:0.75rem;" onclick="probeSpecificUser('admin')">
              <i class="bi bi-person me-1"></i> Probe: <code>admin</code>
            </button>
            <button type="button" class="btn btn-sm btn-cyber-outline py-1 px-2" style="font-size:0.75rem;" onclick="probeSpecificUser('guest')">
              <i class="bi bi-person me-1"></i> Probe: <code>guest</code>
            </button>
            <button type="button" class="btn btn-sm btn-cyber-primary py-1 px-2" style="font-size:0.75rem;" onclick="probeSpecificUser('dawit_eth')">
              <i class="bi bi-person-check-fill me-1"></i> <strong>Task 1:</strong> Probe Valid User: <code>dawit_eth</code>
            </button>
            <button type="button" class="btn btn-sm btn-cyber-danger py-1 px-2" style="font-size:0.75rem;" onclick="runDictionaryAttack()">
              <i class="bi bi-unlock-fill me-1"></i> <strong>Task 2:</strong> Run Wordlist on <code>dawit_eth</code>
            </button>
          </div>
        </div>

        <div class="row g-3">
          <div class="col-md-6">
            <div class="p-3 rounded bg-surface border-cyber h-100">
              <label class="form-label small text-muted mb-1" for="auth-user-input">Username Enumeration Probe:</label>
              <div class="input-group mb-2">
                <span class="input-group-text bg-dark border-cyber text-cyan font-mono"><i class="bi bi-person"></i></span>
                <input type="text" id="auth-user-input" class="form-control form-control-cyber font-mono" placeholder="Try: admin, guest, or dawit_eth" onkeydown="if(event.key==='Enter') probeAuthUser()">
              </div>
              <button class="btn btn-cyber-outline btn-sm w-100" onclick="probeAuthUser()">
                <i class="bi bi-person-check me-1"></i> Probe Username Response
              </button>
              <div id="auth-enum-result" class="mt-3"></div>
            </div>
          </div>

          <div class="col-md-6">
            <div class="p-3 rounded bg-surface border-cyber h-100">
              <label class="form-label small text-muted mb-1">Simulate Dictionary Attack:</label>
              <div class="text-muted small mb-2" style="font-size:0.75rem;">Target Account: <strong class="text-cyan font-mono" id="authTargetUser">dawit_eth</strong></div>
              <button class="btn btn-cyber-danger btn-sm w-100 mb-2" onclick="runDictionaryAttack()">
                <i class="bi bi-unlock-fill me-1"></i> Launch Dictionary Brute-Force
              </button>
              <div id="auth-crack-result"></div>
            </div>
          </div>
        </div>
      </div>"""

if old_auth_markup in content:
    content = content.replace(old_auth_markup, new_auth_markup)
    print("Replaced Auth markup")
else:
    print("WARNING: old_auth_markup not found directly")

# 3. UPGRADE IDOR LAB MARKUP
old_idor_markup = """    {% elif lab.slug == 'idor-lab' %}
      <!-- 4. IDOR Simulation -->
      <div class="card-cyber p-4 mb-4">
        <h3 class="h6 text-white fw-bold mb-3 d-flex align-items-center gap-2">
          <i class="bi bi-person-badge text-cyan"></i> Student Records REST API Inspector
        </h3>
        <p class="text-secondary small mb-3">
          You are logged in as student <strong class="text-white">Alice Tesfaye (ID: 1001)</strong>. Test manipulating the URL parameter to inspect access control policies.
        </p>

        <div class="p-3 rounded bg-surface border-cyber mb-3">
          <label class="form-label small text-muted">API Request URL:</label>
          <div class="input-group mb-3">
            <span class="input-group-text bg-dark border-cyber text-muted font-mono" style="font-size:0.78rem;">GET /api/v1/students?user_id=</span>
            <input type="number" id="idor-user-id" class="form-control form-control-cyber font-mono" value="1001" placeholder="1001, 1002, 1003">
          </div>
          <div class="d-flex gap-2">
            <button id="idor-unsafe-submit" class="btn btn-cyber-danger btn-sm" onclick="runIDORSimulation('unsafe')">
              <i class="bi bi-box-arrow-in-right me-1"></i> Unsafe Access (No Authorization Check)
            </button>
            <button id="idor-safe-submit" class="btn btn-cyber-primary btn-sm" onclick="runIDORSimulation('safe')">
              <i class="bi bi-shield-lock me-1"></i> Safe Access (With Owner Check)
            </button>
          </div>
        </div>

        <div id="idor-result-area"></div>
      </div>"""

new_idor_markup = """    {% elif lab.slug == 'idor-lab' %}
      <!-- 4. IDOR Simulation -->
      <div class="card-cyber p-3 p-md-4 mb-4">
        <div class="d-flex justify-content-between align-items-center mb-2 flex-wrap gap-2">
          <h3 class="h6 text-white fw-bold mb-0 d-flex align-items-center gap-2">
            <i class="bi bi-person-badge text-cyan"></i> Student Records REST API Inspector
          </h3>
          <span class="badge bg-danger bg-opacity-25 text-danger border border-danger small">
            <i class="bi bi-exclamation-triangle-fill me-1"></i> Insecure Direct Object Reference Sandbox
          </span>
        </div>
        <p class="text-secondary small mb-3">
          Current authenticated session: <strong class="text-white">Alice Tesfaye (Student ID: 1001)</strong>. Test manipulating the user_id parameter to uncover missing object-level access controls.
        </p>

        <!-- Quick 1-Click Payloads Toolbar -->
        <div class="p-2 px-3 rounded bg-surface border-cyber mb-3">
          <div class="d-flex align-items-center justify-content-between mb-2 flex-wrap gap-1">
            <span class="text-white small fw-bold" style="font-size:0.75rem;">
              <i class="bi bi-lightning-charge-fill text-warning me-1"></i> Quick Test Parameters:
            </span>
            <span class="text-muted small" style="font-size:0.7rem;">Click to test object identifiers:</span>
          </div>
          <div class="d-flex gap-2 flex-wrap">
            <button type="button" class="btn btn-sm btn-cyber-outline py-1 px-2" style="font-size:0.75rem;" onclick="autoFillAndRunIDOR('1001', 'unsafe')">
              <i class="bi bi-person me-1"></i> <strong>Task 1:</strong> Predictable ID <code>1001</code> (Own Profile)
            </button>
            <button type="button" class="btn btn-sm btn-cyber-danger py-1 px-2" style="font-size:0.75rem;" onclick="autoFillAndRunIDOR('1002', 'unsafe')">
              <i class="bi bi-bug me-1"></i> <strong>Task 2:</strong> Tamper ID <code>1002</code> (Bob Girma's Records)
            </button>
            <button type="button" class="btn btn-sm btn-cyber-primary py-1 px-2" style="font-size:0.75rem;" onclick="autoFillAndRunIDOR('1003', 'unsafe')">
              <i class="bi bi-database-exclamation me-1"></i> Tamper ID <code>1003</code> (Carol Kebede)
            </button>
            <button type="button" class="btn btn-sm btn-cyber-ghost py-1 px-2" style="font-size:0.75rem;" onclick="autoFillAndRunIDOR('1002', 'safe')">
              <i class="bi bi-shield-check me-1"></i> Parameterized Safe Check (Owner Enforced)
            </button>
          </div>
        </div>

        <div class="p-3 rounded bg-surface border-cyber mb-3">
          <label class="form-label small text-muted mb-1" for="idor-user-id">API Request Parameter:</label>
          <div class="input-group mb-3">
            <span class="input-group-text bg-dark border-cyber text-muted font-mono" style="font-size:0.78rem;">GET /api/v1/students?user_id=</span>
            <input type="number" id="idor-user-id" class="form-control form-control-cyber font-mono" value="1001" placeholder="1001, 1002, 1003" onkeydown="if(event.key==='Enter') runIDORSimulation('unsafe')">
          </div>
          <div class="d-flex gap-2 flex-wrap">
            <button id="idor-unsafe-submit" class="btn btn-cyber-danger btn-sm" onclick="runIDORSimulation('unsafe')">
              <i class="bi bi-box-arrow-in-right me-1"></i> Unsafe Access (No Authorization Check)
            </button>
            <button id="idor-safe-submit" class="btn btn-cyber-primary btn-sm" onclick="runIDORSimulation('safe')">
              <i class="bi bi-shield-lock me-1"></i> Safe Access (With Owner Check)
            </button>
          </div>
        </div>

        <div id="idor-result-area"></div>
      </div>"""

if old_idor_markup in content:
    content = content.replace(old_idor_markup, new_idor_markup)
    print("Replaced IDOR markup")
else:
    print("WARNING: old_idor_markup not found directly")

# 4. UPGRADE PASSWORD LAB MARKUP
old_pwd_markup = """    {% elif lab.slug == 'password-lab' %}
      <!-- 6. Password Security Simulation -->
      <div class="card-cyber p-4 mb-4">
        <h3 class="h6 text-white fw-bold mb-3 d-flex align-items-center gap-2">
          <i class="bi bi-shield-lock text-cyan"></i> Interactive Password Entropy Evaluator
        </h3>
        <p class="text-secondary small mb-3">
          Evaluate password length vs dictionary patterns. Discover why common passwords trigger blacklist flags and build a high-entropy passphrase.
        </p>

        <div class="p-3 rounded bg-surface border-cyber mb-3">
          <label class="form-label small text-muted">Test Password Candidate:</label>
          <input type="text" id="password-check-input" class="form-control form-control-cyber font-mono mb-2" placeholder="e.g. password123 or correct-horse-battery-staple!">
          <div id="password-strength-result"></div>
        </div>
      </div>"""

new_pwd_markup = """    {% elif lab.slug == 'password-lab' %}
      <!-- 6. Password Security Simulation -->
      <div class="card-cyber p-3 p-md-4 mb-4">
        <div class="d-flex justify-content-between align-items-center mb-2 flex-wrap gap-2">
          <h3 class="h6 text-white fw-bold mb-0 d-flex align-items-center gap-2">
            <i class="bi bi-shield-lock text-cyan"></i> Interactive Password Entropy Evaluator
          </h3>
          <span class="badge bg-danger bg-opacity-25 text-danger border border-danger small">
            <i class="bi bi-exclamation-triangle-fill me-1"></i> Password Policy Sandbox
          </span>
        </div>
        <p class="text-secondary small mb-3">
          Evaluate candidate password entropy vs rainbow table lookups. Discover why common passwords trigger dictionary blacklist warnings and formulate a high-entropy passphrase.
        </p>

        <!-- Quick 1-Click Payloads Toolbar -->
        <div class="p-2 px-3 rounded bg-surface border-cyber mb-3">
          <div class="d-flex align-items-center justify-content-between mb-2 flex-wrap gap-1">
            <span class="text-white small fw-bold" style="font-size:0.75rem;">
              <i class="bi bi-lightning-charge-fill text-warning me-1"></i> Quick Test Passwords:
            </span>
            <span class="text-muted small" style="font-size:0.7rem;">Click to evaluate candidate immediately:</span>
          </div>
          <div class="d-flex gap-2 flex-wrap">
            <button type="button" class="btn btn-sm btn-cyber-danger py-1 px-2" style="font-size:0.75rem;" onclick="testCandidatePassword('password123')">
              <i class="bi bi-x-circle me-1"></i> <strong>Task 1:</strong> Dictionary Fail (<code>password123</code>)
            </button>
            <button type="button" class="btn btn-sm btn-cyber-outline py-1 px-2" style="font-size:0.75rem;" onclick="testCandidatePassword('admin2024')">
              <i class="bi bi-dash-circle me-1"></i> Weak (<code>admin2024</code>)
            </button>
            <button type="button" class="btn btn-sm btn-cyber-primary py-1 px-2" style="font-size:0.75rem;" onclick="testCandidatePassword('CyberSecurityEth#2026_Enterprise')">
              <i class="bi bi-check-circle-fill me-1"></i> <strong>Task 2:</strong> High Entropy (<code>CyberSecurityEth#2026_Enterprise</code>)
            </button>
          </div>
        </div>

        <div class="p-3 rounded bg-surface border-cyber mb-3">
          <label class="form-label small text-muted mb-1" for="password-check-input">Test Password Candidate:</label>
          <div class="input-group mb-2">
            <span class="input-group-text bg-dark border-cyber text-cyan font-mono"><i class="bi bi-key"></i></span>
            <input type="text" id="password-check-input" class="form-control form-control-cyber font-mono" placeholder="e.g. password123 or CyberSecurityEth#2026_Enterprise">
          </div>
          <div id="password-strength-result"></div>
        </div>
      </div>"""

if old_pwd_markup in content:
    content = content.replace(old_pwd_markup, new_pwd_markup)
    print("Replaced Password markup")
else:
    print("WARNING: old_pwd_markup not found directly")

# 5. UPGRADE NETWORK TERMINAL MARKUP
old_net_markup = """    {% elif lab.slug == 'network-security-lab' %}
      <!-- 7. Network Security Fundamentals Simulation -->
      <div class="card-cyber p-4 mb-4">
        <h3 class="h6 text-white fw-bold mb-3 d-flex align-items-center gap-2">
          <i class="bi bi-terminal text-cyan"></i> Simulated Network Terminal
        </h3>
        <p class="text-secondary small mb-3">
          Audit target host <code class="text-cyan">192.168.10.50</code>. Run port scans and inspect captured packet files inside this safe simulated environment.
        </p>

        <div class="sim-terminal-screen" id="networkTerminalScreen">
          <div class="text-muted small mb-2">CyberLab Virtual Network Terminal v2.4 (Simulated Environment)</div>
          <div class="text-secondary small mb-2">Available commands: <code>nmap 192.168.10.50</code>, <code>cat packet_capture.txt</code>, <code>help</code>, <code>clear</code></div>
          <div id="networkTerminalHistory"></div>
          <div class="d-flex align-items-center gap-1 mt-2">
            <span class="sim-terminal-prompt font-mono fw-bold">student@cyberlab:~$</span>
            <input type="text" id="networkTerminalInput" class="bg-transparent border-0 text-white font-mono flex-grow-1 p-0 outline-none" style="outline:none;" placeholder="Type command here..." onkeydown="handleNetworkTerminal(event)">
          </div>
        </div>
      </div>"""

new_net_markup = """    {% elif lab.slug == 'network-security-lab' %}
      <!-- 7. Network Security Fundamentals Simulation -->
      <div class="card-cyber p-3 p-md-4 mb-4">
        <div class="d-flex justify-content-between align-items-center mb-2 flex-wrap gap-2">
          <h3 class="h6 text-white fw-bold mb-0 d-flex align-items-center gap-2">
            <i class="bi bi-terminal text-cyan"></i> Simulated Network Terminal
          </h3>
          <span class="badge bg-danger bg-opacity-25 text-danger border border-danger small">
            <i class="bi bi-router me-1"></i> Network Reconnaissance Sandbox
          </span>
        </div>
        <p class="text-secondary small mb-3">
          Audit target gateway host <code class="text-cyan font-mono">192.168.10.50</code>. Scan for unencrypted protocols and inspect captured packet telemetry files.
        </p>

        <!-- Quick Command Toolbar -->
        <div class="p-2 px-3 rounded bg-surface border-cyber mb-3">
          <div class="d-flex align-items-center justify-content-between mb-2 flex-wrap gap-1">
            <span class="text-white small fw-bold" style="font-size:0.75rem;">
              <i class="bi bi-lightning-charge-fill text-warning me-1"></i> Quick Run Commands:
            </span>
            <span class="text-muted small" style="font-size:0.7rem;">Click to run command in terminal:</span>
          </div>
          <div class="d-flex gap-2 flex-wrap">
            <button type="button" class="btn btn-sm btn-cyber-primary py-1 px-2" style="font-size:0.75rem;" onclick="runNetworkCmd('nmap 192.168.10.50')">
              <i class="bi bi-search me-1"></i> <strong>Task 1:</strong> <code>nmap 192.168.10.50</code>
            </button>
            <button type="button" class="btn btn-sm btn-cyber-danger py-1 px-2" style="font-size:0.75rem;" onclick="runNetworkCmd('cat packet_capture.txt')">
              <i class="bi bi-file-earmark-binary me-1"></i> <strong>Task 2:</strong> <code>cat packet_capture.txt</code>
            </button>
            <button type="button" class="btn btn-sm btn-cyber-outline py-1 px-2" style="font-size:0.75rem;" onclick="runNetworkCmd('help')">
              <i class="bi bi-question-circle me-1"></i> <code>help</code>
            </button>
            <button type="button" class="btn btn-sm btn-cyber-ghost py-1 px-2" style="font-size:0.75rem;" onclick="runNetworkCmd('clear')">
              <i class="bi bi-trash me-1"></i> <code>clear</code>
            </button>
          </div>
        </div>

        <div class="sim-terminal-screen" id="networkTerminalScreen">
          <div class="text-muted small mb-2">CyberLab Virtual Network Terminal v2.4 (Simulated Environment)</div>
          <div class="text-secondary small mb-2">Available commands: <code>nmap 192.168.10.50</code>, <code>cat packet_capture.txt</code>, <code>help</code>, <code>clear</code></div>
          <div id="networkTerminalHistory"></div>
          <div class="d-flex align-items-center gap-1 mt-2">
            <span class="sim-terminal-prompt font-mono fw-bold">student@cyberlab:~$</span>
            <input type="text" id="networkTerminalInput" class="bg-transparent border-0 text-white font-mono flex-grow-1 p-0 outline-none" style="outline:none;" placeholder="Type command here..." onkeydown="handleNetworkTerminal(event)">
          </div>
        </div>
      </div>"""

if old_net_markup in content:
    content = content.replace(old_net_markup, new_net_markup)
    print("Replaced Network markup")
else:
    print("WARNING: old_net_markup not found directly")

# 6. UPGRADE LINUX TERMINAL MARKUP
old_linux_markup = """    {% elif lab.slug == 'linux-security-lab' %}
      <!-- 8. Linux Security Simulation -->
      <div class="card-cyber p-4 mb-4">
        <h3 class="h6 text-white fw-bold mb-3 d-flex align-items-center gap-2">
          <i class="bi bi-terminal text-cyan"></i> Simulated Linux Security Terminal
        </h3>
        <p class="text-secondary small mb-3">
          Assess file permissions and SUID binaries on this web server in a safe sandboxed environment.
        </p>

        <div class="sim-terminal-screen" id="linuxTerminalScreen">
          <div class="text-muted small mb-2">CyberLab Linux Audit Console (Ubuntu 24.04 LTS Simulated Sandbox)</div>
          <div class="text-secondary small mb-2">Available commands: <code>ls -la /var/www/html</code>, <code>find / -perm -4000</code>, <code>cat /var/www/html/config.php</code>, <code>whoami</code>, <code>help</code>, <code>clear</code></div>
          <div id="linuxTerminalHistory"></div>
          <div class="d-flex align-items-center gap-1 mt-2">
            <span class="sim-terminal-prompt font-mono fw-bold">auditor@sec-node:~$</span>
            <input type="text" id="linuxTerminalInput" class="bg-transparent border-0 text-white font-mono flex-grow-1 p-0 outline-none" style="outline:none;" placeholder="Type command here..." onkeydown="handleLinuxTerminal(event)">
          </div>
        </div>
      </div>"""

new_linux_markup = """    {% elif lab.slug == 'linux-security-lab' %}
      <!-- 8. Linux Security Simulation -->
      <div class="card-cyber p-3 p-md-4 mb-4">
        <div class="d-flex justify-content-between align-items-center mb-2 flex-wrap gap-2">
          <h3 class="h6 text-white fw-bold mb-0 d-flex align-items-center gap-2">
            <i class="bi bi-terminal text-cyan"></i> Simulated Linux Security Terminal
          </h3>
          <span class="badge bg-danger bg-opacity-25 text-danger border border-danger small">
            <i class="bi bi-shield-slash me-1"></i> Linux Privilege Escalation Sandbox
          </span>
        </div>
        <p class="text-secondary small mb-3">
          Assess file permissions, world-writable configuration files, and SUID binaries on this simulated Ubuntu 24.04 LTS server.
        </p>

        <!-- Quick Command Toolbar -->
        <div class="p-2 px-3 rounded bg-surface border-cyber mb-3">
          <div class="d-flex align-items-center justify-content-between mb-2 flex-wrap gap-1">
            <span class="text-white small fw-bold" style="font-size:0.75rem;">
              <i class="bi bi-lightning-charge-fill text-warning me-1"></i> Quick Audit Commands:
            </span>
            <span class="text-muted small" style="font-size:0.7rem;">Click to run command in terminal:</span>
          </div>
          <div class="d-flex gap-2 flex-wrap">
            <button type="button" class="btn btn-sm btn-cyber-primary py-1 px-2" style="font-size:0.75rem;" onclick="runLinuxCmd('ls -la /var/www/html')">
              <i class="bi bi-folder-check me-1"></i> <strong>Task 1:</strong> <code>ls -la /var/www/html</code>
            </button>
            <button type="button" class="btn btn-sm btn-cyber-danger py-1 px-2" style="font-size:0.75rem;" onclick="runLinuxCmd('find / -perm -4000')">
              <i class="bi bi-key-fill me-1"></i> <strong>Task 2:</strong> <code>find / -perm -4000</code>
            </button>
            <button type="button" class="btn btn-sm btn-cyber-outline py-1 px-2" style="font-size:0.75rem;" onclick="runLinuxCmd('cat /var/www/html/config.php')">
              <i class="bi bi-file-earmark-code me-1"></i> <code>cat config.php</code>
            </button>
            <button type="button" class="btn btn-sm btn-cyber-ghost py-1 px-2" style="font-size:0.75rem;" onclick="runLinuxCmd('whoami')">
              <i class="bi bi-person me-1"></i> <code>whoami</code>
            </button>
          </div>
        </div>

        <div class="sim-terminal-screen" id="linuxTerminalScreen">
          <div class="text-muted small mb-2">CyberLab Linux Audit Console (Ubuntu 24.04 LTS Simulated Sandbox)</div>
          <div class="text-secondary small mb-2">Available commands: <code>ls -la /var/www/html</code>, <code>find / -perm -4000</code>, <code>cat /var/www/html/config.php</code>, <code>whoami</code>, <code>help</code>, <code>clear</code></div>
          <div id="linuxTerminalHistory"></div>
          <div class="d-flex align-items-center gap-1 mt-2">
            <span class="sim-terminal-prompt font-mono fw-bold">auditor@sec-node:~$</span>
            <input type="text" id="linuxTerminalInput" class="bg-transparent border-0 text-white font-mono flex-grow-1 p-0 outline-none" style="outline:none;" placeholder="Type command here..." onkeydown="handleLinuxTerminal(event)">
          </div>
        </div>
      </div>"""

if old_linux_markup in content:
    content = content.replace(old_linux_markup, new_linux_markup)
    print("Replaced Linux markup")
else:
    print("WARNING: old_linux_markup not found directly")

with open('frontend/templates/labs/lab_workspace.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Saved updated markup in lab_workspace.html")

