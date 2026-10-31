<?php
require_once __DIR__ . '/../app/bootstrap.php';
Auth::requireLogin();
if (Auth::isAdmin()) { header('Location: ' . APP_URL . '/admin/'); exit; }

$userId = Auth::userId();
$userModel = new User();
$user = $userModel->findById($userId);
$stats = $userModel->getDashboardStats($userId);
$achievements = $userModel->getAchievements($userId);

$courseModel = new Course();
$enrolledCourses = $courseModel->getEnrolledCourses($userId);
$availableCourses = $courseModel->getAll(true);
$enrolled_ids = array_column($enrolledCourses, 'course_id');

$lessonModel = new Lesson();
$recentLessons = $lessonModel->getRecent($userId, 5);

$labModel = new Lab();
$allLabs = $labModel->getAll();
$labProgressList = $labModel->getUserLabProgress($userId);
$labProgressMap = array_column($labProgressList, null, 'lab_id');

$pageTitle = 'My Dashboard';
include APP_ROOT . '/views/layouts/header.php';
?>
<!-- Sidebar overlay for mobile -->
<div id="sidebar-overlay" class="sidebar-overlay"></div>

<!-- Sidebar -->
<nav id="sidebar" class="sidebar">
  <div class="sidebar-brand">🛡️ CyberLab</div>
  <div class="sidebar-nav">
    <div class="sidebar-section-label">Main</div>
    <div class="sidebar-item active"><a href="<?= APP_URL ?>/dashboard.php"><span class="sidebar-icon">📊</span> Dashboard</a></div>
    <div class="sidebar-item"><a href="<?= APP_URL ?>/courses.php"><span class="sidebar-icon">📚</span> All Courses</a></div>
    <div class="sidebar-item"><a href="<?= APP_URL ?>/labs.php"><span class="sidebar-icon">🔬</span> Labs</a></div>
    <div class="sidebar-section-label">My Learning</div>
    <div class="sidebar-item"><a href="#enrolled"><span class="sidebar-icon">🎯</span> Enrolled</a></div>
    <div class="sidebar-item"><a href="#achievements"><span class="sidebar-icon">🏆</span> Achievements</a></div>
    <div class="sidebar-section-label">Account</div>
    <div class="sidebar-item"><a href="<?= APP_URL ?>/logout.php"><span class="sidebar-icon">🚪</span> Logout</a></div>
  </div>
</nav>

