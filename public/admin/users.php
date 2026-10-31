<?php
require_once __DIR__ . '/../../app/bootstrap.php';
Auth::requireAdmin();

$userModel = new User();
$msg = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    CSRF::validateRequest();
    $action = $_POST['action'] ?? '';
    $userId = (int)($_POST['user_id'] ?? 0);
    if ($userId === Auth::userId()) { $msg = 'error:Cannot modify your own account.'; }
    elseif ($action === 'toggle_role' && $userId) {
        $u = $userModel->findById($userId);
        if ($u) { $userModel->updateRole($userId, $u['role'] === 'admin' ? 'student' : 'admin'); $msg = 'success:Role updated.'; }
    } elseif ($action === 'toggle_active' && $userId) {
        $u = $userModel->findById($userId);
        if ($u) { $userModel->setActive($userId, $u['is_active'] ? 0 : 1); $msg = 'success:Status updated.'; }
    }
}

$allUsers = $userModel->getAll();
$pageTitle = 'Admin – Users';
include APP_ROOT . '/views/layouts/header.php';
?>
<div class="container-fluid py-4" style="max-width:1300px">
  <div class="d-flex justify-content-between align-items-center mb-4 flex-wrap gap-2">
    <h1 style="font-size:1.6rem">👥 User Management</h1>
  </div>

  <?php include APP_ROOT . '/views/admin/nav.php'; ?>

  <?php if ($msg): list($type,$text) = explode(':',$msg,2); ?>
  <div class="alert-cyber-<?= $type === 'success' ? 'success' : 'error' ?> mb-3"><?= htmlspecialchars($text) ?></div>
  <?php endif; ?>

  <div class="card-cyber p-4">
    <div class="table-responsive">
      <table class="admin-table">
        <thead><tr><th>ID</th><th>Name</th><th>Email</th><th>Role</th><th>University</th><th>Joined</th><th>Actions</th></tr></thead>
        <tbody>
        <?php foreach ($allUsers as $u): ?>
        <tr>
          <td class="text-muted small"><?= $u['id'] ?></td>
          <td class="fw-bold"><?= htmlspecialchars($u['full_name']) ?></td>
          <td class="small"><?= htmlspecialchars($u['email']) ?></td>
          <td><span class="badge-cyber badge-role-<?= $u['role'] ?>"><?= $u['role'] ?></span></td>
          <td class="small text-muted"><?= htmlspecialchars($u['university'] ?? '—') ?></td>
          <td class="small text-muted"><?= date('M j Y', strtotime($u['created_at'])) ?></td>
          <td>
            <?php if ((int)$u['id'] !== Auth::userId()): ?>
            <form method="POST" style="display:inline">
              <?= CSRF::inputField() ?>
              <input type="hidden" name="user_id" value="<?= (int)$u['id'] ?>">
              <input type="hidden" name="action" value="toggle_role">
              <button type="submit" class="btn btn-sm btn-cyber-outline" title="Toggle role">
                <?= $u['role'] === 'admin' ? '→ Student' : '→ Admin' ?>
              </button>
            </form>
            <form method="POST" style="display:inline;margin-left:4px">
              <?= CSRF::inputField() ?>
              <input type="hidden" name="user_id" value="<?= (int)$u['id'] ?>">
              <input type="hidden" name="action" value="toggle_active">
              <button type="submit" class="btn btn-sm btn-cyber-danger" title="Toggle active">
                <?= $u['is_active'] ? 'Deactivate' : 'Activate' ?>
              </button>
            </form>
            <?php else: ?><span class="text-muted small">(You)</span><?php endif; ?>
          </td>
        </tr>
        <?php endforeach; ?>
        </tbody>
      </table>
    </div>
  </div>
</div>
<?php include APP_ROOT . '/views/layouts/footer.php'; ?>
