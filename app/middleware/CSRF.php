<?php
if (!defined('CYBERLAB')) { die('Direct access not permitted'); }

class CSRF {
    public static function generateToken(): string {
        if (empty($_SESSION['csrf_token'])) {
            $_SESSION['csrf_token'] = bin2hex(random_bytes(CSRF_TOKEN_LENGTH));
        }
        return $_SESSION['csrf_token'];
    }
    public static function getToken(): string { return self::generateToken(); }
    public static function verifyToken(string $token): bool {
        if (empty($_SESSION['csrf_token'])) return false;
        return hash_equals($_SESSION['csrf_token'], $token);
    }
    public static function validateRequest(): void {
        $token = $_POST['csrf_token'] ?? '';
        if (!self::verifyToken($token)) {
            http_response_code(403);
            die('Invalid CSRF token. Please go back and try again.');
        }
    }
    public static function inputField(): string {
        $token = htmlspecialchars(self::getToken(), ENT_QUOTES, 'UTF-8');
        return '<input type="hidden" name="csrf_token" value="' . $token . '">';
    }
}
