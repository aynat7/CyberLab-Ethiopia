<?php
require_once __DIR__ . '/../../app/bootstrap.php';
Auth::requireAdmin();

$quizModel = new Quiz();
$courseModel = new Course();
$msg = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    CSRF::validateRequest();
    $action = $_POST['action'] ?? '';
    if ($action === 'create_quiz') {
        $v = new Validator();
        $title = Sanitizer::strip($_POST['title'] ?? '');
        $v->required('title', $title, 'Title');
        if (!$v->hasErrors()) {
            $quizModel->create([
                'course_id'      => (int)($_POST['course_id'] ?? 0),
                'title'          => $title,
                'description'    => Sanitizer::strip($_POST['description'] ?? ''),
                'passing_score'  => max(0, min(100, (int)($_POST['passing_score'] ?? 70))),
                'time_limit_mins'=> (int)($_POST['time_limit_mins'] ?? 0) ?: null,
                'max_attempts'   => max(1, (int)($_POST['max_attempts'] ?? 3)),
            ]);
            $msg = 'success:Quiz created.';
        } else {
            $msg = 'error:' . $v->getFirstError();
        }
    }
}

// Get all quizzes with stats
$db = Database::getConnection();
$quizzes = $db->query("SELECT q.*, c.title AS course_title,
    (SELECT COUNT(*) FROM questions WHERE quiz_id = q.id) AS question_count,
    (SELECT COUNT(*) FROM quiz_attempts WHERE quiz_id = q.id) AS attempt_count,
    (SELECT ROUND(AVG(score),1) FROM quiz_attempts WHERE quiz_id = q.id AND completed_at IS NOT NULL) AS avg_score
    FROM quizzes q LEFT JOIN courses c ON q.course_id = c.id ORDER BY q.id")->fetchAll();

$allCourses = $courseModel->getAll(false);
$pageTitle = 'Admin – Quizzes';
include APP_ROOT . '/views/layouts/header.php';
?>
<div class="container-fluid py-4" style="max-width:1300px">
  <div class="d-flex justify-content-between align-items-center mb-4 flex-wrap gap-2">
    <h1 style="font-size:1.6rem">📝 Quiz Management</h1>
    <button class="btn btn-cyber-primary btn-sm" data-bs-toggle="modal" data-bs-target="#createQuizModal">+ New Quiz</button>
  </div>

  <?php include APP_ROOT . '/views/admin/nav.php'; ?>

  <?php if ($msg): [$t,$m] = explode(':', $msg, 2); ?>
  <div class="alert-cyber-<?= $t === 'success' ? 'success' : 'error' ?> mb-3"><?= htmlspecialchars($m) ?></div>
  <?php endif; ?>

  <div class="card-cyber p-4">
    <div class="table-responsive">
      <table class="admin-table">
        <thead><tr><th>ID</th><th>Title</th><th>Course</th><th>Questions</th><th>Pass %</th><th>Attempts</th><th>Avg Score</th><th>Max Attempts</th></tr></thead>
        <tbody>
        <?php foreach ($quizzes as $q): ?>
        <tr>
          <td class="text-muted small"><?= $q['id'] ?></td>
          <td class="fw-bold"><?= htmlspecialchars($q['title']) ?></td>
          <td class="small text-muted"><?= htmlspecialchars($q['course_title'] ?? '—') ?></td>
          <td><?= (int)$q['question_count'] ?></td>
          <td><span class="text-cyan"><?= (int)$q['passing_score'] ?>%</span></td>
          <td><?= (int)$q['attempt_count'] ?></td>
          <td><?= $q['avg_score'] ? $q['avg_score'] . '%' : '—' ?></td>
          <td><?= (int)$q['max_attempts'] ?></td>
        </tr>
        <?php endforeach; ?>
        <?php if (empty($quizzes)): ?>
        <tr><td colspan="8" class="text-center text-muted py-4">No quizzes yet.</td></tr>
        <?php endif; ?>
        </tbody>
      </table>
    </div>
  </div>
</div>

<!-- Create Quiz Modal -->
<div class="modal fade" id="createQuizModal" tabindex="-1">
  <div class="modal-dialog">
    <div class="modal-content" style="background:var(--bg-card);border:1px solid var(--border-color)">
      <div class="modal-header" style="border-color:var(--border-color)">
        <h5 class="modal-title text-cyan">Create New Quiz</h5>
        <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal"></button>
      </div>
      <div class="modal-body">
        <form method="POST" class="form-cyber">
          <?= CSRF::inputField() ?>
          <input type="hidden" name="action" value="create_quiz">
          <div class="mb-3">
            <label class="form-label">Course *</label>
            <select name="course_id" class="form-select">
              <?php foreach ($allCourses as $c): ?><option value="<?= $c['id'] ?>"><?= htmlspecialchars($c['title']) ?></option><?php endforeach; ?>
            </select>
          </div>
          <div class="mb-3"><label class="form-label">Quiz Title *</label><input type="text" name="title" class="form-control" required></div>
          <div class="mb-3"><label class="form-label">Description</label><textarea name="description" class="form-control" rows="2"></textarea></div>
          <div class="row g-3 mb-3">
            <div class="col-4"><label class="form-label">Pass Score %</label><input type="number" name="passing_score" class="form-control" value="70" min="0" max="100"></div>
            <div class="col-4"><label class="form-label">Time Limit (min)</label><input type="number" name="time_limit_mins" class="form-control" placeholder="None"></div>
            <div class="col-4"><label class="form-label">Max Attempts</label><input type="number" name="max_attempts" class="form-control" value="3" min="1"></div>
          </div>
          <button type="submit" class="btn btn-cyber-primary">Create Quiz</button>
        </form>
      </div>
    </div>
  </div>
</div>
<?php include APP_ROOT . '/views/layouts/footer.php'; ?>
