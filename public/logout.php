<?php
require_once __DIR__ . '/../app/bootstrap.php';
Auth::logout();
header('Location: ' . APP_URL . '/index.php');
exit;
