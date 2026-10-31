<?php
if (!defined('CYBERLAB')) { die('Direct access not permitted'); }
$pageTitle = isset($pageTitle) ? $pageTitle . ' — CyberLab Ethiopia' : 'CyberLab Ethiopia';
$bodyClass = $bodyClass ?? '';
?>
<!DOCTYPE html>
<html lang="en" data-bs-theme="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title><?= htmlspecialchars($pageTitle, ENT_QUOTES, 'UTF-8') ?></title>
  <meta name="description" content="CyberLab Ethiopia — Interactive cybersecurity education platform for Ethiopian university students.">
  <link rel="icon" href="<?= APP_URL ?>/assets/images/favicon.svg" type="image/svg+xml">
  <!-- Bootstrap 5 -->
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css">
  <!-- Bootstrap Icons -->
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css">
  <!-- Custom Theme -->
  <link rel="stylesheet" href="<?= APP_URL ?>/assets/css/style.css">
  <?php if (isset($extraHead)) echo $extraHead; ?>
</head>
<body class="<?= htmlspecialchars($bodyClass, ENT_QUOTES, 'UTF-8') ?>">
<?php if (!isset($noNavbar) || !$noNavbar): ?>
<nav class="navbar navbar-cyber navbar-expand-lg">
  <div class="container">
    <a class="navbar-brand" href="<?= APP_URL ?>/index.php">
      🛡️ CyberLab<span> Ethiopia</span>
    </a>
    <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navMain">
      <span class="navbar-toggler-icon"></span>
    </button>
    <div class="collapse navbar-collapse" id="navMain">
      <ul class="navbar-nav me-auto mb-2 mb-lg-0">
        <li class="nav-item"><a class="nav-link <?= basename($_SERVER['PHP_SELF']) === 'index.php' ? 'active' : '' ?>" href="<?= APP_URL ?>/index.php">Home</a></li>
        <li class="nav-item"><a class="nav-link <?= basename($_SERVER['PHP_SELF']) === 'courses.php' ? 'active' : '' ?>" href="<?= APP_URL ?>/courses.php">Courses</a></li>
        <li class="nav-item"><a class="nav-link <?= basename($_SERVER['PHP_SELF']) === 'labs.php' ? 'active' : '' ?>" href="<?= APP_URL ?>/labs.php">Labs</a></li>
        <li class="nav-item"><a class="nav-link <?= basename($_SERVER['PHP_SELF']) === 'about.php' ? 'active' : '' ?>" href="<?= APP_URL ?>/about.php">About</a></li>
        <li class="nav-item"><a class="nav-link <?= basename($_SERVER['PHP_SELF']) === 'contact.php' ? 'active' : '' ?>" href="<?= APP_URL ?>/contact.php">Contact</a></li>
      </ul>
      <div class="d-flex align-items-center gap-2">
        <?php if (Auth::isLoggedIn()): ?>
          <a href="<?= Auth::isAdmin() ? APP_URL . '/admin/' : APP_URL . '/dashboard.php' ?>" class="btn btn-cyber-outline btn-sm">
            <i class="bi bi-speedometer2 me-1"></i>Dashboard
          </a>
          <a href="<?= APP_URL ?>/logout.php" class="btn btn-cyber-danger btn-sm">Logout</a>
        <?php else: ?>
          <a href="<?= APP_URL ?>/login.php" class="btn-nav-login">Login</a>
          <a href="<?= APP_URL ?>/register.php" class="btn-nav-register ms-1">Register</a>
        <?php endif; ?>
      </div>
    </div>
  </div>
</nav>
<?php endif; ?>
<div id="alert-container" class="container mt-3" style="max-width:700px"></div>
