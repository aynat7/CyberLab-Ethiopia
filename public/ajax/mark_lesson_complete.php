<?php
require_once __DIR__ . '/../../app/bootstrap.php';
header('Content-Type: application/json');
Auth::requireLogin();
CSRF::validateRequest();

$lessonId = (int)($_POST['lesson_id'] ?? 0);
$courseId  = (int)($_POST['course_id'] ?? 0);
if (!$lessonId || !$courseId) { echo json_encode(['success'=>false,'error'=>'Missing parameters']); exit; }

$courseModel = new Course();
if (!$courseModel->isEnrolled(Auth::userId(), $courseId)) {
    echo json_encode(['success'=>false,'error'=>'Not enrolled']); exit;
}

$lessonModel = new Lesson();
$lessonModel->markComplete(Auth::userId(), $lessonId, $courseId);
$courseModel->updateProgress(Auth::userId(), $courseId);

echo json_encode(['success'=>true,'message'=>'Lesson marked complete']);
