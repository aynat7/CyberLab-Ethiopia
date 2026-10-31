<?php
if (!defined('CYBERLAB')) { die('Direct access not permitted'); }

class Course {
    private PDO $db;
    public function __construct() { $this->db = Database::getConnection(); }

    public function getAll(bool $publishedOnly = true): array {
        $where = $publishedOnly ? "WHERE c.is_published = 1" : "";
        return $this->db->query("SELECT c.*, cat.name AS category_name, cat.color AS category_color,
            (SELECT COUNT(*) FROM modules WHERE course_id = c.id) AS module_count,
            (SELECT COUNT(*) FROM lessons WHERE course_id = c.id AND is_published = 1) AS lesson_count,
            (SELECT COUNT(*) FROM enrollments WHERE course_id = c.id) AS enrollment_count
            FROM courses c JOIN categories cat ON c.category_id = cat.id {$where} ORDER BY c.sort_order, c.id")->fetchAll();
    }
    public function getBySlug(string $slug): array|false {
        $stmt = $this->db->prepare("SELECT c.*, cat.name AS category_name, cat.color AS category_color,
            (SELECT COUNT(*) FROM lessons WHERE course_id = c.id AND is_published = 1) AS lesson_count,
            (SELECT COUNT(*) FROM enrollments WHERE course_id = c.id) AS enrollment_count
            FROM courses c JOIN categories cat ON c.category_id = cat.id WHERE c.slug = ? LIMIT 1");
        $stmt->execute([$slug]);
        return $stmt->fetch();
    }
    public function getById(int $id): array|false {
        $stmt = $this->db->prepare("SELECT c.*, cat.name AS category_name FROM courses c JOIN categories cat ON c.category_id = cat.id WHERE c.id = ? LIMIT 1");
        $stmt->execute([$id]);
        return $stmt->fetch();
    }
    public function getModulesWithLessons(int $courseId): array {
        $stmt = $this->db->prepare("SELECT * FROM modules WHERE course_id = ? ORDER BY sort_order");
        $stmt->execute([$courseId]);
        $modules = $stmt->fetchAll();
        foreach ($modules as &$mod) {
            $stmt2 = $this->db->prepare("SELECT * FROM lessons WHERE module_id = ? AND is_published = 1 ORDER BY sort_order");
            $stmt2->execute([$mod['id']]);
            $mod['lessons'] = $stmt2->fetchAll();
        }
        return $modules;
    }
    public function isEnrolled(int $userId, int $courseId): bool {
        $stmt = $this->db->prepare("SELECT COUNT(*) FROM enrollments WHERE user_id = ? AND course_id = ?");
        $stmt->execute([$userId, $courseId]);
        return (bool)$stmt->fetchColumn();
    }
    public function enroll(int $userId, int $courseId): void {
        $stmt = $this->db->prepare("INSERT IGNORE INTO enrollments (user_id, course_id) VALUES (?, ?)");
        $stmt->execute([$userId, $courseId]);
        // Award enrollment achievement
        $userModel = new User();
        $userModel->awardAchievement($userId, 2);
    }
    public function getEnrolledCourses(int $userId): array {
        $stmt = $this->db->prepare("SELECT c.*, cat.name AS category_name, cat.color AS category_color, e.progress, e.enrolled_at, e.completed_at
            FROM enrollments e JOIN courses c ON e.course_id = c.id JOIN categories cat ON c.category_id = cat.id
            WHERE e.user_id = ? ORDER BY e.enrolled_at DESC");
        $stmt->execute([$userId]);
        return $stmt->fetchAll();
    }
    public function updateProgress(int $userId, int $courseId): void {
        $stmt = $this->db->prepare("SELECT COUNT(*) FROM lessons WHERE course_id = ? AND is_published = 1");
        $stmt->execute([$courseId]);
        $total = (int)$stmt->fetchColumn();
        if ($total === 0) return;
        $stmt = $this->db->prepare("SELECT COUNT(*) FROM lesson_progress WHERE user_id = ? AND course_id = ? AND completed = 1");
        $stmt->execute([$userId, $courseId]);
        $done = (int)$stmt->fetchColumn();
        $progress = (int)round(($done / $total) * 100);
        $completed = ($progress >= 100) ? 'NOW()' : 'NULL';
        $stmt = $this->db->prepare("UPDATE enrollments SET progress = ?, completed_at = {$completed} WHERE user_id = ? AND course_id = ?");
        $stmt->execute([$progress, $userId, $courseId]);
    }
    public function getByDifficulty(string $diff): array {
        $stmt = $this->db->prepare("SELECT c.*, cat.name AS category_name, cat.color AS category_color FROM courses c JOIN categories cat ON c.category_id = cat.id WHERE c.difficulty = ? AND c.is_published = 1 ORDER BY c.sort_order");
        $stmt->execute([$diff]);
        return $stmt->fetchAll();
    }
    public function getCategories(): array {
        return $this->db->query("SELECT * FROM categories ORDER BY sort_order")->fetchAll();
    }
    public function getTotalPublished(): int {
        return (int)$this->db->query("SELECT COUNT(*) FROM courses WHERE is_published = 1")->fetchColumn();
    }
    public function create(array $data): int {
        $stmt = $this->db->prepare("INSERT INTO courses (category_id,title,slug,description,short_desc,difficulty,duration_hours,is_published,sort_order,created_by) VALUES (?,?,?,?,?,?,?,?,?,?)");
        $stmt->execute([$data['category_id'],$data['title'],$data['slug'],$data['description'],$data['short_desc'],$data['difficulty'],$data['duration_hours'],$data['is_published']??0,$data['sort_order']??0,$data['created_by']]);
        return (int)$this->db->lastInsertId();
    }
    public function update(int $id, array $data): void {
        $stmt = $this->db->prepare("UPDATE courses SET category_id=?,title=?,description=?,short_desc=?,difficulty=?,duration_hours=?,is_published=?,updated_at=NOW() WHERE id=?");
        $stmt->execute([$data['category_id'],$data['title'],$data['description'],$data['short_desc'],$data['difficulty'],$data['duration_hours'],$data['is_published']??0,$id]);
    }
    public function delete(int $id): void {
        $stmt = $this->db->prepare("DELETE FROM courses WHERE id = ?");
        $stmt->execute([$id]);
    }
}
