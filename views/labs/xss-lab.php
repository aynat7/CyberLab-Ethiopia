<?php if (!defined('CYBERLAB')) die('Direct access not permitted'); ?>
<!-- XSS Lab -->
<div class="card-cyber p-4 mb-4">
  <h4>⚡ XSS Awareness Lab</h4>
  <p class="text-secondary small">Enter text below to see how unsafe rendering vs. htmlspecialchars() handles XSS payloads. Output is shown as escaped text only — no scripts execute in this tool.</p>
  <div class="mb-3">
    <label class="form-label small text-muted">Enter user input to test:</label>
    <input type="text" id="xss-input" class="form-control form-control-cyber" placeholder='Try: <script>alert("xss")</script> or Hello World'>
  </div>
  <button id="xss-submit" class="btn btn-cyber-primary">Analyze Input</button>
  <div id="xss-result" class="mt-3"></div>
</div>
<div class="card-cyber p-4">
  <h5 class="mb-3">💡 Prevention Rule</h5>
  <div class="terminal"><div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span></div>
  <div class="terminal-body"><code class="text-danger">// ❌ Unsafe - never echo raw user input
echo $_GET['name'];</code>
<br><code class="text-success mt-2 d-block">// ✅ Always encode output
echo htmlspecialchars($_GET['name'], ENT_QUOTES, 'UTF-8');</code></div></div>
</div>
