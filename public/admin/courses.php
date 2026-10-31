<?php
require_once __DIR__ . '/../../app/bootstrap.php';
Auth::requireAdmin();

$courseModel = new Course();
$msg = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    CSRF::validateRequest();
    $action = $_POST['action'] ?? '';

    if ($action === 'create') {
        $v = new Validator();
        $title = Sanitizer::strip($_POST['title'] ?? '');
        $v->required('title', $title, 'Title')->minLength('title', $title, 5, 'Title');
        if (!$v->hasErrors()) {
            $slug = strtolower(preg_replace('/[^a-z0-9]+/i', '-', $title));
            $slug = trim($slug, '-') . '-' . substr(md5(microtime()), 0, 5);
            $courseModel->create([
                'category_id'    => (int)($_POST['category_id'] ?? 1),
                'title'          => $title,
                'slug'           => $slug,
                'description'    => Sanitizer::strip($_POST['description'] ?? ''),
                'short_desc'     => Sanitizer::strip($_POST['short_desc'] ?? ''),
                'difficulty'     => in_array($_POST['difficulty'] ?? '', ['beginner','intermediate','advanced']) ? $_POST['difficulty'] : 'beginner',
                'duration_hours' => (float)($_POST['duration_hours'] ?? 0) ?: null,
                'is_published'   => isset($_POST['is_published']) ? 1 : 0,
                'sort_order'     => (int)($_POST['sort_order'] ?? 0),
                'created_by'     => Auth::userId(),
            ]);
            $msg = 'success:Course created successfully.';
        } else {
            $msg = 'error:' . $v->getFirstError();
        }
    } elseif ($action === 'toggle_published') {
        $cId = (int)($_POST['course_id'] ?? 0);
        $c = $courseModel->getById($cId);
        if ($c) {
            $courseModel->update($cId, array_merge($c, ['is_published' => $c['is_published'] ? 0 : 1]));
            $msg = 'success:Publication status updated.';
        }
    } elseif ($action === 'delete') {
        $cId = (int)($_POST['course_id'] ?? 0);
        if ($cId) { $courseModel->delete($cId); $msg = 'success:Course deleted.'; }
    }
}

$allCourses = $courseModel->getAll(false);
$categories = $courseModel->getCategories();
$pageTitle = 'Admin – Courses';
include APP_ROOT . '/views/layouts/header.php';
?>
<div class="container-fluid py-4" style="max-width:1300px">
  <div class="d-flex justify-content-between align-items-center mb-4 flex-wrap gap-2">
    <h1 style="font-size:1.6rem">📚 Course Management</h1>
    <button class="btn btn-cyber-primary btn-sm" data-bs-toggle="modal" data-bs-target="#createCourseModal">+ New Course</button>
  </div>

  <?php include APP_ROOT . '/views/admin/nav.php'; ?>

  <?php if ($msg): [$t,$m] = explode(':', $msg, 2); ?>
  <div class="alert-cyber-<?= $t === 'success' ? 'success' : 'error' ?> mb-3"><?= htmlspecialchars($m) ?></div>
  <?php endif; ?>

  <div class="card-cyber p-4">
    <div class="table-responsive">
      <table class="admin-table">
        <thead><tr><th>ID</th><th>Title</th><th>Category</th><th>Difficulty</th><th>Lessons</th><th>Enrolled</th><th>Published</th><th>Actions</th></tr></thead>
        <tbody>
        <?php foreach ($allCourses as $c): ?>
        <tr>
          <td class="text-muted small"><?= $c['id'] ?></td>
          <td class="fw-bold"><a href="<?= APP_URL ?>/course-detail.php?slug=<?= urlencode($c['slug']) ?>" class="text-decoration-none" style="color:var(--text-primary)"><?= htmlspecialchars($c['title']) ?></a></td>
          <td class="small text-muted"><?= htmlspecialchars($c['category_name']) ?></td>
          <td><span class="badge-cyber badge-<?= $c['difficulty'] ?>"><?= ucfirst($c['difficulty']) ?></span></td>
          <td><?= (int)$c['lesson_count'] ?></td>
          <td><?= (int)$c['enrollment_count'] ?></td>
          <td>
            <form method="POST" style="display:inline">
              <?= CSRF::inputField() ?>
              <input type="hidden" name="action" value="toggle_published">
              <input type="hidden" name="course_id" value="<?= (int)$c['id'] ?>">
              <button type="submit" class="btn btn-sm <?= $c['is_published'] ? 'btn-cyber-outline' : 'btn-cyber-danger' ?>">
                <?= $c['is_published'] ? '✓ Live' : '✗ Draft' ?>
              </button>
            </form>
          </td>
          <td>
            <form method="POST" style="display:inline" onsubmit="return confirm('Delete this course? This cannot be undone.')">
              <?= CSRF::inputField() ?>
              <input type="hidden" name="action" value="delete">
              <input type="hidden" name="course_id" value="<?= (int)$c['id'] ?>">
              <button type="submit" class="btn btn-sm btn-cyber-danger">Delete</button>
            </form>
          </td>
        </tr>
        <?php endforeach; ?>
        </tbody>
      </table>
    </div>
  </div>
</div>

<!-- Create Course Modal -->
<div class="modal fade" id="createCourseModal" tabindex="-1">
  <div class="modal-dialog modal-lg">
    <div class="modal-content" style="background:var(--bg-card);border:1px solid var(--border-color)">
      <div class="modal-header" style="border-color:var(--border-color)">
        <h5 class="modal-title text-cyan">Create New Course</h5>
        <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal"></button>
      </div>
      <div class="modal-body">
        <form method="POST" class="form-cyber">
          <?= CSRF::inputField() ?>
          <input type="hidden" name="action" value="create">
          <div class="row g-3">
            <div class="col-12"><label class="form-label">Title *</label><input type="text" name="title" class="form-control" required></div>
            <div class="col-md-6">
              <label class="form-label">Category *</label>
              <select name="category_id" class="form-select">
                <?php foreach ($categories as $cat): ?><option value="<?= $cat['id'] ?>"><?= htmlspecialchars($cat['name']) ?></option><?php endforeach; ?>
              </select>
            </div>
            <div class="col-md-6">
              <label class="form-label">Difficulty *</label>
              <select name="difficulty" class="form-select">
                <option value="beginner">Beginner</option>
                <option value="intermediate">Intermediate</option>
                <option value="advanced">Advanced</option>
              </select>
            </div>
            <div class="col-md-6"><label class="form-label">Duration (hours)</label><input type="number" name="duration_hours" class="form-control" step="0.5" min="0"></div>
            <div class="col-md-6"><label class="form-label">Sort Order</label><input type="number" name="sort_order" class="form-control" value="99"></div>
            <div class="col-12"><label class="form-label">Short Description</label><input type="text" name="short_desc" class="form-control" maxlength="500"></div>
            <div class="col-12"><label class="form-label">Full Description *</label><textarea name="description" class="form-control" rows="4" required></textarea></div>
            <div class="col-12"><div class="form-check"><input class="form-check-input" type="checkbox" name="is_published" id="pub"><label class="form-check-label" for="pub">Publish immediately</label></div></div>
            <div class="col-12"><button type="submit" class="btn btn-cyber-primary">Create Course</button></div>
          </div>
        </form>
      </div>
    </div>
  </div>
</div>
<?php include APP_ROOT . '/views/layouts/footer.php'; ?>
