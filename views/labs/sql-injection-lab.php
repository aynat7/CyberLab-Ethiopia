<?php if (!defined('CYBERLAB')) die('Direct access not permitted'); ?>
<!-- SQL Injection Lab -->
<div class="card-cyber p-4 mb-4">
  <h4>🗄️ SQL Injection Awareness Lab</h4>
  <p class="text-secondary small">This lab uses a completely fictional in-memory dataset. No real database queries are executed. Learn to recognize injection patterns and see why parameterized queries are essential.</p>
  <div class="lab-tabs mb-3">
    <ul class="nav nav-pills gap-2 mb-3">
      <li class="nav-item"><button class="nav-link active" onclick="switchTab('unsafe')">❌ Unsafe Query</button></li>
      <li class="nav-item"><button class="nav-link" onclick="switchTab('safe')">✅ Safe Query</button></li>
    </ul>
  </div>
  <div class="mb-3">
    <label class="form-label small text-muted">Enter username to search:</label>
    <input type="text" id="sql-input" class="form-control form-control-cyber" placeholder="Try: alice_eth or ' OR 1=1 --">
  </div>
  <div class="d-flex gap-2">
    <button id="sql-unsafe-submit" class="btn btn-cyber-danger">Run Unsafe Query</button>
    <button id="sql-safe-submit" class="btn btn-cyber-primary">Run Safe Query</button>
  </div>
  <div id="sql-result" class="mt-3"></div>
</div>
<div class="card-cyber p-4">
  <h5 class="mb-3">💡 Secure Coding Fix</h5>
  <div class="terminal"><div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span></div>
  <div class="terminal-body"><code class="text-danger">// ❌ VULNERABLE (never do this)
$q = "SELECT * FROM users WHERE name = '" . $_GET['name'] . "'";</code>
<br><code class="text-success mt-2 d-block">// ✅ SAFE - Parameterized query
$stmt = $pdo->prepare("SELECT * FROM users WHERE name = ?");
$stmt->execute([$_GET['name']]);</code></div></div>
</div>
<script>function switchTab(t){document.getElementById('sql-unsafe-submit').style.display=t==='unsafe'?'':'none';document.getElementById('sql-safe-submit').style.display=t==='safe'?'':'none';}</script>
