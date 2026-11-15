<?php
require_once __DIR__ . '/../../app/bootstrap.php';
Auth::requireAdmin();

$courseModel = new Course();
$lessonModel = new Lesson();

$message = '';
$error   = '';
$selectedCourseId = (int)($_GET['course_id'] ?? 0);
$pdo = Database::getConnection();

// ── Handle POST actions ────────────────────────────────────────────────────
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    CSRF::validateRequest();

    $action = $_POST['action'] ?? '';

    // Get or create module for this course
    $getOrCreateModule = function(int $courseId, string $moduleTitle) use ($pdo): int {
        $st = $pdo->prepare("SELECT id FROM modules WHERE course_id = ? ORDER BY sort_order LIMIT 1");
        $st->execute([$courseId]);
        $mod = $st->fetchColumn();
        if ($mod) return (int)$mod;
        // Create default module
        $st2 = $pdo->prepare("INSERT INTO modules (course_id,title,description,sort_order) VALUES (?,?,?,1)");
        $st2->execute([$courseId, $moduleTitle . ' Module', 'Main module']);
        return (int)$pdo->lastInsertId();
    };

    if ($action === 'create_lesson') {
        $courseId  = (int)($_POST['course_id'] ?? 0);
        $title     = trim($_POST['title'] ?? '');
        $content   = trim($_POST['content'] ?? '');
        $type      = in_array($_POST['type'] ?? '', ['text','video','quiz']) ? $_POST['type'] : 'text';
        $duration  = max(1, (int)($_POST['duration_mins'] ?? 15));
        $sortOrder = max(1, (int)($_POST['sort_order'] ?? 1));

        if (!$courseId || !$title) {
            $error = 'Course and title are required.';
        } else {
            $pdo = Database::getConnection();
            // Find first module of this course
            $st = $pdo->prepare("SELECT id FROM modules WHERE course_id = ? ORDER BY sort_order LIMIT 1");
            $st->execute([$courseId]);
            $moduleId = (int)$st->fetchColumn();
            if (!$moduleId) {
                // Auto-create a module
                $st2 = $pdo->prepare("INSERT INTO modules (course_id,title,description,sort_order) VALUES (?,?,?,1)");
                $st2->execute([$courseId, 'Main Module', 'Auto-created module']);
                $moduleId = (int)$pdo->lastInsertId();
            }
            $st3 = $pdo->prepare("INSERT INTO lessons (module_id,course_id,title,content,type,duration_mins,sort_order) VALUES (?,?,?,?,?,?,?)");
            $st3->execute([$moduleId, $courseId, $title, $content, $type, $duration, $sortOrder]);
            $message = 'Lesson created successfully.';
            $selectedCourseId = $courseId;
        }
    }

    if ($action === 'delete_lesson') {
        $lessonId  = (int)($_POST['lesson_id'] ?? 0);
        $courseId  = (int)($_POST['course_id'] ?? 0);
        if ($lessonId) {
            $pdo = Database::getConnection();
            $pdo->prepare("DELETE FROM lesson_progress WHERE lesson_id = ?")->execute([$lessonId]);
            $pdo->prepare("DELETE FROM lessons WHERE id = ?")->execute([$lessonId]);
            $message = 'Lesson deleted.';
            $selectedCourseId = $courseId;
        }
    }

    if ($action === 'toggle_lesson') {
        // Lessons don't have is_published but we can just rely on their existence; placeholder for future use
        $message = 'Action completed.';
    }
}

// ── Load data ────────────────────────────────────────────────────────────
$pdo     = Database::getConnection();
$courses = $pdo->query("SELECT id, title FROM courses ORDER BY title")->fetchAll(PDO::FETCH_ASSOC);

