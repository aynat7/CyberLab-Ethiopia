<?php
require_once __DIR__ . '/../app/bootstrap.php';

$success = false;
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    CSRF::validateRequest();
    $name    = Sanitizer::strip($_POST['name']    ?? '');
    $email   = Sanitizer::email($_POST['email']   ?? '');
    $subject = Sanitizer::strip($_POST['subject'] ?? '');
    $message = Sanitizer::strip($_POST['message'] ?? '');

    $v = new Validator();
    $v->required('name','name',$name,'Name')->minLength('name',$name,2,'Name')
      ->required('email','email',$email,'Email')->email('email',$email)
      ->required('subject','subject',$subject,'Subject')
      ->required('message','message',$message,'Message')->minLength('message',$message,10,'Message');

    if (!$v->hasErrors()) {
        $fbModel = new Feedback();
        $fbModel->create(['user_id' => Auth::userId(), 'name'=>$name,'email'=>$email,'subject'=>$subject,'message'=>$message]);
        $success = true;
    } else {
        $errors = $v->getErrors();
    }
}

$pageTitle = 'Contact & Feedback';
include APP_ROOT . '/views/layouts/header.php';
?>
<div class="container py-5">
  <div class="row justify-content-center">
    <div class="col-lg-7">
      <h1 class="section-title">💬 Contact & Feedback</h1>
      <p class="text-secondary mb-4">Have a question, suggestion, or course request? We'd love to hear from you.</p>

      <?php if ($success): ?>
      <div class="alert-cyber-success mb-4">✓ Thank you! Your message has been received. We'll review it soon.</div>
      <?php endif; ?>
      <?php if (!empty($errors)): ?>
      <div class="alert-cyber-error mb-4"><ul class="mb-0 ps-3"><?php foreach($errors as $e): ?><li><?= htmlspecialchars($e) ?></li><?php endforeach; ?></ul></div>
      <?php endif; ?>

      <div class="card-cyber p-4">
        <form method="POST" class="form-cyber" novalidate>
          <?= CSRF::inputField() ?>
          <div class="row g-3 mb-3">
            <div class="col-md-6">
              <label class="form-label">Your Name <span class="text-danger">*</span></label>
              <input type="text" name="name" class="form-control" value="<?= htmlspecialchars($_POST['name'] ?? (Auth::isLoggedIn() ? Auth::userName() : '')) ?>" required>
            </div>
            <div class="col-md-6">
              <label class="form-label">Email Address <span class="text-danger">*</span></label>
              <input type="email" name="email" class="form-control" value="<?= htmlspecialchars($_POST['email'] ?? ($_SESSION['user_email'] ?? '')) ?>" required>
            </div>
          </div>
          <div class="mb-3">
            <label class="form-label">Subject <span class="text-danger">*</span></label>
            <select name="subject" class="form-select">
              <option value="">Select a subject...</option>
              <?php foreach(['General Feedback','Course Request','Technical Issue','Content Error','Suggestion','Other'] as $s): ?>
              <option value="<?= $s ?>" <?= ($_POST['subject'] ?? '') === $s ? 'selected' : '' ?>><?= $s ?></option>
              <?php endforeach; ?>
            </select>
          </div>
          <div class="mb-4">
            <label class="form-label">Message <span class="text-danger">*</span></label>
            <textarea name="message" class="form-control" rows="5" placeholder="Share your thoughts, questions, or suggestions..."><?= htmlspecialchars($_POST['message'] ?? '') ?></textarea>
          </div>
          <button type="submit" class="btn btn-cyber-primary">
            <i class="bi bi-send me-2"></i>Send Message
          </button>
        </form>
      </div>
    </div>

    <div class="col-lg-4">
      <div class="card-cyber p-4 mt-4 mt-lg-0">
        <h5 class="mb-3">📬 Get in Touch</h5>
        <div class="mb-3 small text-secondary">
          <i class="bi bi-envelope-fill me-2 text-cyan"></i>For course inquiries and feedback
        </div>
        <div class="mb-3 small text-secondary">
          <i class="bi bi-bug-fill me-2 text-cyan"></i>Report content errors or technical issues
        </div>
        <div class="mb-3 small text-secondary">
          <i class="bi bi-lightbulb-fill me-2 text-cyan"></i>Suggest new courses or labs
        </div>
        <hr style="border-color:var(--border-color)">
        <p class="text-muted small mb-0">CyberLab Ethiopia is an educational platform for Ethiopian cybersecurity learners. All content is for educational purposes only.</p>
      </div>
    </div>
  </div>
</div>
<?php include APP_ROOT . '/views/layouts/footer.php'; ?>
