<?php
if (!defined('CYBERLAB')) { die('Direct access not permitted'); }

class User {
    private PDO $db;
    public function __construct() { $this->db = Database::getConnection(); }

    public function findByEmail(string $email): array|false {
        $stmt = $this->db->prepare("SELECT * FROM users WHERE email = ? AND is_active = 1 LIMIT 1");
        $stmt->execute([$email]);
        return $stmt->fetch();
    }
    public function findById(int $id): array|false {
        $stmt = $this->db->prepare("SELECT * FROM users WHERE id = ? LIMIT 1");
        $stmt->execute([$id]);
        return $stmt->fetch();
    }
    public function emailExists(string $email): bool {
        $stmt = $this->db->prepare("SELECT COUNT(*) FROM users WHERE email = ?");
        $stmt->execute([$email]);
        return (bool)$stmt->fetchColumn();
    }
    public function create(string $fullName, string $email, string $password, string $university = ''): int {
        $hash = password_hash($password, PASSWORD_BCRYPT, ['cost' => BCRYPT_COST]);
        $stmt = $this->db->prepare("INSERT INTO users (full_name, email, password_hash, role, university) VALUES (?, ?, ?, 'student', ?)");
        $stmt->execute([$fullName, $email, $hash, $university]);
        $userId = (int)$this->db->lastInsertId();
        // Award first login achievement
        $this->awardAchievement($userId, 1);
        return $userId;
    }
    public function verifyPassword(array $user, string $password): bool {
        return password_verify($password, $user['password_hash']);
    }
    public function updateLastLogin(int $userId): void {
        $stmt = $this->db->prepare("UPDATE users SET last_login = NOW(), login_attempts = 0, locked_until = NULL WHERE id = ?");
        $stmt->execute([$userId]);
    }
    public function getAll(): array {
        return $this->db->query("SELECT id, full_name, email, role, university, is_active, created_at, last_login FROM users ORDER BY created_at DESC")->fetchAll();
    }
    public function updateRole(int $userId, string $role): void {
        $stmt = $this->db->prepare("UPDATE users SET role = ? WHERE id = ?");
        $stmt->execute([$role, $userId]);
    }
    public function setActive(int $userId, int $active): void {
        $stmt = $this->db->prepare("UPDATE users SET is_active = ? WHERE id = ?");
        $stmt->execute([$active, $userId]);
    }
    public function getTotalCount(): int {
        return (int)$this->db->query("SELECT COUNT(*) FROM users WHERE role = 'student'")->fetchColumn();
    }
    // Rate limiting
    public function checkLoginRateLimit(string $ip): bool {
        $stmt = $this->db->prepare("SELECT COUNT(*) FROM login_attempts WHERE ip_address = ? AND attempted_at > DATE_SUB(NOW(), INTERVAL ? MINUTE)");
        $stmt->execute([$ip, LOGIN_LOCKOUT_MINUTES]);
        return (int)$stmt->fetchColumn() >= LOGIN_MAX_ATTEMPTS;
    }
    public function recordLoginAttempt(string $ip, string $email): void {
        $stmt = $this->db->prepare("INSERT INTO login_attempts (ip_address, email) VALUES (?, ?)");
        $stmt->execute([$ip, $email]);
    }
    public function awardAchievement(int $userId, int $achievementId): void {
        try {
            $stmt = $this->db->prepare("INSERT IGNORE INTO user_achievements (user_id, achievement_id) VALUES (?, ?)");
            $stmt->execute([$userId, $achievementId]);
        } catch (PDOException $e) { /* ignore duplicate */ }
    }
    public function getAchievements(int $userId): array {
        $stmt = $this->db->prepare("SELECT a.*, ua.earned_at FROM achievements a JOIN user_achievements ua ON a.id = ua.achievement_id WHERE ua.user_id = ? ORDER BY ua.earned_at DESC");
        $stmt->execute([$userId]);
        return $stmt->fetchAll();
    }
    public function getDashboardStats(int $userId): array {
        $db = $this->db;
        $enrolled = (int)$db->prepare("SELECT COUNT(*) FROM enrollments WHERE user_id = ?")->execute([$userId]) ? 0 : 0;
        $stmt = $db->prepare("SELECT COUNT(*) FROM enrollments WHERE user_id = ?"); $stmt->execute([$userId]); $enrolled = (int)$stmt->fetchColumn();
        $stmt = $db->prepare("SELECT COUNT(*) FROM enrollments WHERE user_id = ? AND completed_at IS NOT NULL"); $stmt->execute([$userId]); $completed = (int)$stmt->fetchColumn();
        $stmt = $db->prepare("SELECT COUNT(*) FROM lesson_progress WHERE user_id = ? AND completed = 1"); $stmt->execute([$userId]); $lessons = (int)$stmt->fetchColumn();
        $stmt = $db->prepare("SELECT COUNT(*) FROM quiz_attempts WHERE user_id = ? AND passed = 1"); $stmt->execute([$userId]); $quizPassed = (int)$stmt->fetchColumn();
        $stmt = $db->prepare("SELECT COUNT(*) FROM lab_progress WHERE user_id = ? AND completed = 1"); $stmt->execute([$userId]); $labs = (int)$stmt->fetchColumn();
        $stmt = $db->prepare("SELECT AVG(score) FROM quiz_attempts WHERE user_id = ? AND completed_at IS NOT NULL"); $stmt->execute([$userId]); $avgScore = round((float)$stmt->fetchColumn(), 1);
        return compact('enrolled','completed','lessons','quizPassed','labs','avgScore');
    }
}
