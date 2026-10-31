<?php
if (!defined('CYBERLAB')) { die('Direct access not permitted'); }

class Auth {
    public static function requireLogin(): void {
        if (!isset($_SESSION['user_id'])) {
            $_SESSION['redirect_after_login'] = $_SERVER['REQUEST_URI'];
            header('Location: ' . APP_URL . '/login.php?error=login_required');
            exit;
        }
    }
    public static function requireAdmin(): void {
        self::requireLogin();
        if (($_SESSION['user_role'] ?? '') !== 'admin') {
            http_response_code(403);
            $pageTitle = 'Access Denied';
            include APP_ROOT . '/views/layouts/header.php';
            echo '<div class="container py-5 text-center"><h1 class="text-danger">403 - Access Denied</h1><p class="text-secondary">You do not have permission to access this page.</p><a href="' . APP_URL . '/dashboard.php" class="btn btn-cyber-primary">Back to Dashboard</a></div>';
            include APP_ROOT . '/views/layouts/footer.php';
            exit;
        }
    }
    public static function requireStudent(): void {
        self::requireLogin();
        if (($_SESSION['user_role'] ?? '') === 'admin') {
            header('Location: ' . APP_URL . '/admin/');
            exit;
        }
    }
    public static function isLoggedIn(): bool { return isset($_SESSION['user_id']); }
    public static function isAdmin(): bool { return isset($_SESSION['user_role']) && $_SESSION['user_role'] === 'admin'; }
    public static function userId(): ?int { return isset($_SESSION['user_id']) ? (int)$_SESSION['user_id'] : null; }
    public static function userName(): string { return $_SESSION['user_name'] ?? 'Guest'; }
    public static function userRole(): string { return $_SESSION['user_role'] ?? 'guest'; }
    public static function login(array $user): void {
        session_regenerate_id(true);
        $_SESSION['user_id']    = (int)$user['id'];
        $_SESSION['user_name']  = $user['full_name'];
        $_SESSION['user_email'] = $user['email'];
        $_SESSION['user_role']  = $user['role'];
        $_SESSION['login_time'] = time();
    }
    public static function logout(): void {
        $_SESSION = [];
        if (ini_get('session.use_cookies')) {
            $params = session_get_cookie_params();
            setcookie(session_name(), '', time() - 42000, $params['path'], $params['domain'], $params['secure'], $params['httponly']);
        }
        session_destroy();
    }
}
