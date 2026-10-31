<?php if (!defined('CYBERLAB')) die('Direct access not permitted'); ?>
<!-- Password Lab -->
<div class="card-cyber p-4 mb-4">
  <h4>🔑 Password Strength Analyzer</h4>
  <p class="text-secondary small">Test password strength in real-time. Learn what makes passwords weak or strong, and see how common passwords are instantly recognized.</p>
  <div class="mb-3">
    <label class="form-label small text-muted">Enter a password to analyze:</label>
    <input type="text" id="password-check-input" class="form-control form-control-cyber" placeholder="Type any password to check strength...">
  </div>
  <div id="password-strength-result" class="mt-3"></div>
</div>
<div class="card-cyber p-4">
  <h5 class="mb-3">💡 Secure Password Storage</h5>
  <div class="terminal"><div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span></div>
  <div class="terminal-body"><code class="text-danger">// ❌ Never store plaintext passwords
$db->query("INSERT INTO users SET password='$pass'");</code>
<br><code class="text-success mt-2 d-block">// ✅ Always use bcrypt
$hash = password_hash($password, PASSWORD_BCRYPT, ['cost' => 12]);
// Verify: password_verify($input, $hash)</code></div></div>
</div>
