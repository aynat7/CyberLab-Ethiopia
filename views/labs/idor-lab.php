<?php if (!defined('CYBERLAB')) die('Direct access not permitted'); ?>
<!-- IDOR Lab -->
<div class="card-cyber p-4 mb-4">
  <h4>🔓 IDOR Awareness Lab</h4>
  <p class="text-secondary small">You are logged in as fictional user <strong class="text-cyan">Alice Tesfaye (ID: 1001)</strong>. Try accessing different profile IDs to see how IDOR works and how server-side authorization prevents it.</p>
  <div class="mb-3">
    <label class="form-label small text-muted">Enter a profile ID to access:</label>
    <input type="number" id="idor-user-id" class="form-control form-control-cyber" value="1001" min="1001" max="1003">
    <div class="text-muted small mt-1">Try IDs: 1001 (yours), 1002, 1003 (others)</div>
  </div>
  <div class="d-flex gap-2">
    <button id="idor-unsafe-submit" class="btn btn-cyber-danger">❌ Unsafe (No Auth Check)</button>
    <button id="idor-safe-submit" class="btn btn-cyber-primary">✅ Safe (Server-Side Check)</button>
  </div>
  <div id="idor-result" class="mt-3"></div>
</div>
<div class="card-cyber p-4">
  <h5 class="mb-3">💡 Secure Authorization Fix</h5>
  <div class="terminal"><div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span></div>
  <div class="terminal-body"><code class="text-danger">// ❌ IDOR-vulnerable: no ownership check
$profile = $db->query("SELECT * FROM profiles WHERE id=" . $_GET['id']);</code>
<br><code class="text-success mt-2 d-block">// ✅ Always verify ownership server-side
if ($requestedId !== $currentUserId) {
    http_response_code(403); die('Access denied');
}
$stmt = $pdo->prepare("SELECT * FROM profiles WHERE id = ? AND user_id = ?");
$stmt->execute([$requestedId, $currentUserId]);</code></div></div>
</div>
