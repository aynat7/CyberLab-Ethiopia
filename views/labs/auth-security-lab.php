<?php if (!defined('CYBERLAB')) die('Direct access not permitted'); ?>
<!-- Authentication Security Lab -->
<div class="card-cyber p-4 mb-4">
  <h4>🔐 Authentication Security Lab</h4>
  <p class="text-secondary small">
    This lab demonstrates common authentication weaknesses using a fictional, browser-only simulation.
    No real credentials or real sessions are involved at any point.
  </p>

  <!-- Tab Navigation -->
  <ul class="nav nav-pills gap-2 mb-4" id="auth-lab-tabs">
    <li class="nav-item"><button class="nav-link active" onclick="authLabTab('hashing')">🔒 Password Storage</button></li>
    <li class="nav-item"><button class="nav-link" onclick="authLabTab('session')">🍪 Session Attacks</button></li>
    <li class="nav-item"><button class="nav-link" onclick="authLabTab('bruteforce')">🔨 Brute Force</button></li>
  </ul>

  <!-- Panel: Password Hashing -->
  <div id="auth-panel-hashing">
    <p class="small text-muted mb-3">See how plaintext passwords, weak hashes (MD5), and bcrypt differ in resistance to cracking.</p>
    <div class="mb-3">
      <label class="form-label small">Enter a fictional password to analyse:</label>
      <div class="input-group">
        <input type="text" id="auth-pw-input" class="form-control form-control-cyber" placeholder="e.g. password123 or MyS3cur3P@ss!">
        <button class="btn btn-cyber-primary" onclick="AuthLab.analyseStorage()">Analyse Storage</button>
      </div>
    </div>
    <div id="auth-storage-result"></div>
    <div class="mt-3 card-cyber p-3">
      <h6 class="text-cyan small text-uppercase mb-2" style="letter-spacing:0.8px">💡 Key Takeaway</h6>
      <p class="small text-secondary mb-0">
        Always use <code>password_hash($pw, PASSWORD_BCRYPT)</code> (cost ≥ 12) for password storage.
        MD5/SHA1 are broken for passwords — rainbow tables crack them instantly.
        Never store passwords in plaintext — one DB breach exposes every account.
      </p>
    </div>
  </div>

  <!-- Panel: Session Attacks -->
  <div id="auth-panel-session" style="display:none">
    <p class="small text-muted mb-3">Understand session fixation, hijacking, and how secure session configuration prevents them.</p>
    <div class="d-flex gap-2 flex-wrap mb-3">
      <button class="btn btn-cyber-danger btn-sm" onclick="AuthLab.simulateSessionFixation()">Simulate Fixation</button>
      <button class="btn btn-cyber-primary btn-sm" onclick="AuthLab.simulateSecureSession()">Show Secure Config</button>
    </div>
    <div id="auth-session-result"></div>
  </div>

  <!-- Panel: Brute Force -->
  <div id="auth-panel-bruteforce" style="display:none">
    <p class="small text-muted mb-3">See how an attacker attempts to guess a fictional account password and how rate limiting stops them.</p>
    <div class="mb-3">
      <label class="form-label small">Fictional target account: <code>alice@fictional.lab</code></label>
      <div class="d-flex gap-2 flex-wrap">
        <button class="btn btn-cyber-danger btn-sm" onclick="AuthLab.startBruteForce(false)">Run Without Rate Limit</button>
        <button class="btn btn-cyber-primary btn-sm" onclick="AuthLab.startBruteForce(true)">Run With Rate Limit</button>
        <button class="btn btn-cyber-outline btn-sm" onclick="AuthLab.resetBruteForce()">Reset</button>
      </div>
    </div>
    <div id="auth-brute-result"></div>
  </div>
</div>

<!-- Secure Coding Fixes -->
<div class="card-cyber p-4">
  <h5 class="mb-3">💡 Secure Authentication Checklist</h5>
  <div class="terminal">
    <div class="terminal-header">
      <span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span>
      <span class="ms-2 small">PHP Secure Authentication Code</span>
    </div>
    <div class="terminal-body">
      <code class="text-success">// ✅ 1. Password hashing at registration
$hash = password_hash($password, PASSWORD_BCRYPT, ['cost' => 12]);

// ✅ 2. Password verification at login
if (!password_verify($inputPassword, $storedHash)) {
    // Wrong password — do NOT reveal whether email or password is wrong
    $error = "Invalid credentials.";
}

// ✅ 3. Regenerate session ID after login (prevents fixation)
session_regenerate_id(true);
$_SESSION['user_id'] = $userId;

// ✅ 4. Secure cookie settings (in php.ini or at runtime)
ini_set('session.cookie_httponly', 1);   // No JS access
ini_set('session.cookie_secure', 1);     // HTTPS only
ini_set('session.cookie_samesite', 'Strict'); // CSRF protection

// ✅ 5. Rate limiting login attempts
$attempts = getLoginAttempts($ip, $email);  // from DB
if ($attempts >= 5) {
    // Lock out for 15 minutes
    die("Too many login attempts. Try again later.");
}</code>
    </div>
  </div>
</div>

<script>
function authLabTab(name) {
  ['hashing','session','bruteforce'].forEach(p => {
    document.getElementById('auth-panel-' + p).style.display = p === name ? '' : 'none';
  });
  document.querySelectorAll('#auth-lab-tabs .nav-link').forEach((btn, i) => {
    btn.classList.toggle('active', ['hashing','session','bruteforce'][i] === name);
  });
}
</script>
