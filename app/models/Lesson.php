<?php
if (!defined('CYBERLAB')) { die('Direct access not permitted'); }

class Lesson {
    private PDO $db;
    public function __construct() { $this->db = Database::getConnection(); }

    public function getById(int $id): array|false {
        $stmt = $this->db->prepare("SELECT l.*, m.title AS module_title, c.title AS course_title, c.slug AS course_slug FROM lessons l JOIN modules m ON l.module_id = m.id JOIN courses c ON l.course_id = c.id WHERE l.id = ? AND l.is_published = 1 LIMIT 1");
        $stmt->execute([$id]);
        return $stmt->fetch();
    }
    public function markComplete(int $userId, int $lessonId, int $courseId): void {
        $stmt = $this->db->prepare("INSERT INTO lesson_progress (user_id, lesson_id, course_id, completed, completed_at) VALUES (?,?,?,1,NOW()) ON DUPLICATE KEY UPDATE completed=1, completed_at=NOW()");
        $stmt->execute([$userId, $lessonId, $courseId]);
        $courseModel = new Course();
        $courseModel->updateProgress($userId, $courseId);
        // Award first lesson achievement
        $stmt2 = $this->db->prepare("SELECT COUNT(*) FROM lesson_progress WHERE user_id = ? AND completed = 1");
        $stmt2->execute([$userId]);
        if ((int)$stmt2->fetchColumn() === 1) {
            $userModel = new User();
            $userModel->awardAchievement($userId, 3);
        }
    }
    public function isCompleted(int $userId, int $lessonId): bool {
        $stmt = $this->db->prepare("SELECT completed FROM lesson_progress WHERE user_id = ? AND lesson_id = ?");
        $stmt->execute([$userId, $lessonId]);
        $row = $stmt->fetch();
        return $row && (bool)$row['completed'];
    }
    public function getCompletedIds(int $userId, int $courseId): array {
        $stmt = $this->db->prepare("SELECT lesson_id FROM lesson_progress WHERE user_id = ? AND course_id = ? AND completed = 1");
        $stmt->execute([$userId, $courseId]);
        return array_column($stmt->fetchAll(), 'lesson_id');
    }
    public function getRecent(int $userId, int $limit = 5): array {
        $stmt = $this->db->prepare("SELECT l.id, l.title, c.title AS course_title, c.slug AS course_slug, lp.completed_at FROM lesson_progress lp JOIN lessons l ON lp.lesson_id = l.id JOIN courses c ON lp.course_id = c.id WHERE lp.user_id = ? ORDER BY lp.updated_at DESC LIMIT ?");
        $stmt->execute([$userId, $limit]);
        return $stmt->fetchAll();
    }
    public function getNextLesson(int $currentLessonId, int $courseId): array|false {
        $stmt = $this->db->prepare("SELECT id FROM lessons WHERE course_id = ? AND is_published = 1 AND sort_order > (SELECT sort_order FROM lessons WHERE id = ?) ORDER BY sort_order ASC LIMIT 1");
        $stmt->execute([$courseId, $currentLessonId]);
        return $stmt->fetch();
    }
    public function create(array $data): int {
        $stmt = $this->db->prepare("INSERT INTO lessons (module_id,course_id,title,content,type,duration_mins,sort_order) VALUES (?,?,?,?,?,?,?)");
        $stmt->execute([$data['module_id'],$data['course_id'],$data['title'],$data['content'],$data['type']??'text',$data['duration_mins']??null,$data['sort_order']??0]);
        return (int)$this->db->lastInsertId();
    }
    public function update(int $id, array $data): void {
        $stmt = $this->db->prepare("UPDATE lessons SET title=?,content=?,type=?,duration_mins=?,sort_order=?,updated_at=NOW() WHERE id=?");
        $stmt->execute([$data['title'],$data['content'],$data['type']??'text',$data['duration_mins']??null,$data['sort_order']??0,$id]);
    }
    public function delete(int $id): void {
        $stmt = $this->db->prepare("DELETE FROM lessons WHERE id=?");
        $stmt->execute([$id]);
    }
}
