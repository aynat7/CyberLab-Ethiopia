<?php
require_once __DIR__ . '/../app/bootstrap.php';

$slug = $_GET['slug'] ?? '';
if (!$slug) { header('Location: ' . APP_URL . '/courses.php'); exit; }

$courseModel = new Course();
$course = $courseModel->getBySlug($slug);
if (!$course || !$course['is_published']) { http_response_code(404); die('Course not found.'); }

$modules = $courseModel->getModulesWithLessons((int)$course['id']);
$isEnrolled = Auth::isLoggedIn() ? $courseModel->isEnrolled(Auth::userId(), (int)$course['id']) : false;
$quizModel = new Quiz();
$quiz = $quizModel->getByCourse((int)$course['id']);

$pageTitle = $course['title'];
include APP_ROOT . '/views/layouts/header.php';
?>
<div class="container py-5">
  <nav aria-label="breadcrumb" class="breadcrumb-cyber mb-4">
    <ol class="breadcrumb">
      <li class="breadcrumb-item"><a href="<?= APP_URL ?>/courses.php">Courses</a></li>
      <li class="breadcrumb-item active"><?= htmlspecialchars($course['title']) ?></li>
    </ol>
  </nav>

  <div class="row g-5">
    <div class="col-lg-8">
      <!-- Header -->
      <div class="mb-4">
        <div class="d-flex align-items-center gap-2 mb-3">
          <span class="badge-cyber badge-<?= $course['difficulty'] ?>"><?= ucfirst($course['difficulty']) ?></span>
          <span class="text-muted"><?= htmlspecialchars($course['category_name']) ?></span>
        </div>
        <h1 style="font-size:2rem"><?= htmlspecialchars($course['title']) ?></h1>
        <p class="text-secondary" style="font-size:1.05rem"><?= htmlspecialchars($course['short_desc'] ?: mb_substr($course['description'],0,200)) ?></p>
        <div class="d-flex flex-wrap gap-4 mt-3 small text-muted">
          <span><i class="bi bi-book me-1"></i><?= count(array_merge(...array_column($modules,'lessons'))) ?> lessons</span>
          <span><i class="bi bi-clock me-1"></i><?= $course['duration_hours'] ? $course['duration_hours'] . ' hours' : 'Self-paced' ?></span>
          <span><i class="bi bi-people me-1"></i><?= $course['enrollment_count'] ?> enrolled</span>
          <?php if($quiz): ?><span><i class="bi bi-patch-question me-1"></i>Quiz included</span><?php endif; ?>
        </div>
      </div>

      <!-- Description -->
      <div class="card-cyber p-4 mb-4">
        <h3 class="h5 mb-3">About This Course</h3>
        <p class="text-secondary"><?= nl2br(htmlspecialchars($course['description'])) ?></p>
      </div>

      <!-- Curriculum -->
      <div class="card-cyber p-4">
        <h3 class="h5 mb-3">📚 Curriculum</h3>
        <?php foreach ($modules as $mod): ?>
        <div class="mb-4">
          <h6 class="text-cyan mb-2"><?= htmlspecialchars($mod['title']) ?></h6>
          <?php if ($mod['description']): ?><p class="text-muted small mb-2"><?= htmlspecialchars($mod['description']) ?></p><?php endif; ?>
          <?php foreach ($mod['lessons'] as $lesson): ?>
          <div class="lesson-item">
            <span class="lesson-check"><i class="bi bi-lock-fill" style="font-size:0.65rem;color:var(--text-muted)"></i></span>
            <span class="flex-grow-1 small"><?= htmlspecialchars($lesson['title']) ?></span>
            <span class="badge bg-dark text-muted border small"><?= ucfirst($lesson['type']) ?></span>
            <?php if ($lesson['duration_mins']): ?><span class="text-muted small ms-2"><?= $lesson['duration_mins'] ?>m</span><?php endif; ?>
          </div>
          <?php endforeach; ?>
        </div>
        <?php endforeach; ?>
      </div>
    </div>

    <!-- Sidebar / Enroll -->
    <div class="col-lg-4">
      <div class="card-cyber p-4" style="position:sticky;top:80px">
        <div class="text-center mb-4">
          <div style="font-size:3rem;margin-bottom:0.5rem">🎓</div>
          <div class="h4 text-gradient">Free Access</div>
          <div class="text-muted small">All courses are free on CyberLab Ethiopia</div>
        </div>
        <?php if (!Auth::isLoggedIn()): ?>
          <a href="<?= APP_URL ?>/register.php" class="btn btn-cyber-primary w-100 mb-2">Sign Up & Enroll Free</a>
          <a href="<?= APP_URL ?>/login.php" class="btn btn-cyber-outline w-100">Already have an account</a>
        <?php elseif ($isEnrolled): ?>
          <div class="alert-cyber-success mb-3 text-center">✓ You are enrolled!</div>
          <?php if (!empty($modules[0]['lessons'])): ?>
          <a href="<?= APP_URL ?>/lesson.php?id=<?= $modules[0]['lessons'][0]['id'] ?>" class="btn btn-cyber-primary w-100">Continue Learning →</a>
          <?php endif; ?>
          <?php if ($quiz): ?>
          <a href="<?= APP_URL ?>/quiz.php?id=<?= $quiz['id'] ?>" class="btn btn-cyber-outline w-100 mt-2">Take Quiz</a>
          <?php endif; ?>
        <?php else: ?>
          <form method="POST" action="<?= APP_URL ?>/ajax/enroll.php">
            <?= CSRF::inputField() ?>
            <input type="hidden" name="course_id" value="<?= (int)$course['id'] ?>">
            <button type="submit" class="btn btn-cyber-primary w-100">Enroll Now — Free</button>
          </form>
        <?php endif; ?>
        <hr style="border-color:var(--border-color)">
        <ul class="list-unstyled small text-muted">
          <li class="mb-2"><i class="bi bi-infinity me-2 text-cyan"></i>Unlimited access</li>
          <li class="mb-2"><i class="bi bi-trophy me-2 text-cyan"></i>Achievement badges</li>
          <li class="mb-2"><i class="bi bi-graph-up me-2 text-cyan"></i>Progress tracking</li>
          <?php if ($quiz): ?><li class="mb-2"><i class="bi bi-patch-question me-2 text-cyan"></i>Knowledge quiz</li><?php endif; ?>
        </ul>
      </div>
    </div>
  </div>
</div>
<?php include APP_ROOT . '/views/layouts/footer.php'; ?>
