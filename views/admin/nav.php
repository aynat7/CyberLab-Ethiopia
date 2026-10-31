<?php
if (!defined('CYBERLAB')) die('Direct access not permitted');
$currentAdminPage = basename($_SERVER['PHP_SELF']);
$feedbackCount = $unreadFeedbackCount ?? 0;
?>
<div class="d-flex gap-2 mb-4 flex-wrap">
  <a href="<?= APP_URL ?>/admin/index.php" class="btn btn-sm <?= in_array($currentAdminPage, ['index.php', 'admin']) ? 'btn-cyber-primary' : 'btn-cyber-outline' ?>">
    <i class="bi bi-speedometer2 me-1"></i>Dashboard
  </a>
  <a href="<?= APP_URL ?>/admin/users.php" class="btn btn-sm <?= $currentAdminPage === 'users.php' ? 'btn-cyber-primary' : 'btn-cyber-outline' ?>">
    <i class="bi bi-people me-1"></i>Users
  </a>
  <a href="<?= APP_URL ?>/admin/courses.php" class="btn btn-sm <?= $currentAdminPage === 'courses.php' ? 'btn-cyber-primary' : 'btn-cyber-outline' ?>">
    <i class="bi bi-journal-bookmark me-1"></i>Courses
  </a>
  <a href="<?= APP_URL ?>/admin/lessons.php" class="btn btn-sm <?= $currentAdminPage === 'lessons.php' ? 'btn-cyber-primary' : 'btn-cyber-outline' ?>">
    <i class="bi bi-file-earmark-text me-1"></i>Lessons
  </a>
  <a href="<?= APP_URL ?>/admin/quizzes.php" class="btn btn-sm <?= $currentAdminPage === 'quizzes.php' ? 'btn-cyber-primary' : 'btn-cyber-outline' ?>">
    <i class="bi bi-question-circle me-1"></i>Quizzes
  </a>
  <a href="<?= APP_URL ?>/admin/feedback.php" class="btn btn-sm <?= $currentAdminPage === 'feedback.php' ? 'btn-cyber-primary' : 'btn-cyber-outline' ?>">
    <i class="bi bi-chat-square-dots me-1"></i>Feedback <?= $feedbackCount ? "<span class='badge bg-danger ms-1'>$feedbackCount</span>" : '' ?>
  </a>
</div>
