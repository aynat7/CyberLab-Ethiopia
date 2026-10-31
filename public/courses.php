<?php
require_once __DIR__ . '/../app/bootstrap.php';
$pageTitle = 'All Courses';

$courseModel = new Course();
$level = in_array($_GET['level'] ?? '', ['beginner','intermediate','advanced']) ? $_GET['level'] : null;
$catId = isset($_GET['cat']) ? (int)$_GET['cat'] : null;

$allCourses = $courseModel->getAll(true);
$categories = $courseModel->getCategories();

// Filter
if ($level) { $allCourses = array_filter($allCourses, fn($c) => $c['difficulty'] === $level); }
if ($catId)  { $allCourses = array_filter($allCourses, fn($c) => (int)$c['category_id'] === $catId); }
$allCourses = array_values($allCourses);

include APP_ROOT . '/views/layouts/header.php';
?>
<div class="container py-5">
  <div class="page-header">
    <h1 class="section-title">🎓 Cybersecurity Courses</h1>
    <p class="text-secondary">Structured learning content from beginner fundamentals to advanced techniques</p>
  </div>

  <!-- Filters -->
  <div class="d-flex flex-wrap gap-2 mb-4 align-items-center">
    <span class="text-muted small me-2">Filter:</span>
    <a href="<?= APP_URL ?>/courses.php" class="btn btn-sm <?= !$level ? 'btn-cyber-primary' : 'btn-cyber-outline' ?>">All Levels</a>
    <?php foreach(['beginner','intermediate','advanced'] as $lvl): ?>
    <a href="<?= APP_URL ?>/courses.php?level=<?= $lvl ?><?= $catId ? '&cat='.$catId : '' ?>" class="btn btn-sm <?= $level === $lvl ? 'btn-cyber-primary' : 'btn-cyber-outline' ?>"><?= ucfirst($lvl) ?></a>
    <?php endforeach; ?>
    <span class="text-muted small ms-3 me-2">Category:</span>
    <?php foreach($categories as $cat): ?>
    <a href="<?= APP_URL ?>/courses.php?cat=<?= $cat['id'] ?><?= $level ? '&level='.$level : '' ?>" class="btn btn-sm <?= $catId === (int)$cat['id'] ? 'btn-cyber-primary' : 'btn-cyber-outline' ?>"><?= htmlspecialchars($cat['name']) ?></a>
    <?php endforeach; ?>
  </div>

  <?php if (empty($allCourses)): ?>
  <div class="empty-state"><div class="empty-icon">📚</div><h4>No courses found</h4><p>Try a different filter.</p></div>
  <?php else: ?>
  <div class="row g-4">
    <?php foreach ($allCourses as $course): ?>
    <div class="col-md-6 col-lg-4">
      <div class="card-cyber card-course difficulty-<?= htmlspecialchars($course['difficulty']) ?> h-100">
        <div class="course-difficulty-bar"></div>
        <div class="card-body d-flex flex-column">
          <div class="d-flex align-items-center gap-2 mb-2">
            <span class="badge-cyber badge-<?= $course['difficulty'] ?>"><?= ucfirst($course['difficulty']) ?></span>
            <span class="small" style="color:<?= htmlspecialchars($course['category_color'] ?? '#94a3b8') ?>"><?= htmlspecialchars($course['category_name']) ?></span>
          </div>
          <h5 class="card-title"><?= htmlspecialchars($course['title']) ?></h5>
          <p class="card-text small flex-grow-1"><?= htmlspecialchars(mb_substr($course['short_desc'] ?: $course['description'], 0, 120)) ?>...</p>
          <div class="d-flex gap-3 mt-2 mb-3 small text-muted">
            <span><i class="bi bi-book me-1"></i><?= (int)$course['lesson_count'] ?> lessons</span>
            <span><i class="bi bi-clock me-1"></i><?= $course['duration_hours'] ? $course['duration_hours'] . 'h' : 'Self-paced' ?></span>
            <span><i class="bi bi-people me-1"></i><?= (int)$course['enrollment_count'] ?></span>
          </div>
          <a href="<?= APP_URL ?>/course-detail.php?slug=<?= urlencode($course['slug']) ?>" class="btn btn-cyber-primary btn-sm">View Course →</a>
        </div>
      </div>
    </div>
    <?php endforeach; ?>
  </div>
  <?php endif; ?>
</div>
<?php include APP_ROOT . '/views/layouts/footer.php'; ?>
