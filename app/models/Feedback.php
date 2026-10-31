<?php
if (!defined('CYBERLAB')) { die('Direct access not permitted'); }

class Feedback {
    private PDO $db;
    public function __construct() { $this->db = Database::getConnection(); }

    public function create(array $data): void {
        $stmt = $this->db->prepare("INSERT INTO feedback (user_id, name, email, subject, message) VALUES (?,?,?,?,?)");
        $stmt->execute([$data['user_id'] ?? null, $data['name'], $data['email'], $data['subject'], $data['message']]);
    }
    public function getAll(): array {
        return $this->db->query("SELECT * FROM feedback ORDER BY created_at DESC")->fetchAll();
    }
    public function markRead(int $id): void {
        $stmt = $this->db->prepare("UPDATE feedback SET is_read = 1 WHERE id = ?");
        $stmt->execute([$id]);
    }
    public function getUnreadCount(): int {
        return (int)$this->db->query("SELECT COUNT(*) FROM feedback WHERE is_read = 0")->fetchColumn();
    }
}
