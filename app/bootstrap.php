<?php
define('CYBERLAB', true);
require_once __DIR__ . '/config/config.php';
require_once __DIR__ . '/config/database.php';
require_once __DIR__ . '/middleware/Auth.php';
require_once __DIR__ . '/middleware/CSRF.php';
require_once __DIR__ . '/helpers/Sanitizer.php';
require_once __DIR__ . '/helpers/Validator.php';

// Autoload models and controllers
spl_autoload_register(function (string $class): void {
    $dirs = [APP_ROOT . '/app/models/', APP_ROOT . '/app/controllers/'];
    foreach ($dirs as $dir) {
        $file = $dir . $class . '.php';
        if (file_exists($file)) { require_once $file; return; }
    }
});

// Session
session_name(SESSION_NAME);
session_set_cookie_params([
    'lifetime' => SESSION_LIFETIME, 'path' => '/', 'domain' => '',
    'secure' => SESSION_SECURE, 'httponly' => SESSION_HTTPONLY, 'samesite' => SESSION_SAMESITE,
]);
if (session_status() === PHP_SESSION_NONE) { session_start(); }

CSRF::generateToken();
