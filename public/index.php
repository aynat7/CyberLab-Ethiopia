<?php
require_once __DIR__ . '/../app/bootstrap.php';
$pageTitle = 'Learn Cybersecurity';
$courseModel = new Course();
$featuredCourses = $courseModel->getAll(true);
$featuredCourses = array_slice($featuredCourses, 0, 6);
$totalCourses = $courseModel->getTotalPublished();
$labModel = new Lab();
$totalLabs = $labModel->getTotalCount();
$userModel = new User();
$totalStudents = $userModel->getTotalCount();
include APP_ROOT . '/views/layouts/header.php';
?>
<!-- Hero Section -->
<section class="hero-section">
  <canvas id="matrix-canvas"></canvas>
  <div class="container hero-content">
    <div class="row align-items-center">
      <div class="col-lg-7">
        <div class="hero-badge">🇪🇹 Ethiopia's Cybersecurity Learning Platform</div>
        <h1 class="hero-title">
          Master <span class="text-gradient">Cybersecurity</span><br>from the Ground Up
        </h1>
        <p class="hero-subtitle">
          Structured courses, interactive labs, and hands-on simulations designed for Ethiopian university students and beginner security learners.
        </p>
        <div class="d-flex flex-wrap gap-2">
          <a href="<?= APP_URL ?>/courses.php" class="btn-hero-primary">
            🚀 Start Learning Free
          </a>
          <a href="<?= APP_URL ?>/labs.php" class="btn-hero-secondary">
            🔬 Explore Labs
          </a>
        </div>
        <div class="hero-stats">
          <div><div class="hero-stat-number" data-counter="<?= $totalCourses ?>"><?= $totalCourses ?></div><div class="hero-stat-label">Courses</div></div>
          <div><div class="hero-stat-number" data-counter="<?= $totalLabs ?>"><?= $totalLabs ?></div><div class="hero-stat-label">Interactive Labs</div></div>
          <div><div class="hero-stat-number" data-counter="<?= $totalStudents ?>"><?= $totalStudents ?></div><div class="hero-stat-label">Learners</div></div>
        </div>
      </div>
      <div class="col-lg-5 d-none d-lg-flex justify-content-end">
        <div class="terminal" style="width:100%;max-width:380px">
          <div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span><span class="ms-2 small text-muted">cyberlab ~ security</span></div>
          <div class="terminal-body" style="font-size:0.82rem">
            <div class="text-success">$ whoami</div>
            <div class="text-muted mb-2">cybersecurity_student</div>
            <div class="text-success">$ ls courses/</div>
            <div class="text-cyan mb-2">sql-injection/ xss/ auth/ idor/ api-security/</div>
            <div class="text-success">$ ./run_lab.sh sql-injection-lab</div>
            <div class="text-warning mb-2">Initializing safe simulation environment...</div>
            <div class="text-success">$ status</div>
            <div class="text-muted">3 courses enrolled &nbsp;|&nbsp; 2 labs completed</div>
            <div class="text-cyan mt-2">▋</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<div class="divider-cyber"></div>

<!-- Platform Features -->
<section class="section-cyber">
  <div class="container">
    <h2 class="section-title text-center">Why CyberLab Ethiopia?</h2>
    <p class="section-subtitle text-center">Designed specifically for Ethiopian learners entering the cybersecurity field</p>
    <div class="row g-4">
      <?php $features = [
        ['🎓','Structured Learning','Organized courses from beginner to advanced covering all OWASP Top 10 vulnerabilities and beyond.'],
        ['🔬','Safe Interactive Labs','Experiment with security concepts in fully sandboxed environments using fictional data — no real systems at risk.'],
        ['📊','Progress Tracking','Monitor your learning journey with lesson completion, quiz scores, lab results, and achievement badges.'],
        ['🔐','Security First','Every example teaches both the attack technique and the secure coding defense. Learn to build safer applications.'],
        ['🏆','Quizzes & Assessment','Reinforce knowledge with scored quizzes, immediate feedback, and answer explanations.'],
        ['🇪🇹','Built for Ethiopia','Content and examples relevant to Ethiopian universities, tech community, and local career opportunities.'],
      ]; foreach($features as $f): ?>
      <div class="col-md-6 col-lg-4">
        <div class="feature-card">
          <div class="feature-icon"><?= $f[0] ?></div>
          <h4><?= $f[1] ?></h4>
          <p><?= $f[2] ?></p>
        </div>
      </div>
      <?php endforeach; ?>
    </div>
  </div>
</section>

<div class="divider-cyber"></div>

<!-- Featured Courses -->
<section class="section-cyber" style="background:rgba(13,21,38,0.5)">
  <div class="container">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <div>
        <h2 class="section-title mb-1">Featured Courses</h2>
        <p class="text-secondary mb-0">Start with these essential cybersecurity topics</p>
      </div>
      <a href="<?= APP_URL ?>/courses.php" class="btn btn-cyber-outline">View All</a>
    </div>
    <div class="row g-4">
      <?php foreach ($featuredCourses as $course): ?>
      <div class="col-md-6 col-lg-4">
        <div class="card-cyber card-course difficulty-<?= $course['difficulty'] ?>">
          <div class="course-difficulty-bar"></div>
          <div class="card-body">
            <div class="d-flex align-items-center gap-2 mb-2">
              <span class="badge-cyber badge-<?= $course['difficulty'] ?>"><?= ucfirst($course['difficulty']) ?></span>
              <span class="small text-muted" style="color:<?= htmlspecialchars($course['category_color']) ?>"><?= htmlspecialchars($course['category_name']) ?></span>
            </div>
            <h5 class="card-title"><?= htmlspecialchars($course['title']) ?></h5>
            <p class="card-text small"><?= htmlspecialchars(mb_substr($course['short_desc'] ?: $course['description'], 0, 110)) ?>...</p>
          </div>
          <div class="card-footer-cyber">
            <div class="small text-muted">
              <i class="bi bi-book me-1"></i><?= $course['lesson_count'] ?> lessons
              &nbsp;·&nbsp;<i class="bi bi-people me-1"></i><?= $course['enrollment_count'] ?>
            </div>
            <a href="<?= APP_URL ?>/course-detail.php?slug=<?= urlencode($course['slug']) ?>" class="btn btn-cyber-primary btn-sm">View Course</a>
          </div>
        </div>
      </div>
      <?php endforeach; ?>
    </div>
  </div>
