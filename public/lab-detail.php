<?php
require_once __DIR__ . '/../app/bootstrap.php';

$slug = $_GET['slug'] ?? '';
if (!$slug) { header('Location: ' . APP_URL . '/labs.php'); exit; }

$labModel = new Lab();
$lab = $labModel->getBySlug($slug);
if (!$lab) { http_response_code(404); die('Lab not found.'); }

// Record attempt and handle completion via AJAX
if ($_SERVER['REQUEST_METHOD'] === 'POST' && Auth::isLoggedIn()) {
    CSRF::validateRequest();
    if (isset($_POST['complete_lab'])) {
        $labModel->markComplete(Auth::userId(), (int)$lab['id'], 100);
        if (isset($_SERVER['HTTP_X_REQUESTED_WITH'])) {
            header('Content-Type: application/json');
            echo json_encode(['success' => true]);
            exit;
        }
    }
}

$labProgress = Auth::isLoggedIn() ? $labModel->getProgress(Auth::userId(), (int)$lab['id']) : null;
$isDone = $labProgress && (bool)$labProgress['completed'];

$pageTitle = $lab['title'];
$extraHead = '<link rel="stylesheet" href="' . APP_URL . '/assets/css/style.css">';
include APP_ROOT . '/views/layouts/header.php';

// Lab-specific views
$labViewFile = APP_ROOT . '/views/labs/' . $lab['slug'] . '.php';
?>
<div class="container py-5">
  <nav aria-label="breadcrumb" class="breadcrumb-cyber mb-4">
    <ol class="breadcrumb">
      <li class="breadcrumb-item"><a href="<?= APP_URL ?>/labs.php">Labs</a></li>
      <li class="breadcrumb-item active"><?= htmlspecialchars($lab['title']) ?></li>
    </ol>
  </nav>

  <div class="row g-5">
    <div class="col-lg-8">
      <div class="d-flex align-items-center gap-3 mb-3">
        <span class="badge-cyber badge-<?= $lab['difficulty'] ?>"><?= ucfirst($lab['difficulty']) ?></span>
        <span class="badge bg-dark border border-secondary small"><?= htmlspecialchars($lab['lab_type']) ?></span>
        <?php if ($isDone): ?><span class="badge-cyber badge-beginner">✓ Completed</span><?php endif; ?>
      </div>
      <h1 style="font-size:1.8rem;margin-bottom:0.75rem"><?= htmlspecialchars($lab['title']) ?></h1>
      <p class="text-secondary mb-4"><?= htmlspecialchars($lab['description']) ?></p>

      <?php if (!empty($lab['objectives'])): ?>
      <div class="card-cyber p-3 mb-4">
        <h5 class="mb-2 small text-cyan text-uppercase" style="letter-spacing:0.8px">🎯 Learning Objectives</h5>
        <?php foreach (explode(';', $lab['objectives']) as $obj): ?>
        <div class="small text-secondary mb-1"><i class="bi bi-check2-circle me-2 text-cyan"></i><?= htmlspecialchars(trim($obj)) ?></div>
        <?php endforeach; ?>
      </div>
      <?php endif; ?>

      <!-- Lab interactive content -->
      <?php if (file_exists($labViewFile)): include $labViewFile;
      else: ?>
      <!-- Generic lab placeholder if no specific view exists -->
      <div class="card-cyber p-5 text-center">
        <div style="font-size:3rem;margin-bottom:1rem">🔬</div>
        <h4><?= htmlspecialchars($lab['title']) ?></h4>
        <p class="text-muted">This lab's interactive content is loaded from the JavaScript simulation engine.</p>
        <div id="headers-display" class="text-start mt-3"></div>
      </div>
      <?php endif; ?>

      <!-- Complete button -->
      <?php if (Auth::isLoggedIn() && !$isDone): ?>
      <div class="mt-4">
        <form method="POST" id="complete-lab-form">
          <?= CSRF::inputField() ?>
          <input type="hidden" name="complete_lab" value="1">
          <button type="submit" class="btn btn-cyber-primary">
            <i class="bi bi-check-circle me-2"></i>Mark Lab as Complete
          </button>
        </form>
      </div>
      <?php elseif (!Auth::isLoggedIn()): ?>
      <div class="alert-cyber-info mt-4"><a href="<?= APP_URL ?>/login.php">Log in</a> or <a href="<?= APP_URL ?>/register.php">register</a> to track your lab progress.</div>
      <?php endif; ?>
    </div>

    <div class="col-lg-4">
      <div class="card-cyber p-4" style="position:sticky;top:80px">
        <h5 class="mb-3">Lab Info</h5>
        <div class="mb-2 small"><span class="text-muted">Type:</span> <span class="ms-2"><?= ucfirst(htmlspecialchars($lab['lab_type'])) ?></span></div>
        <div class="mb-2 small"><span class="text-muted">Difficulty:</span> <span class="ms-2 badge-cyber badge-<?= $lab['difficulty'] ?>"><?= ucfirst($lab['difficulty']) ?></span></div>
        <?php if ($labProgress): ?>
        <div class="mb-2 small"><span class="text-muted">Attempts:</span> <span class="ms-2"><?= (int)$labProgress['attempts'] ?></span></div>
        <?php if ($isDone): ?><div class="mb-2 small"><span class="text-muted">Score:</span> <span class="ms-2 text-success"><?= (int)$labProgress['score'] ?>%</span></div><?php endif; ?>
        <?php endif; ?>
        <hr style="border-color:var(--border-color)">
        <div class="alert-cyber-info small">
          <strong>⚠️ Safety Notice:</strong> This lab uses fictional data and safe browser-only simulation. No real systems are tested.
        </div>
        <a href="<?= APP_URL ?>/labs.php" class="btn btn-cyber-outline w-100 mt-3 btn-sm">← All Labs</a>
      </div>
    </div>
  </div>
</div>
<?php
$extraScripts = '<script src="' . APP_URL . '/assets/js/labs.js"></script>
<script>
document.getElementById("complete-lab-form")?.addEventListener("submit", async function(e) {
  e.preventDefault();
  const fd = new FormData(this);
  try {
    const r = await fetch("", { method:"POST", body:fd, headers:{"X-Requested-With":"XMLHttpRequest"} });
    const d = await r.json();
    if (d.success) location.reload();
  } catch(err) { this.submit(); }
});
</script>';
include APP_ROOT . '/views/layouts/footer.php'; ?>
