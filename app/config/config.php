<?php
if (!defined('CYBERLAB')) { die('Direct access not permitted'); }

define('APP_NAME', 'CyberLab Ethiopia');
define('APP_VERSION', '1.0.0');
define('APP_URL', 'http://localhost/CyberLab-Ethiopia/public');
define('APP_ROOT', dirname(dirname(__DIR__)));
define('APP_ENV', 'development');

if (APP_ENV === 'development') { ini_set('display_errors', 1); error_reporting(E_ALL); }
else { ini_set('display_errors', 0); error_reporting(0); }

define('SESSION_NAME', 'cyberlab_session');
define('SESSION_LIFETIME', 7200);
define('SESSION_SECURE', false);
define('SESSION_HTTPONLY', true);
define('SESSION_SAMESITE', 'Lax');
define('BCRYPT_COST', 12);
define('CSRF_TOKEN_LENGTH', 32);
define('LOGIN_MAX_ATTEMPTS', 5);
define('LOGIN_LOCKOUT_MINUTES', 15);
define('ITEMS_PER_PAGE', 12);
