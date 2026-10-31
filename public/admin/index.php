<?php
require_once __DIR__ . '/../../app/bootstrap.php';
Auth::requireAdmin();

$userModel = new User();
$courseModel = new Course();
$labModel = new Lab();
$quizModel = new Quiz();
$fbModel = new Feedback();

$totalStudents = $userModel->getTotalCount();
$totalCourses = $courseModel->getTotalPublished();
$totalLabs = $labModel->getTotalCount();
$quizStats = $quizModel->getStats();
$unreadFeedback = $fbModel->getUnreadCount();
$allUsers = $userModel->getAll();

$pageTitle = 'Admin Dashboard';
include APP_ROOT . '/views/layouts/header.php';
?>
<div style="min-height:100vh">
<div class="container-fluid py-4" style="max-width:1400px">
  <div class="d-flex justify-content-between align-items-center mb-4 flex-wrap gap-3">
    <div>
      <h1 style="font-size:1.7rem">⚙️ Admin Dashboard</h1>
      <p class="text-secondary mb-0">Platform management — <?= date('l, F j, Y') ?></p>
    </div>
    <div class="d-flex gap-2">
      <a href="<?= APP_URL ?>/admin/courses.php" class="btn btn-cyber-primary btn-sm">+ New Course</a>
      <a href="<?= APP_URL ?>/index.php" class="btn btn-cyber-outline btn-sm">View Site</a>
      <a href="<?= APP_URL ?>/logout.php" class="btn btn-cyber-danger btn-sm">Logout</a>
    </div>
  </div>

  <!-- Stats -->
  <div class="row g-3 mb-4">
    <?php $cards = [
      ['🎓','Students',$totalStudents,'var(--accent-cyan)'],
      ['📚','Courses',$totalCourses,'var(--accent-blue)'],
      ['🔬','Labs',$totalLabs,'var(--accent-green)'],
      ['📝','Quiz Attempts',$quizStats['total_attempts'],'var(--accent-orange)'],
      ['✅','Quizzes Passed',$quizStats['passed'],'#a855f7'],
      ['💬','Unread Feedback',$unreadFeedback,'var(--accent-red)'],
    ]; foreach($cards as $c): ?>
    <div class="col-6 col-xl-2">
      <div class="card-stat" style="border-top:3px solid <?= $c[3] ?>">
        <div class="stat-icon"><?= $c[0] ?></div>
        <div class="stat-number" style="color:<?= $c[3] ?>" data-counter="<?= is_numeric($c[2]) ? $c[2] : 0 ?>"><?= htmlspecialchars((string)$c[2]) ?></div>
        <div class="stat-label"><?= $c[1] ?></div>
      </div>
    </div>
    <?php endforeach; ?>
  </div>

  <!-- Admin nav tabs -->
  <?php $unreadFeedbackCount = $unreadFeedback; include APP_ROOT . '/views/admin/nav.php'; ?>

  <!-- Recent Users -->
  <div class="card-cyber p-4 mb-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
      <h3 class="h5 mb-0">Recent Users</h3>
      <a href="<?= APP_URL ?>/admin/users.php" class="btn btn-cyber-outline btn-sm">Manage All</a>
    </div>
    <div class="table-responsive">
      <table class="admin-table">
        <thead><tr><th>Name</th><th>Email</th><th>Role</th><th>University</th><th>Joined</th><th>Last Login</th><th>Status</th></tr></thead>
        <tbody>
        <?php foreach (array_slice($allUsers, 0, 8) as $u): ?>
        <tr>
          <td class="fw-bold"><?= htmlspecialchars($u['full_name']) ?></td>
          <td><?= htmlspecialchars($u['email']) ?></td>
          <td><span class="badge-cyber badge-role-<?= $u['role'] ?>"><?= $u['role'] ?></span></td>
          <td class="text-muted small"><?= htmlspecialchars($u['university'] ?? '—') ?></td>
          <td class="small text-muted"><?= date('M j Y', strtotime($u['created_at'])) ?></td>
          <td class="small text-muted"><?= $u['last_login'] ? date('M j', strtotime($u['last_login'])) : '—' ?></td>
          <td><span class="badge-cyber badge-status-<?= $u['is_active'] ? 'active' : 'inactive' ?>"><?= $u['is_active'] ? 'Active' : 'Inactive' ?></span></td>
        </tr>
        <?php endforeach; ?>
        </tbody>
      </table>
    </div>
  </div>
</div>
</div>
<?php include APP_ROOT . '/views/layouts/footer.php'; ?>
