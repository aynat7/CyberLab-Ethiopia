<?php
require_once __DIR__ . '/../../app/bootstrap.php';
Auth::requireAdmin();
$fbModel = new Feedback();
$msg = '';
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    CSRF::validateRequest();
    $action = $_POST['action'] ?? '';
    if ($action === 'mark_read') { $fbModel->markRead((int)($_POST['feedback_id'] ?? 0)); $msg = 'success:Marked as read.'; }
}
$allFeedback = $fbModel->getAll();
$pageTitle = 'Admin – Feedback';
include APP_ROOT . '/views/layouts/header.php';
?>
<div class="container-fluid py-4" style="max-width:1100px">
  <div class="d-flex justify-content-between align-items-center mb-4">
    <h1 style="font-size:1.6rem">💬 Feedback Management</h1>
  </div>
  <?php include APP_ROOT . '/views/admin/nav.php'; ?>
  <?php if ($msg): list($t,$m) = explode(':',$msg,2); ?><div class="alert-cyber-<?= $t === 'success' ? 'success' : 'error' ?> mb-3"><?= htmlspecialchars($m) ?></div><?php endif; ?>
  <?php if (empty($allFeedback)): ?>
  <div class="empty-state"><div class="empty-icon">💬</div><p>No feedback yet.</p></div>
  <?php else: ?>
  <?php foreach ($allFeedback as $fb): ?>
  <div class="card-cyber p-4 mb-3 <?= !$fb['is_read'] ? 'border-glow' : '' ?>" style="<?= !$fb['is_read'] ? 'border-color:var(--border-glow)' : '' ?>">
    <div class="d-flex justify-content-between align-items-start flex-wrap gap-2 mb-2">
      <div>
        <strong><?= htmlspecialchars($fb['name']) ?></strong>
        <span class="text-muted small ms-2"><?= htmlspecialchars($fb['email']) ?></span>
        <?php if (!$fb['is_read']): ?><span class="badge bg-danger ms-2 small">New</span><?php endif; ?>
      </div>
      <div class="d-flex gap-2 align-items-center">
        <span class="text-muted small"><?= date('M j Y H:i', strtotime($fb['created_at'])) ?></span>
        <?php if (!$fb['is_read']): ?>
        <form method="POST" style="display:inline">
          <?= CSRF::inputField() ?>
          <input type="hidden" name="action" value="mark_read">
          <input type="hidden" name="feedback_id" value="<?= (int)$fb['id'] ?>">
          <button type="submit" class="btn btn-sm btn-cyber-outline">Mark Read</button>
        </form>
        <?php endif; ?>
      </div>
    </div>
    <div class="fw-bold small text-cyan mb-1"><?= htmlspecialchars($fb['subject']) ?></div>
    <p class="text-secondary small mb-0"><?= nl2br(htmlspecialchars($fb['message'])) ?></p>
  </div>
  <?php endforeach; ?>
  <?php endif; ?>
</div>
<?php include APP_ROOT . '/views/layouts/footer.php'; ?>
