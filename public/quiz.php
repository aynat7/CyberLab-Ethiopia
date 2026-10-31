<?php
require_once __DIR__ . '/../app/bootstrap.php';
Auth::requireLogin();

$quizId = (int)($_GET['id'] ?? 0);
if (!$quizId) { header('Location: ' . APP_URL . '/dashboard.php'); exit; }

$quizModel = new Quiz();
$quiz = $quizModel->getById($quizId);
if (!$quiz) { http_response_code(404); die('Quiz not found.'); }

$courseModel = new Course();
if (!$courseModel->isEnrolled(Auth::userId(), (int)$quiz['course_id'])) {
    header('Location: ' . APP_URL . '/course-detail.php?id=' . (int)$quiz['course_id']); exit;
}

$attemptCount = $quizModel->getAttemptCount(Auth::userId(), $quizId);
$canAttempt = $attemptCount < (int)$quiz['max_attempts'];
$bestScore = $quizModel->getBestScore(Auth::userId(), $quizId);
$history = $quizModel->getAttemptHistory(Auth::userId(), $quizId);
$result = null;

// Handle submission
if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['submit_quiz'])) {
    CSRF::validateRequest();
    if (!$canAttempt) { die('Maximum attempts reached.'); }

    $submitted = [];
    foreach ($_POST as $k => $v) {
        if (str_starts_with($k, 'q_')) {
            $qId = (int)substr($k, 2);
            $submitted[$qId] = (int)$v;
        }
    }

    $scoring = $quizModel->scoreSubmission($quizId, $submitted);
    $passed = $scoring['percentage'] >= $quiz['passing_score'];
    $quizModel->saveAttempt(Auth::userId(), $quizId, $scoring['percentage'], $scoring['total'], $passed, $submitted);

    $result = $scoring;
    $result['passed'] = $passed;
    $result['questions'] = $quizModel->getQuestionsWithAnswers($quizId);
    $result['submitted'] = $submitted;
    $attemptCount++;
    $canAttempt = $attemptCount < (int)$quiz['max_attempts'];
}

// Load questions (without correct answers for display)
$questions = $quizModel->getQuestionsWithOptions($quizId);
$course = $courseModel->getById((int)$quiz['course_id']);

