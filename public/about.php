<?php
require_once __DIR__ . '/../app/bootstrap.php';
$pageTitle = 'About CyberLab Ethiopia';
include APP_ROOT . '/views/layouts/header.php';
?>
<div class="container py-5">
  <div class="row justify-content-center">
    <div class="col-lg-9">
      <div class="text-center mb-5">
        <div style="font-size:4rem;margin-bottom:1rem">🛡️</div>
        <h1 class="section-title">About CyberLab Ethiopia</h1>
        <p class="text-secondary" style="font-size:1.1rem">Ethiopia's dedicated cybersecurity education platform for university students and tech learners</p>
      </div>

      <div class="card-cyber p-5 mb-4">
        <h3 class="text-cyan mb-3">Our Mission</h3>
        <p class="text-secondary">CyberLab Ethiopia is built to make cybersecurity education accessible, practical, and relevant for Ethiopian learners. As Ethiopia's digital economy grows rapidly, the need for skilled cybersecurity professionals becomes critical. We bridge the gap between traditional academic education and the hands-on skills employers demand.</p>
        <p class="text-secondary mb-0">Through structured courses covering fundamental to advanced topics, interactive labs using safe simulated environments, and a progressive learning system with quizzes and achievements, we prepare the next generation of Ethiopian security professionals.</p>
      </div>

      <div class="row g-4 mb-4">
        <?php $values = [
          ['🎓','Education First','Every concept is explained clearly before any practical exercise. We teach the "why" behind every vulnerability and defense.'],
          ['🔒','Security by Design','The platform itself practices what it teaches — prepared statements, CSRF protection, bcrypt passwords, and session security throughout.'],
          ['🇪🇹','Built for Ethiopia','Content and career guidance relevant to Ethiopian universities, government bodies, financial institutions, and tech companies.'],
          ['🔬','Safe Practice','All security labs run in isolated, fictional environments. We never expose real systems or real data to any vulnerability testing.'],
        ]; foreach($values as $v): ?>
        <div class="col-md-6">
          <div class="feature-card">
            <div class="feature-icon"><?= $v[0] ?></div>
            <h4><?= $v[1] ?></h4>
            <p><?= $v[2] ?></p>
          </div>
        </div>
        <?php endforeach; ?>
      </div>

      <div class="card-cyber p-4 mb-4">
        <h4 class="text-cyan mb-3">Technology Stack</h4>
        <div class="row g-3">
          <?php $tech = [
            ['Frontend','HTML5, CSS3, Bootstrap 5, Vanilla JavaScript'],
            ['Backend','PHP 8.2 with modular architecture'],
            ['Database','MySQL with PDO prepared statements'],
            ['Security','CSRF tokens, bcrypt, session hardening, rate limiting'],
            ['Dev Environment','XAMPP on Windows — no cloud dependencies required'],
          ]; foreach($tech as $t): ?>
          <div class="col-md-6"><div class="small"><span class="text-cyan fw-bold"><?= $t[0] ?>:</span> <span class="text-secondary"><?= $t[1] ?></span></div></div>
          <?php endforeach; ?>
        </div>
      </div>

      <div class="card-cyber p-4 mb-4">
        <h4 class="text-cyan mb-3">⚠️ Important Disclaimers</h4>
        <ul class="text-secondary small">
          <li class="mb-2">All cybersecurity techniques taught on this platform are for <strong>educational and defensive purposes only</strong>.</li>
          <li class="mb-2">Interactive labs use <strong>fictional data and sandboxed simulations</strong> — no real databases, no real servers.</li>
          <li class="mb-2">Security testing should only ever be performed on systems you <strong>own or have explicit written authorization</strong> to test.</li>
          <li class="mb-2">This is a <strong>development/educational version</strong> — not intended for production deployment without security hardening.</li>
          <li>Unauthorized access to computer systems is <strong>illegal</strong> and carries serious criminal penalties.</li>
        </ul>
      </div>

      <div class="text-center">
        <a href="<?= APP_URL ?>/register.php" class="btn btn-cyber-primary me-3">Start Learning Free</a>
        <a href="<?= APP_URL ?>/contact.php" class="btn btn-cyber-outline">Contact Us</a>
      </div>
    </div>
  </div>
</div>
<?php include APP_ROOT . '/views/layouts/footer.php'; ?>
