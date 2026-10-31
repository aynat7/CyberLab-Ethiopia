<?php
require_once __DIR__ . '/../app/bootstrap.php';

if (Auth::isLoggedIn()) {
    header('Location: ' . (Auth::isAdmin() ? APP_URL . '/admin/' : APP_URL . '/dashboard.php'));
    exit;
}

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    CSRF::validateRequest();
    $fullName   = trim($_POST['full_name']   ?? '');
    $email      = trim($_POST['email']       ?? '');
    $password   = $_POST['password']         ?? '';
    $confirmPwd = $_POST['confirm_password'] ?? '';
    $university = trim($_POST['university']  ?? '');

    $v = new Validator();
    $v->required('full_name', $fullName, 'Full name')
      ->minLength('full_name', $fullName, 2, 'Full name')
      ->maxLength('full_name', $fullName, 100, 'Full name')
      ->required('email', $email, 'Email')
      ->email('email', $email)
      ->required('password', $password, 'Password')
      ->minLength('password', $password, 8, 'Password')
      ->maxLength('password', $password, 128, 'Password')
      ->matches('confirm_password', $confirmPwd, $password, 'Passwords');

    if (!$v->hasErrors()) {
        $userModel = new User();
        if ($userModel->emailExists($email)) {
            $errors = ['email' => 'This email address is already registered.'];
        } else {
            $userModel->create($fullName, $email, $password, $university);
            header('Location: ' . APP_URL . '/login.php?registered=1');
            exit;
        }
    } else {
        $errors = $v->getErrors();
    }
}

$pageTitle = 'Create Account';
include APP_ROOT . '/views/layouts/header.php';
?>
<div class="container py-5">
  <div class="row justify-content-center">
    <div class="col-md-6">
      <div class="auth-card">
        <div class="auth-logo"><span style="font-size:2.5rem">🛡️</span><div class="text-gradient fw-bold mt-1" style="font-size:1.2rem">CyberLab Ethiopia</div></div>
        <h1 class="auth-title">Create Account</h1>
        <p class="auth-subtitle">Join thousands of Ethiopian cybersecurity learners</p>

        <?php if (!empty($errors)): ?>
        <div class="alert-cyber-error mb-3">
          <ul class="mb-0 ps-3">
            <?php foreach ($errors as $err): ?><li><?= htmlspecialchars($err) ?></li><?php endforeach; ?>
          </ul>
        </div>
        <?php endif; ?>

        <form method="POST" action="" class="form-cyber" novalidate>
          <?= CSRF::inputField() ?>
          <div class="mb-3">
            <label class="form-label">Full Name <span class="text-danger">*</span></label>
            <input type="text" name="full_name" class="form-control" placeholder="Abebe Tadesse" value="<?= htmlspecialchars($_POST['full_name'] ?? '') ?>" required>
          </div>
          <div class="mb-3">
            <label class="form-label">Email Address <span class="text-danger">*</span></label>
            <input type="email" name="email" class="form-control" placeholder="your@email.com" value="<?= htmlspecialchars($_POST['email'] ?? '') ?>" required>
          </div>
          <div class="mb-3">
            <label class="form-label">University / Institution</label>
            <input type="text" name="university" class="form-control" placeholder="e.g. Addis Ababa University" value="<?= htmlspecialchars($_POST['university'] ?? '') ?>">
          </div>
          <div class="mb-3">
            <label class="form-label">Password <span class="text-danger">*</span></label>
            <input type="password" name="password" class="form-control" placeholder="Minimum 8 characters" required id="pw-input">
            <div id="pw-strength" class="mt-2"></div>
          </div>
          <div class="mb-4">
            <label class="form-label">Confirm Password <span class="text-danger">*</span></label>
            <input type="password" name="confirm_password" class="form-control" placeholder="Repeat your password" required>
          </div>
          <button type="submit" class="btn btn-cyber-primary w-100 py-2">
            <i class="bi bi-person-plus me-2"></i>Create Free Account
          </button>
        </form>
        <div class="text-center mt-3">
          <span class="text-muted small">Already have an account?</span>
          <a href="<?= APP_URL ?>/login.php" class="ms-1 small">Sign in</a>
        </div>
      </div>
    </div>
  </div>
</div>
<?php
$extraScripts = '<script src="' . APP_URL . '/assets/js/labs.js"></script>
<script>
const pwInput = document.getElementById("pw-input");
const pwStrength = document.getElementById("pw-strength");
if (pwInput && pwStrength) {
  pwInput.addEventListener("input", () => {
    const pw = pwInput.value;
    if (!pw) { pwStrength.innerHTML = ""; return; }
    const s = PasswordLab.check(pw);
    pwStrength.innerHTML = `<div class="d-flex justify-content-between mb-1"><small style="color:${s.color}">${s.level}</small><small class="text-muted">${s.pct}%</small></div><div class="progress" style="height:4px;background:#1e2d4a"><div class="progress-bar" style="width:${s.pct}%;background:${s.color}"></div></div>`;
  });
}
</script>';
include APP_ROOT . '/views/layouts/footer.php'; ?>
