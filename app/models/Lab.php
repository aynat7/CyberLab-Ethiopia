<?php
if (!defined('CYBERLAB')) { die('Direct access not permitted'); }

class Lab {
    private PDO $db;
    public function __construct() { $this->db = Database::getConnection(); }

    public function getAll(bool $publishedOnly = true): array {
        $where = $publishedOnly ? "WHERE is_published = 1" : "";
        return $this->db->query("SELECT * FROM labs {$where} ORDER BY sort_order, id")->fetchAll();
    }
    public function getBySlug(string $slug): array|false {
        $stmt = $this->db->prepare("SELECT * FROM labs WHERE slug = ? AND is_published = 1 LIMIT 1");
        $stmt->execute([$slug]);
        return $stmt->fetch();
    }
    public function getById(int $id): array|false {
        $stmt = $this->db->prepare("SELECT * FROM labs WHERE id = ? LIMIT 1");
        $stmt->execute([$id]);
        return $stmt->fetch();
    }
    public function getProgress(int $userId, int $labId): array|false {
        $stmt = $this->db->prepare("SELECT * FROM lab_progress WHERE user_id = ? AND lab_id = ? LIMIT 1");
        $stmt->execute([$userId, $labId]);
        return $stmt->fetch();
    }
    public function markComplete(int $userId, int $labId, int $score = 100): void {
        $stmt = $this->db->prepare("INSERT INTO lab_progress (user_id, lab_id, completed, score, attempts, completed_at) VALUES (?,?,1,?,1,NOW()) ON DUPLICATE KEY UPDATE completed=1, score=GREATEST(score,?), attempts=attempts+1, completed_at=NOW(), updated_at=NOW()");
        $stmt->execute([$userId, $labId, $score, $score]);
        // Award first lab achievement
        $stmt2 = $this->db->prepare("SELECT COUNT(*) FROM lab_progress WHERE user_id = ? AND completed = 1");
        $stmt2->execute([$userId]);
        if ((int)$stmt2->fetchColumn() === 1) {
            $userModel = new User();
            $userModel->awardAchievement($userId, 5);
        }
    }
    public function recordAttempt(int $userId, int $labId): void {
        $stmt = $this->db->prepare("INSERT INTO lab_progress (user_id, lab_id, attempts) VALUES (?,?,1) ON DUPLICATE KEY UPDATE attempts=attempts+1, updated_at=NOW()");
        $stmt->execute([$userId, $labId]);
    }
    public function getUserLabProgress(int $userId): array {
        $stmt = $this->db->prepare("SELECT lp.*, l.title, l.slug FROM lab_progress lp JOIN labs l ON lp.lab_id = l.id WHERE lp.user_id = ?");
        $stmt->execute([$userId]);
        return $stmt->fetchAll();
    }
    public function getTotalCount(): int {
        return (int)$this->db->query("SELECT COUNT(*) FROM labs WHERE is_published = 1")->fetchColumn();
    }
}
