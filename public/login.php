<?php
require_once __DIR__ . '/../app/bootstrap.php';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    CSRF::validateRequest();
    $email    = trim($_POST['email'] ?? '');
    $password = $_POST['password'] ?? '';
    $ip       = $_SERVER['REMOTE_ADDR'] ?? '0.0.0.0';

    $userModel = new User();

    // Rate limiting
    if ($userModel->checkLoginRateLimit($ip)) {
        $error = 'Too many login attempts. Please wait ' . LOGIN_LOCKOUT_MINUTES . ' minutes before trying again.';
    } else {
        $user = $userModel->findByEmail($email);
        if ($user && $userModel->verifyPassword($user, $password)) {
            Auth::login($user);
            $userModel->updateLastLogin($user['id']);
            // Redirect based on role
            $redirect = $_SESSION['redirect_after_login'] ?? null;
            unset($_SESSION['redirect_after_login']);
            if ($user['role'] === 'admin') {
                header('Location: ' . APP_URL . '/admin/');
            } elseif ($redirect) {
                header('Location: ' . $redirect);
            } else {
                header('Location: ' . APP_URL . '/dashboard.php');
            }
            exit;
        } else {
            $userModel->recordLoginAttempt($ip, $email);
            $error = 'Invalid email or password. Please try again.';
        }
    }
}

if (Auth::isLoggedIn()) {
    header('Location: ' . (Auth::isAdmin() ? APP_URL . '/admin/' : APP_URL . '/dashboard.php'));
    exit;
}

$pageTitle = 'Login';
$noNavbar = false;
include APP_ROOT . '/views/layouts/header.php';
?>
<div class="container py-5">
  <div class="row justify-content-center align-items-center" style="min-height:70vh">
    <div class="col-md-5">
      <div class="auth-card">
        <div class="auth-logo"><a href="<?= APP_URL ?>/index.php" class="text-decoration-none"><span style="font-size:2.5rem">🛡️</span><div class="text-gradient fw-bold mt-1" style="font-size:1.2rem">CyberLab Ethiopia</div></a></div>
        <h1 class="auth-title">Welcome Back</h1>
        <p class="auth-subtitle">Sign in to continue your cybersecurity journey</p>

        <?php if (!empty($error)): ?>
        <div class="alert-cyber-error mb-3"><?= htmlspecialchars($error) ?></div>
        <?php endif; ?>
        <?php if (isset($_GET['error']) && $_GET['error'] === 'login_required'): ?>
        <div class="alert-cyber-info mb-3">Please log in to access that page.</div>
        <?php endif; ?>
        <?php if (isset($_GET['registered'])): ?>
        <div class="alert-cyber-success mb-3">✓ Account created! You can now log in.</div>
        <?php endif; ?>

        <form method="POST" action="" class="form-cyber" novalidate>
          <?= CSRF::inputField() ?>
          <div class="mb-3">
            <label class="form-label">Email Address</label>
            <input type="email" name="email" class="form-control" placeholder="your@email.com" value="<?= htmlspecialchars($_POST['email'] ?? '') ?>" required autocomplete="email">
          </div>
          <div class="mb-4">
            <label class="form-label">Password</label>
            <input type="password" name="password" class="form-control" placeholder="Your password" required autocomplete="current-password">
          </div>
          <button type="submit" class="btn btn-cyber-primary w-100 py-2">
            <i class="bi bi-box-arrow-in-right me-2"></i>Sign In
          </button>
        </form>
        <div class="text-center mt-3">
          <span class="text-muted small">Don't have an account?</span>
          <a href="<?= APP_URL ?>/register.php" class="ms-1 small">Create one free</a>
        </div>
        <div class="mt-4 p-3 rounded" style="background:rgba(0,212,255,0.05);border:1px solid var(--border-color)">
          <div class="small text-muted mb-1"><strong>Demo Accounts (Development Only):</strong></div>
          <div class="small font-mono text-secondary">Admin: admin@cyberlab.local</div>
          <div class="small font-mono text-secondary">Student: abebe@student.local</div>
          <div class="small font-mono text-muted">Password: password123</div>
        </div>
      </div>
    </div>
  </div>
</div>
<?php include APP_ROOT . '/views/layouts/footer.php'; ?>