$lessons = [];
if ($selectedCourseId) {
    $st = $pdo->prepare("SELECT l.*, m.title AS module_title FROM lessons l
                         LEFT JOIN modules m ON l.module_id = m.id
                         WHERE l.course_id = ? ORDER BY l.sort_order, l.id");
    $st->execute([$selectedCourseId]);
    $lessons = $st->fetchAll(PDO::FETCH_ASSOC);
}

$pageTitle = 'Admin – Lessons';
$extraHead = '<link rel="stylesheet" href="' . APP_URL . '/assets/css/style.css">';
include APP_ROOT . '/views/layouts/header.php';
?>
<div class="container-fluid py-4">
  <div class="row">
    <!-- Main content -->
    <div class="col-md-12">
      <div class="d-flex justify-content-between align-items-center mb-4">
        <h1 style="font-size:1.6rem">📝 Lesson Management</h1>
        <button class="btn btn-cyber-primary btn-sm" data-bs-toggle="modal" data-bs-target="#createLessonModal">
          <i class="bi bi-plus-lg me-1"></i>Add Lesson
        </button>
      </div>

      <?php include APP_ROOT . '/views/admin/nav.php'; ?>

      <?php if ($message): ?><div class="alert-cyber-info mb-3"><?= Sanitizer::html($message) ?></div><?php endif; ?>
      <?php if ($error):   ?><div class="alert-cyber-danger mb-3"><?= Sanitizer::html($error) ?></div><?php endif; ?>

      <!-- Course Filter -->
      <form method="GET" class="d-flex align-items-center gap-3 mb-4">
        <label class="form-label mb-0 small text-muted">Filter by course:</label>
        <select name="course_id" class="form-select form-select-sm w-auto" onchange="this.form.submit()">
          <option value="">— Select a course —</option>
          <?php foreach ($courses as $c): ?>
          <option value="<?= $c['id'] ?>" <?= $selectedCourseId == $c['id'] ? 'selected' : '' ?>>
            <?= Sanitizer::html($c['title']) ?>
          </option>
          <?php endforeach; ?>
        </select>
      </form>

      <?php if ($selectedCourseId && empty($lessons)): ?>
        <div class="card-cyber p-5 text-center text-muted">
          <div style="font-size:2.5rem">📭</div>
          <p class="mt-2">No lessons found for this course. Add one using the button above.</p>
        </div>
      <?php elseif (!$selectedCourseId): ?>
        <div class="card-cyber p-5 text-center text-muted">
          <div style="font-size:2.5rem">👆</div>
          <p class="mt-2">Select a course above to view and manage its lessons.</p>
        </div>
      <?php else: ?>
      <div class="card-cyber">
        <table class="table table-dark mb-0" style="font-size:0.875rem">
          <thead>
            <tr>
              <th style="width:40px">#</th>
              <th>Title</th>
              <th>Module</th>
              <th>Type</th>
              <th style="width:80px">Duration</th>
              <th style="width:80px">Order</th>
              <th style="width:100px">Actions</th>
            </tr>
          </thead>
          <tbody>
            <?php foreach ($lessons as $idx => $l): ?>
            <tr>
              <td class="text-muted"><?= $idx + 1 ?></td>
              <td><?= Sanitizer::html($l['title']) ?></td>
              <td><span class="badge bg-dark border border-secondary small"><?= Sanitizer::html($l['module_title'] ?? '—') ?></span></td>
              <td><span class="badge-cyber badge-beginner" style="font-size:0.7rem"><?= Sanitizer::html($l['type']) ?></span></td>
              <td class="text-muted"><?= (int)$l['duration_mins'] ?>m</td>
              <td class="text-muted"><?= (int)$l['sort_order'] ?></td>
              <td>
                <form method="POST" onsubmit="return confirm('Delete this lesson and all its progress records?')">
                  <?= CSRF::inputField() ?>
                  <input type="hidden" name="action" value="delete_lesson">
                  <input type="hidden" name="lesson_id" value="<?= (int)$l['id'] ?>">
                  <input type="hidden" name="course_id" value="<?= $selectedCourseId ?>">
                  <button type="submit" class="btn btn-sm" style="background:rgba(255,71,87,0.15);color:#ff4757;border:1px solid rgba(255,71,87,0.3)">
                    <i class="bi bi-trash"></i>
                  </button>
                </form>
              </td>
            </tr>
            <?php endforeach; ?>
          </tbody>
        </table>
      </div>
      <?php endif; ?>
    </div>
  </div>
</div>

<!-- Create Lesson Modal -->
<div class="modal fade" id="createLessonModal" tabindex="-1">
  <div class="modal-dialog modal-lg">
    <div class="modal-content" style="background:var(--card-bg);border:1px solid var(--border-color)">
      <div class="modal-header" style="border-color:var(--border-color)">
        <h5 class="modal-title">Add New Lesson</h5>
        <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal"></button>
      </div>
      <form method="POST">
        <?= CSRF::inputField() ?>
        <input type="hidden" name="action" value="create_lesson">
        <div class="modal-body">
          <div class="row g-3">
            <div class="col-md-6">
              <label class="form-label small">Course <span class="text-danger">*</span></label>
              <select name="course_id" class="form-select" required>
                <option value="">Select course…</option>
                <?php foreach ($courses as $c): ?>
                <option value="<?= $c['id'] ?>" <?= $selectedCourseId == $c['id'] ? 'selected' : '' ?>>
                  <?= Sanitizer::html($c['title']) ?>
                </option>
                <?php endforeach; ?>
              </select>
            </div>
            <div class="col-md-6">
              <label class="form-label small">Lesson Title <span class="text-danger">*</span></label>
              <input type="text" name="title" class="form-control form-control-cyber" placeholder="e.g. Introduction to SQL Injection" required maxlength="255">
            </div>
            <div class="col-md-4">
              <label class="form-label small">Type</label>
              <select name="type" class="form-select">
                <option value="text">Text</option>
                <option value="video">Video</option>
                <option value="quiz">Quiz</option>
              </select>
            </div>
            <div class="col-md-4">
              <label class="form-label small">Duration (minutes)</label>
              <input type="number" name="duration_mins" class="form-control form-control-cyber" value="20" min="1" max="300">
            </div>
            <div class="col-md-4">
              <label class="form-label small">Sort Order</label>
              <input type="number" name="sort_order" class="form-control form-control-cyber" value="1" min="1" max="999">
            </div>
            <div class="col-12">
              <label class="form-label small">Content (HTML allowed)</label>
              <textarea name="content" class="form-control form-control-cyber" rows="10" placeholder="<h2>Lesson Title</h2>&#10;<p>Lesson content here...</p>"></textarea>
              <div class="form-text text-muted small">You may use basic HTML: h2, h3, p, ul, li, table, code, div, strong, em.</div>
            </div>
          </div>
        </div>
        <div class="modal-footer" style="border-color:var(--border-color)">
          <button type="button" class="btn btn-cyber-outline btn-sm" data-bs-dismiss="modal">Cancel</button>
          <button type="submit" class="btn btn-cyber-primary btn-sm">Create Lesson</button>
        </div>
      </form>
    </div>
  </div>
</div>

<?php include APP_ROOT . '/views/layouts/footer.php'; ?>
