<?php
require_once __DIR__ . '/../app/bootstrap.php';
Auth::requireLogin();

$lessonId = (int)($_GET['id'] ?? 0);
if (!$lessonId) { header('Location: ' . APP_URL . '/courses.php'); exit; }

$lessonModel = new Lesson();
$lesson = $lessonModel->getById($lessonId);
if (!$lesson) { http_response_code(404); die('Lesson not found.'); }

$courseModel = new Course();
if (!$courseModel->isEnrolled(Auth::userId(), (int)$lesson['course_id'])) {
    header('Location: ' . APP_URL . '/course-detail.php?slug=' . urlencode($lesson['course_slug']));
    exit;
}

$modules = $courseModel->getModulesWithLessons((int)$lesson['course_id']);
$completedIds = $lessonModel->getCompletedIds(Auth::userId(), (int)$lesson['course_id']);
$isCompleted = in_array($lessonId, $completedIds);
$nextLesson = $lessonModel->getNextLesson($lessonId, (int)$lesson['course_id']);

$pageTitle = $lesson['title'];
$noNavbar = true;
$bodyClass = 'lesson-page';
include APP_ROOT . '/views/layouts/header.php';
?>
<div class="d-flex" style="min-height:100vh">
  <!-- Lesson Sidebar -->
  <div class="lesson-sidebar-container" id="lesson-sidebar">
    <div class="p-3 border-bottom" style="border-color:var(--border-color)">
      <a href="<?= APP_URL ?>/course-detail.php?slug=<?= urlencode($lesson['course_slug']) ?>" class="text-muted small d-flex align-items-center gap-1 mb-2">
        <i class="bi bi-arrow-left"></i> Back to course
      </a>
      <div class="fw-bold small text-gradient"><?= htmlspecialchars($lesson['course_title']) ?></div>
    </div>
    <?php foreach ($modules as $mod): ?>
    <div class="py-2">
      <div class="px-3 py-1 small fw-bold text-muted"><?= htmlspecialchars($mod['title']) ?></div>
      <?php foreach ($mod['lessons'] as $l):
        $done = in_array($l['id'], $completedIds);
        $active = $l['id'] == $lessonId;
      ?>
      <a href="<?= APP_URL ?>/lesson.php?id=<?= (int)$l['id'] ?>" class="lesson-item <?= $active ? 'active' : '' ?> <?= $done ? 'completed' : '' ?>">
        <div class="lesson-check"><?= $done ? '✓' : '' ?></div>
        <span class="small flex-grow-1"><?= htmlspecialchars($l['title']) ?></span>
        <?php if($l['duration_mins']): ?><span class="text-muted" style="font-size:0.75rem"><?= $l['duration_mins'] ?>m</span><?php endif; ?>
      </a>
      <?php endforeach; ?>
    </div>
    <?php endforeach; ?>
  </div>

  <!-- Lesson Content -->
  <div class="lesson-content-area flex-grow-1">
    <div style="max-width:780px">
      <div class="d-flex align-items-center justify-content-between mb-1">
        <span class="small text-muted"><?= htmlspecialchars($lesson['module_title']) ?></span>
        <?php if ($isCompleted): ?>
        <span class="badge-cyber badge-beginner small">✓ Completed</span>
        <?php endif; ?>
      </div>
      <h1 style="font-size:1.75rem;margin-bottom:1.5rem"><?= htmlspecialchars($lesson['title']) ?></h1>

      <!-- Lesson content (pre-sanitized in database) -->
      <div class="lesson-content-body">
        <?= $lesson['content'] ?>
      </div>

      <!-- Actions -->
      <div class="d-flex justify-content-between align-items-center mt-5 pt-4" style="border-top:1px solid var(--border-color)">
        <?php if (!$isCompleted): ?>
        <form method="POST" action="<?= APP_URL ?>/ajax/mark_lesson_complete.php" id="complete-form">
          <?= CSRF::inputField() ?>
          <input type="hidden" name="lesson_id" value="<?= $lessonId ?>">
          <input type="hidden" name="course_id" value="<?= (int)$lesson['course_id'] ?>">
          <button type="submit" class="btn btn-cyber-primary">
            <i class="bi bi-check-circle me-2"></i>Mark as Complete
          </button>
        </form>
        <?php else: ?>
        <span class="text-success"><i class="bi bi-check-circle-fill me-2"></i>Lesson completed!</span>
        <?php endif; ?>

        <?php if ($nextLesson): ?>
        <a href="<?= APP_URL ?>/lesson.php?id=<?= (int)$nextLesson['id'] ?>" class="btn btn-cyber-outline">
          Next Lesson <i class="bi bi-arrow-right ms-1"></i>
        </a>
        <?php endif; ?>
      </div>
    </div>
  </div>
</div>
<?php
$extraScripts = '<script>
document.getElementById("complete-form")?.addEventListener("submit", async function(e) {
  e.preventDefault();
  const fd = new FormData(this);
  try {
    const r = await fetch(this.action, { method:"POST", body:fd, headers:{"X-Requested-With":"XMLHttpRequest"} });
    const data = await r.json();
    if (data.success) { location.reload(); }
  } catch(err) { this.submit(); }
});
</script>';
include APP_ROOT . '/views/layouts/footer.php'; ?>