<div class="dashboard-content">
  <!-- Top bar mobile toggle -->
  <div class="d-lg-none mb-3">
    <button id="sidebar-toggle" class="btn btn-cyber-outline btn-sm"><i class="bi bi-list"></i> Menu</button>
  </div>

  <!-- Welcome -->
  <div class="page-header d-flex justify-content-between align-items-start flex-wrap gap-3">
    <div>
      <h1>👋 Welcome back, <?= htmlspecialchars($user['full_name'] ?? Auth::userName()) ?>!</h1>
      <p class="text-secondary mb-0"><?= htmlspecialchars($user['university'] ?? 'Keep learning and growing.') ?></p>
    </div>
    <a href="<?= APP_URL ?>/courses.php" class="btn btn-cyber-primary">Browse Courses</a>
  </div>

  <!-- Stats grid -->
  <div class="row g-3 mb-5">
    <?php $statCards = [
      ['icon'=>'📚','value'=>$stats['enrolled'],'label'=>'Enrolled Courses'],
      ['icon'=>'✅','value'=>$stats['lessons'],'label'=>'Lessons Completed'],
      ['icon'=>'🔬','value'=>$stats['labs'],'label'=>'Labs Done'],
      ['icon'=>'🏆','value'=>$stats['avgScore'] . '%','label'=>'Avg Quiz Score'],
    ]; foreach($statCards as $sc): ?>
    <div class="col-6 col-xl-3">
      <div class="card-stat">
        <div class="stat-icon"><?= $sc['icon'] ?></div>
        <div class="stat-number" <?= is_numeric($sc['value']) ? 'data-counter="'.$sc['value'].'"' : '' ?>><?= htmlspecialchars((string)$sc['value']) ?></div>
        <div class="stat-label"><?= $sc['label'] ?></div>
      </div>
    </div>
    <?php endforeach; ?>
  </div>

  <div class="row g-4">
    <div class="col-lg-8">
      <!-- Enrolled Courses -->
      <div class="card-cyber p-4 mb-4" id="enrolled">
        <div class="d-flex justify-content-between align-items-center mb-3">
          <h3 class="h5 mb-0">📚 My Courses</h3>
          <a href="<?= APP_URL ?>/courses.php" class="btn btn-cyber-outline btn-sm">Explore More</a>
        </div>
        <?php if (empty($enrolledCourses)): ?>
        <div class="empty-state py-3"><div class="empty-icon">📖</div><p>No courses enrolled yet.</p><a href="<?= APP_URL ?>/courses.php" class="btn btn-cyber-primary btn-sm">Browse Courses</a></div>
        <?php else: ?>
        <?php foreach ($enrolledCourses as $ec): ?>
        <div class="enrolled-course-card">
          <div class="course-icon">🎓</div>
          <div class="flex-grow-1">
            <div class="fw-bold small"><?= htmlspecialchars($ec['title']) ?></div>
            <div class="d-flex align-items-center gap-2 mt-1">
              <div class="progress-track flex-grow-1"><div class="progress-bar-cyber" data-width="<?= (int)$ec['progress'] ?>" style="height:6px;width:0;background:var(--gradient-accent);border-radius:3px"></div></div>
              <span class="small text-muted"><?= (int)$ec['progress'] ?>%</span>
            </div>
          </div>
          <a href="<?= APP_URL ?>/course-detail.php?slug=<?= urlencode($ec['slug']) ?>" class="btn btn-cyber-outline btn-sm">Continue</a>
        </div>
        <?php endforeach; ?>
        <?php endif; ?>
      </div>

      <!-- Recent Lessons -->
      <?php if (!empty($recentLessons)): ?>
      <div class="card-cyber p-4 mb-4">
        <h3 class="h5 mb-3">🕐 Recently Completed</h3>
        <?php foreach ($recentLessons as $rl): ?>
        <div class="d-flex align-items-center gap-3 mb-3">
          <div class="lesson-check" style="background:var(--accent-green);border-color:var(--accent-green);color:#000;width:24px;height:24px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:0.7rem;flex-shrink:0">✓</div>
          <div class="flex-grow-1">
            <a href="<?= APP_URL ?>/lesson.php?id=<?= (int)$rl['id'] ?>" class="fw-bold small text-decoration-none" style="color:var(--text-primary)"><?= htmlspecialchars($rl['title']) ?></a>
            <div class="text-muted" style="font-size:0.8rem"><?= htmlspecialchars($rl['course_title']) ?></div>
          </div>
          <span class="text-muted" style="font-size:0.75rem"><?= date('M j', strtotime($rl['completed_at'])) ?></span>
        </div>
        <?php endforeach; ?>
      </div>
      <?php endif; ?>
    </div>

    <div class="col-lg-4">
      <!-- Achievements -->
      <div class="card-cyber p-4 mb-4" id="achievements">
        <h3 class="h5 mb-3">🏆 Achievements</h3>
        <?php if (empty($achievements)): ?>
        <div class="empty-state py-2 small"><p>Complete courses and labs to earn badges!</p></div>
        <?php else: ?>
        <?php foreach ($achievements as $a): ?>
        <div class="achievement-badge mb-2">
          <div class="badge-icon"><?= htmlspecialchars($a['icon']) ?></div>
          <div><div class="small fw-bold"><?= htmlspecialchars($a['name']) ?></div><div class="text-muted" style="font-size:0.78rem"><?= htmlspecialchars($a['description']) ?></div></div>
        </div>
        <?php endforeach; ?>
        <?php endif; ?>
      </div>

      <!-- Labs -->
      <div class="card-cyber p-4">
        <div class="d-flex justify-content-between align-items-center mb-3">
          <h3 class="h5 mb-0">🔬 Labs</h3>
          <a href="<?= APP_URL ?>/labs.php" class="small text-cyan">All Labs →</a>
        </div>
        <?php foreach (array_slice($allLabs, 0, 4) as $lab):
          $lp = $labProgressMap[$lab['id']] ?? null;
          $isDone = $lp && (bool)$lp['completed'];
        ?>
        <div class="d-flex align-items-center gap-2 mb-3">
          <span style="font-size:1.2rem"><?= $isDone ? '✅' : '🔬' ?></span>
          <div class="flex-grow-1">
            <a href="<?= APP_URL ?>/lab-detail.php?slug=<?= urlencode($lab['slug']) ?>" class="small fw-bold text-decoration-none" style="color:var(--text-primary)"><?= htmlspecialchars($lab['title']) ?></a>
            <div class="text-muted" style="font-size:0.78rem"><?= ucfirst($lab['difficulty']) ?></div>
          </div>
          <?php if ($isDone): ?><span class="badge-cyber badge-beginner small">Done</span><?php endif; ?>
        </div>
        <?php endforeach; ?>
      </div>
    </div>
  </div>
</div>
<?php include APP_ROOT . '/views/layouts/footer.php'; ?>
