<?php
require_once __DIR__ . '/../../app/bootstrap.php';
Auth::requireLogin();
CSRF::validateRequest();
$courseId = (int)($_POST['course_id'] ?? 0);
if (!$courseId) { header('Location: ' . APP_URL . '/courses.php'); exit; }
$courseModel = new Course();
$course = $courseModel->getById($courseId);
if (!$course || !$course['is_published']) { header('Location: ' . APP_URL . '/courses.php'); exit; }
$courseModel->enroll(Auth::userId(), $courseId);
header('Location: ' . APP_URL . '/course-detail.php?slug=' . urlencode($course['slug']) . '&enrolled=1');
exit;