$pageTitle = $quiz['title'];
include APP_ROOT . '/views/layouts/header.php';
?>
<div class="container py-5" style="max-width:780px">
  <nav aria-label="breadcrumb" class="breadcrumb-cyber mb-4">
    <ol class="breadcrumb">
      <li class="breadcrumb-item"><a href="<?= APP_URL ?>/courses.php">Courses</a></li>
      <?php if ($course): ?><li class="breadcrumb-item"><a href="<?= APP_URL ?>/course-detail.php?slug=<?= urlencode($course['slug'] ?? '') ?>"><?= htmlspecialchars($course['title'] ?? '') ?></a></li><?php endif; ?>
      <li class="breadcrumb-item active">Quiz</li>
    </ol>
  </nav>

  <?php if ($result): ?>
  <!-- Result screen -->
  <div class="quiz-result-card mb-4">
    <div class="quiz-score-circle <?= $result['passed'] ? 'passed' : 'failed' ?>">
      <?= number_format($result['percentage'], 0) ?>%
    </div>
    <h2 class="mb-1"><?= $result['passed'] ? '🎉 Passed!' : '📚 Keep Studying' ?></h2>
    <p class="text-secondary mb-3">
      You scored <?= number_format($result['percentage'],1) ?>% (<?= $result['earned'] ?>/<?= $result['total'] ?> points).
      Passing score: <?= $quiz['passing_score'] ?>%
    </p>
    <?php if (!$result['passed'] && $canAttempt): ?>
    <a href="<?= APP_URL ?>/quiz.php?id=<?= $quizId ?>" class="btn btn-cyber-outline me-2">Try Again (<?= (int)$quiz['max_attempts'] - $attemptCount ?> left)</a>
    <?php endif; ?>
    <a href="<?= APP_URL ?>/course-detail.php?slug=<?= urlencode($course['slug'] ?? '') ?>" class="btn btn-cyber-primary">Back to Course</a>
  </div>

  <!-- Answer review -->
  <h3 class="h5 mb-4">Answer Review</h3>
  <?php foreach ($result['questions'] as $i => $q): ?>
  <?php $qResult = $result['results'][$q['id']] ?? null; ?>
  <div class="card-cyber p-4 mb-3">
    <div class="d-flex justify-content-between mb-3">
      <span class="fw-bold">Q<?= $i+1 ?>. <?= htmlspecialchars($q['question']) ?></span>
      <?php if ($qResult): ?>
      <span><?= $qResult['correct'] ? '<span class="text-success">✓ Correct</span>' : '<span class="text-danger">✗ Wrong</span>' ?></span>
      <?php endif; ?>
    </div>
    <?php foreach ($q['options'] as $j => $opt):
      $letters = ['A','B','C','D','E'];
      $wasSelected = ($result['submitted'][$q['id']] ?? 0) == $opt['id'];
      $isCorrect = (bool)$opt['is_correct'];
      $cls = $isCorrect ? 'correct' : ($wasSelected && !$isCorrect ? 'incorrect' : '');
    ?>
    <div class="quiz-option <?= $cls ?>" style="cursor:default">
      <div class="quiz-option-letter"><?= $letters[$j] ?? '?' ?></div>
      <span><?= htmlspecialchars($opt['option_text']) ?></span>
      <?php if ($isCorrect): ?><i class="bi bi-check-circle-fill ms-auto text-success"></i><?php endif; ?>
      <?php if ($wasSelected && !$isCorrect): ?><i class="bi bi-x-circle-fill ms-auto text-danger"></i><?php endif; ?>
    </div>
    <?php endforeach; ?>
    <?php if ($qResult && !empty($q['explanation'])): ?>
    <div class="alert-cyber-info mt-3 small"><strong>💡 Explanation:</strong> <?= htmlspecialchars($q['explanation']) ?></div>
    <?php endif; ?>
  </div>
  <?php endforeach; ?>

  <?php elseif (!$canAttempt): ?>
  <div class="card-cyber p-5 text-center">
    <div style="font-size:3rem;margin-bottom:1rem">🔒</div>
    <h3>Maximum Attempts Reached</h3>
    <p class="text-muted">You have used all <?= $quiz['max_attempts'] ?> attempts for this quiz.</p>
    <?php if ($bestScore): ?>
    <p class="text-secondary">Best score: <strong class="<?= $bestScore['passed'] ? 'text-success' : 'text-danger' ?>"><?= number_format($bestScore['score'],1) ?>%</strong></p>
    <?php endif; ?>
    <a href="<?= APP_URL ?>/course-detail.php?slug=<?= urlencode($course['slug'] ?? '') ?>" class="btn btn-cyber-outline mt-2">Back to Course</a>
  </div>

  <?php else: ?>
  <!-- Quiz form -->
  <div class="d-flex justify-content-between align-items-center mb-4">
    <div>
      <h1 style="font-size:1.6rem"><?= htmlspecialchars($quiz['title']) ?></h1>
      <p class="text-muted small mb-0"><?= htmlspecialchars($quiz['description'] ?? '') ?> | Pass: <?= $quiz['passing_score'] ?>% | Attempt <?= $attemptCount+1 ?> of <?= $quiz['max_attempts'] ?></p>
    </div>
    <?php if ($quiz['time_limit_mins']): ?>
    <div class="quiz-timer" id="quiz-timer">--:--</div>
    <?php endif; ?>
  </div>

  <?php if ($bestScore): ?>
  <div class="alert-cyber-info mb-4 small">Previous best: <strong><?= number_format($bestScore['score'],1) ?>%</strong> (<?= $bestScore['passed'] ? 'Passed ✓' : 'Failed ✗' ?>)</div>
  <?php endif; ?>

  <form method="POST" action="" id="quiz-form">
    <?= CSRF::inputField() ?>
    <?php foreach ($questions as $i => $q): ?>
    <?php $letters = ['A','B','C','D','E']; ?>
    <div class="card-cyber p-4 mb-4">
      <div class="fw-bold mb-3">Q<?= $i+1 ?>. <?= htmlspecialchars($q['question']) ?></div>
      <?php foreach ($q['options'] as $j => $opt): ?>
      <label class="quiz-option d-block" for="q_<?= $q['id'] ?>_<?= $opt['id'] ?>" style="cursor:pointer">
        <input type="radio" name="q_<?= $q['id'] ?>" id="q_<?= $q['id'] ?>_<?= $opt['id'] ?>" value="<?= (int)$opt['id'] ?>" class="d-none quiz-radio">
        <div class="quiz-option-letter"><?= $letters[$j] ?? '?' ?></div>
        <span><?= htmlspecialchars($opt['option_text']) ?></span>
      </label>
      <?php endforeach; ?>
    </div>
    <?php endforeach; ?>

    <div class="d-flex justify-content-between align-items-center">
      <a href="<?= APP_URL ?>/course-detail.php?slug=<?= urlencode($course['slug'] ?? '') ?>" class="btn btn-cyber-outline">Cancel</a>
      <button type="submit" name="submit_quiz" value="1" class="btn btn-cyber-primary px-4">
        Submit Quiz <i class="bi bi-send ms-2"></i>
      </button>
    </div>
  </form>
  <?php endif; ?>
</div>
<?php
$timeLimit = (int)($quiz['time_limit_mins'] ?? 0);
$extraScripts = '
<script>
// Quiz option selection highlight
document.querySelectorAll(".quiz-radio").forEach(radio => {
  radio.addEventListener("change", () => {
    document.querySelectorAll(`label[for^="q_${radio.name.split("_")[1]}_"]`).forEach(l => l.classList.remove("selected"));
    radio.closest(".quiz-option").classList.add("selected");
  });
});
' . ($timeLimit ? "CyberLab.startQuizTimer({$timeLimit}*60, document.getElementById('quiz-timer'), () => document.getElementById('quiz-form')?.submit());" : '') . '
</script>';
include APP_ROOT . '/views/layouts/footer.php'; ?>
