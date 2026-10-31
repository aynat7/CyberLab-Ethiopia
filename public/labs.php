<?php
require_once __DIR__ . '/../app/bootstrap.php';
$pageTitle = 'Interactive Security Labs';

$labModel = new Lab();
$allLabs = $labModel->getAll(true);
$labProgressMap = [];
if (Auth::isLoggedIn()) {
    $progList = $labModel->getUserLabProgress(Auth::userId());
    $labProgressMap = array_column($progList, null, 'lab_id');
}

$labIcons = [
    'sql-injection-lab'  => ['🗄️', 'SQL Injection Awareness'],
    'xss-lab'            => ['⚡', 'XSS Demonstration'],
    'auth-security-lab'  => ['🔐', 'Authentication Security'],
    'idor-lab'           => ['🔓', 'IDOR Prevention'],
    'http-headers-lab'   => ['🌐', 'HTTP Security Headers'],
    'password-lab'       => ['🔑', 'Password Security'],
];

include APP_ROOT . '/views/layouts/header.php';
?>
<div class="container py-5">
  <div class="page-header">
    <div class="hero-badge mb-3">🔬 Safe Simulation Environment</div>
    <h1 class="section-title">Interactive Cybersecurity Labs</h1>
    <p class="text-secondary" style="max-width:600px">Experience real vulnerabilities in a completely safe, sandboxed environment. All simulations use fictional data — no real systems are ever affected.</p>
  </div>

  <div class="row g-4 mt-2">
    <?php foreach ($allLabs as $lab):
      $lp = $labProgressMap[$lab['id']] ?? null;
      $isDone = $lp && (bool)$lp['completed'];
      $icon = $labIcons[$lab['slug']] ?? ['🔬', 'Lab'];
    ?>
    <div class="col-md-6 col-lg-4">
      <div class="card-cyber lab-card h-100">
        <div class="p-4 flex-grow-1">
          <div class="d-flex justify-content-between align-items-start mb-3">
            <span style="font-size:2.2rem"><?= $icon[0] ?></span>
            <div class="d-flex gap-2 align-items-center">
              <span class="badge-cyber badge-<?= $lab['difficulty'] ?>"><?= ucfirst($lab['difficulty']) ?></span>
              <?php if ($isDone): ?><span class="badge-cyber badge-beginner small">✓ Done</span><?php endif; ?>
            </div>
          </div>
          <h5 class="mb-2"><?= htmlspecialchars($lab['title']) ?></h5>
          <p class="text-secondary small"><?= htmlspecialchars(mb_substr($lab['description'], 0, 130)) ?>...</p>
          <?php if (!empty($lab['objectives'])): ?>
          <div class="mt-3">
            <div class="small fw-bold text-muted mb-1">Learning Objectives:</div>
            <?php foreach (explode(';', $lab['objectives']) as $obj): ?>
            <div class="small text-muted"><i class="bi bi-check2 me-1 text-cyan"></i><?= htmlspecialchars(trim($obj)) ?></div>
            <?php endforeach; ?>
          </div>
          <?php endif; ?>
          <?php if ($lp && $lp['attempts'] > 0): ?>
          <div class="mt-3 small text-muted">Attempts: <?= (int)$lp['attempts'] ?><?php if ($isDone): ?> | Score: <?= (int)$lp['score'] ?>%<?php endif; ?></div>
          <?php endif; ?>
        </div>
        <div class="p-3 pt-0">
          <a href="<?= APP_URL ?>/lab-detail.php?slug=<?= urlencode($lab['slug']) ?>" class="btn btn-cyber-primary w-100">
            <?= $isDone ? '🔄 Redo Lab' : '🚀 Start Lab' ?>
          </a>
        </div>
      </div>
    </div>
    <?php endforeach; ?>
  </div>

  <!-- Safety notice -->
  <div class="card-cyber p-4 mt-5">
    <div class="row align-items-center g-3">
      <div class="col-auto"><span style="font-size:2rem">🛡️</span></div>
      <div class="col">
        <h5 class="mb-1">Safe Learning Environment</h5>
        <p class="text-muted mb-0 small">All CyberLab Ethiopia labs run entirely in your browser using isolated JavaScript simulations and fictional data. No real databases are queried, no real servers are probed. These labs are designed purely for educational awareness of common security vulnerabilities.</p>
      </div>
    </div>
  </div>
</div>
<?php include APP_ROOT . '/views/layouts/footer.php'; ?>
