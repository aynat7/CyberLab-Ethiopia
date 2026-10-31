<?php if (!defined('CYBERLAB')) die('Direct access not permitted'); ?>
<!-- HTTP Headers Lab -->
<div class="card-cyber p-4 mb-4">
  <h4>🌐 HTTP Security Headers</h4>
  <p class="text-secondary small">These response headers protect web applications from common attacks. Every web server should send them.</p>
  <div id="headers-display"></div>
</div>
<div class="card-cyber p-4">
  <h5 class="mb-3">💡 Adding Headers in PHP</h5>
  <div class="terminal"><div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span></div>
  <div class="terminal-body"><code class="text-success">header("Content-Security-Policy: default-src 'self'");
header("X-Content-Type-Options: nosniff");
header("X-Frame-Options: DENY");
header("Strict-Transport-Security: max-age=31536000; includeSubDomains");
header("Referrer-Policy: no-referrer-when-downgrade");</code></div></div>
</div>
