<?php if (!defined('CYBERLAB')) { die('Direct access not permitted'); } ?>
</div><!-- end main wrapper if any -->

<footer class="footer-cyber">
  <div class="container">
    <div class="row g-4">
      <div class="col-lg-4">
        <div class="footer-brand">🛡️ CyberLab Ethiopia</div>
        <p class="footer-desc">Empowering Ethiopian university students with world-class cybersecurity education through interactive labs and structured courses.</p>
      </div>
      <div class="col-6 col-lg-2">
        <h6>Platform</h6>
        <ul>
          <li><a href="<?= APP_URL ?>/courses.php">Courses</a></li>
          <li><a href="<?= APP_URL ?>/labs.php">Labs</a></li>
          <li><a href="<?= APP_URL ?>/about.php">About</a></li>
          <li><a href="<?= APP_URL ?>/contact.php">Contact</a></li>
        </ul>
      </div>
      <div class="col-6 col-lg-2">
        <h6>Learning</h6>
        <ul>
          <li><a href="<?= APP_URL ?>/courses.php?level=beginner">Beginner</a></li>
          <li><a href="<?= APP_URL ?>/courses.php?level=intermediate">Intermediate</a></li>
          <li><a href="<?= APP_URL ?>/courses.php?level=advanced">Advanced</a></li>
        </ul>
      </div>
      <div class="col-lg-4">
        <h6>About CyberLab</h6>
        <p class="text-muted small">Built for Ethiopian learners pursuing cybersecurity careers. All labs use safe, sandboxed simulations. No real systems are attacked.</p>
        <div class="mt-2">
          <span class="badge bg-dark border border-secondary me-1">PHP 8.2</span>
          <span class="badge bg-dark border border-secondary me-1">MySQL</span>
          <span class="badge bg-dark border border-secondary">Bootstrap 5</span>
        </div>
      </div>
    </div>
    <div class="footer-bottom">
      <p>&copy; <?= date('Y') ?> CyberLab Ethiopia. Educational platform — development version.</p>
      <p class="text-muted small">All labs use fictional data. No real systems are tested.</p>
    </div>
  </div>
</footer>

<!-- Bootstrap 5 JS -->
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
<!-- Main JS -->
<script src="<?= APP_URL ?>/assets/js/main.js"></script>
<?php if (isset($extraScripts)) echo $extraScripts; ?>
</body>
</html>