</section>

<div class="divider-cyber"></div>

<!-- Learning Paths -->
<section class="section-cyber">
  <div class="container">
    <h2 class="section-title text-center">Learning Paths</h2>
    <p class="section-subtitle text-center">Follow a structured progression through cybersecurity</p>
    <div class="row g-4">
      <?php $paths = [
        ['🌱','Beginner','Start Here','No prior experience needed. Learn what cybersecurity is, how networks work, and build your Linux skills.','beginner','#00ff88','intro-cybersecurity'],
        ['⚡','Intermediate','Level Up','Dive into OWASP Top 10 vulnerabilities — SQL Injection, XSS, IDOR, and more. Build your practical skills.','intermediate','#ff6b35','sql-injection'],
        ['🚀','Advanced','Expert Track','API security, SSRF, file upload exploitation, penetration testing methodology, and professional reporting.','advanced','#ff4757','api-security'],
      ]; foreach($paths as $p): ?>
      <div class="col-md-4">
        <div class="card-cyber p-3 h-100 text-center">
          <div style="font-size:2.5rem;margin-bottom:0.75rem"><?= $p[0] ?></div>
          <div class="badge-cyber badge-<?= $p[3] ?> mb-2"><?= $p[1] ?></div>
          <h4 style="color:<?= $p[4] ?>"><?= $p[2] ?></h4>
          <p class="text-secondary small mb-3"><?= $p[5] ?></p>
          <a href="<?= APP_URL ?>/course-detail.php?slug=<?= $p[6] ?>" class="btn btn-cyber-outline btn-sm mt-auto">Start Path →</a>
        </div>
      </div>
      <?php endforeach; ?>
    </div>
  </div>
</section>

<div class="divider-cyber"></div>

<!-- Labs Preview -->
<section class="section-cyber" style="background:rgba(13,21,38,0.5)">
  <div class="container">
    <div class="row align-items-center g-5">
      <div class="col-lg-6">
        <div class="hero-badge mb-3">🔬 Interactive Labs</div>
        <h2 class="section-title">Learn by Doing</h2>
        <p class="text-secondary mb-3">Our interactive labs let you experience cybersecurity vulnerabilities and defenses in a completely safe, sandboxed environment. All simulations use fictional data — no real systems are ever at risk.</p>
        <ul class="list-unstyled mb-4">
          <?php $labs = ['SQL Injection Awareness','XSS Demonstration','Authentication Security','IDOR Prevention','HTTP Security Headers','Password Strength Analysis']; foreach($labs as $l): ?>
          <li class="mb-2"><i class="bi bi-check-circle-fill me-2" style="color:var(--accent-green)"></i><?= $l ?></li>
          <?php endforeach; ?>
        </ul>
        <a href="<?= APP_URL ?>/labs.php" class="btn btn-cyber-primary">Explore All Labs</a>
      </div>
      <div class="col-lg-6">
        <div class="terminal">
          <div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span><span class="ms-2 small text-muted">SQL Injection Lab — Simulation</span></div>
          <div class="terminal-body" style="font-size:0.82rem">
            <div class="text-muted mb-1">// Vulnerable query (educational example):</div>
            <div class="text-danger mb-2">SELECT * FROM users WHERE name = '<span class="text-warning">' OR 1=1 --</span>'</div>
            <div class="lab-error p-2 rounded mb-3">⚠️ All records exposed! Injection detected.</div>
            <div class="text-muted mb-1">// Safe parameterized query:</div>
            <div class="text-success mb-2">$stmt = $pdo->prepare("SELECT * FROM users WHERE name = ?");</div>
            <div class="lab-success p-2 rounded">✓ Injection attempt blocked. Data is safe.</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- CTA Banner -->
<section class="section-cyber" style="background:linear-gradient(135deg,rgba(0,212,255,0.06) 0%,rgba(26,110,247,0.06) 100%)">
  <div class="container text-center">
    <h2 class="section-title">Ready to Start Your Security Journey?</h2>
    <p class="text-secondary mb-4">Join learners across Ethiopia building cybersecurity skills for the digital future.</p>
    <?php if (!Auth::isLoggedIn()): ?>
    <a href="<?= APP_URL ?>/register.php" class="btn-hero-primary me-3">Create Free Account</a>
    <a href="<?= APP_URL ?>/courses.php" class="btn-hero-secondary">Browse Courses</a>
    <?php else: ?>
    <a href="<?= APP_URL ?>/dashboard.php" class="btn-hero-primary me-3">Go to Dashboard</a>
    <a href="<?= APP_URL ?>/courses.php" class="btn-hero-secondary">Browse More Courses</a>
    <?php endif; ?>
  </div>
</section>

<?php include APP_ROOT . '/views/layouts/footer.php'; ?>
