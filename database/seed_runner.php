<?php
/**
 * CyberLab Ethiopia - PHP Database Seeder
 * Run from CLI: C:\xampp\php\php.exe seed_runner.php
 * Seeds remaining content: lessons, quizzes, labs, achievements, enrollments, etc.
 * Uses PDO prepared statements so HTML content with quotes is handled safely.
 */

define('CYBERLAB', true);
define('APP_ROOT', __DIR__ . '/..');
require_once APP_ROOT . '/app/config/config.php';
require_once APP_ROOT . '/app/config/database.php';

$pdo = Database::getConnection();
$pdo->exec("USE cyberlab_ethiopia");

echo "CyberLab Ethiopia Seeder\n";
echo "========================\n";

// ── Clear tables that might have partial data ──────────────────────────────
$pdo->exec("DELETE FROM user_achievements");
$pdo->exec("DELETE FROM quiz_attempts");
$pdo->exec("DELETE FROM lesson_progress");
$pdo->exec("DELETE FROM enrollments");
$pdo->exec("DELETE FROM lab_progress");
$pdo->exec("DELETE FROM feedback");
$pdo->exec("DELETE FROM answer_options");
$pdo->exec("DELETE FROM questions");
$pdo->exec("DELETE FROM quizzes");
$pdo->exec("DELETE FROM lessons");
$pdo->exec("DELETE FROM labs");
$pdo->exec("DELETE FROM achievements");
echo "✓ Cleared stale data\n";

// ── Achievements ───────────────────────────────────────────────────────────
$achievements = [
    ['First Login',         'Welcome to CyberLab Ethiopia! Your security journey begins.',               '🎉', '#00d4ff', 'first_login'],
    ['Course Enrolled',     'You enrolled in your first course. Knowledge is power!',                    '📚', '#1a6ef7', 'first_enrollment'],
    ['First Lesson Done',   'You completed your first lesson. Keep the momentum going!',                 '✅', '#00ff88', 'first_lesson'],
    ['Quiz Champion',       'Scored 100% on a quiz. Outstanding knowledge!',                             '🏆', '#ffd700', 'quiz_perfect'],
    ['Lab Explorer',        'Completed your first interactive security lab.',                             '🔬', '#a855f7', 'first_lab'],
    ['SQL Defender',        'Completed the SQL Injection course.',                                       '🛡️', '#ff6b35', 'course_6'],
    ['XSS Guardian',        'Completed the Cross-Site Scripting course.',                                '⚡', '#00d4ff', 'course_7'],
    ['Security Enthusiast', 'Completed 5 or more courses.',                                              '🌟', '#ffd700', 'five_courses'],
    ['Persistent Learner',  'Logged in 7 days in a row.',                                               '🔥', '#ff4757', 'streak_7'],
];
$stmt = $pdo->prepare("INSERT INTO achievements (name,description,icon,badge_color,criteria) VALUES (?,?,?,?,?)");
foreach ($achievements as $a) { $stmt->execute($a); }
echo "✓ Achievements seeded\n";

// ── Lessons ────────────────────────────────────────────────────────────────
// Module IDs from modules table
$modMap = [];
$rows = $pdo->query("SELECT id, course_id, sort_order FROM modules ORDER BY course_id, sort_order")->fetchAll(PDO::FETCH_ASSOC);
foreach ($rows as $r) {
    $key = $r['course_id'] . '_' . $r['sort_order'];
    $modMap[$key] = (int)$r['id'];
}

// Helper: get module_id for course N, module M
$mod = fn(int $course, int $modOrder) => $modMap["{$course}_{$modOrder}"] ?? null;

$lessons = [
    // Course 1, Module 1
    [$mod(1,1), 1, 'Defining Cybersecurity',
     '<h2>What is Cybersecurity?</h2>
<p>Cybersecurity is the practice of protecting computer systems, networks, programs, and data from digital attacks, damage, or unauthorized access. As our world becomes increasingly connected, the importance of cybersecurity has grown from a niche technical concern into a critical global priority.</p>
<h3>Why Cybersecurity Matters</h3>
<ul>
  <li><strong>Personal impact:</strong> Identity theft, financial fraud, privacy violations</li>
  <li><strong>Business impact:</strong> Data breaches, ransomware, reputational damage</li>
  <li><strong>National impact:</strong> Critical infrastructure attacks, espionage</li>
</ul>
<div class="alert alert-info"><strong>💡 Key Insight:</strong> Cybersecurity is not just a technical field. It involves people, processes, and technology working together. The weakest link is often human behavior.</div>
<h3>Common Cybersecurity Terms</h3>
<table class="table table-dark table-bordered mt-3">
  <thead><tr><th>Term</th><th>Definition</th></tr></thead>
  <tbody>
    <tr><td>Vulnerability</td><td>A weakness in a system that can be exploited</td></tr>
    <tr><td>Threat</td><td>Any potential danger to information or systems</td></tr>
    <tr><td>Exploit</td><td>Code or technique that abuses a vulnerability</td></tr>
    <tr><td>Risk</td><td>Potential loss when a threat meets a vulnerability</td></tr>
    <tr><td>Asset</td><td>Anything of value that needs protecting</td></tr>
  </tbody>
</table>', 'text', 20, 1],

    // Course 1, Module 1 - Lesson 2
    [$mod(1,1), 1, 'The Cybersecurity Landscape',
     '<h2>Understanding the Cybersecurity Landscape</h2>
<p>The cybersecurity landscape describes the ever-changing environment of cyber threats, defensive tools, and the organizations involved in both attacking and defending digital systems.</p>
<h3>Types of Cyber Threats</h3>
<ul>
  <li><strong>Malware:</strong> Viruses, ransomware, spyware, and trojans</li>
  <li><strong>Phishing:</strong> Deceptive communications tricking users into revealing credentials</li>
  <li><strong>Social Engineering:</strong> Psychological manipulation to gain trust and access</li>
  <li><strong>DoS/DDoS:</strong> Overwhelming systems to make them unavailable</li>
  <li><strong>Zero-Day Attacks:</strong> Exploiting vulnerabilities before patches exist</li>
</ul>
<h3>Threat Actors</h3>
<table class="table table-dark table-bordered mt-3">
  <thead><tr><th>Actor Type</th><th>Motivation</th><th>Sophistication</th></tr></thead>
  <tbody>
    <tr><td>Script Kiddies</td><td>Fame, curiosity</td><td>Low</td></tr>
    <tr><td>Hacktivists</td><td>Political or ideological goals</td><td>Medium</td></tr>
    <tr><td>Cybercriminals</td><td>Financial gain</td><td>Medium-High</td></tr>
    <tr><td>Nation-State Actors</td><td>Espionage, disruption</td><td>Very High</td></tr>
    <tr><td>Insider Threats</td><td>Revenge, greed, negligence</td><td>Varies</td></tr>
  </tbody>
</table>', 'text', 25, 2],

    // Course 1, Module 2
    [$mod(1,2), 1, 'Understanding the CIA Triad',
     '<h2>The CIA Triad</h2>
<p>The CIA Triad is the foundational model of information security. Every security decision can be evaluated against its three components.</p>
<h3>Confidentiality</h3>
<p>Ensuring information is accessible only to authorized parties. Controls include encryption, access control lists, and need-to-know policies. Violations include data breaches and eavesdropping.</p>
<h3>Integrity</h3>
<p>Ensuring data is accurate and has not been tampered with. Controls include checksums, digital signatures, and version control. Violations include man-in-the-middle attacks and data manipulation.</p>
<h3>Availability</h3>
<p>Ensuring systems and data are accessible when needed. Controls include redundancy, backups, and DDoS mitigation. Violations include ransomware and denial-of-service attacks.</p>
<div class="alert alert-info"><strong>💡 Application:</strong> Ask of every security control: does this protect Confidentiality, Integrity, or Availability — or more than one?</div>', 'text', 20, 1],

    // Course 1, Module 3
    [$mod(1,3), 1, 'Security Frameworks and Standards',
     '<h2>Key Security Frameworks</h2>
<p>Security frameworks provide structured approaches to managing cybersecurity risk. Understanding major frameworks helps you communicate security concepts in professional environments.</p>
<h3>NIST Cybersecurity Framework</h3>
<p>The NIST CSF organizes security activities into five functions: <strong>Identify, Protect, Detect, Respond, Recover</strong>. It is widely used in industry and government worldwide.</p>
<h3>OWASP Top 10</h3>
<p>The Open Web Application Security Project publishes a regularly updated list of the 10 most critical web application security risks. This course covers many OWASP Top 10 categories including SQL injection, XSS, and broken access control.</p>
<h3>ISO/IEC 27001</h3>
<p>An international standard for information security management systems (ISMS). Organizations can get certified to demonstrate their security posture to customers and partners.</p>', 'text', 15, 1],

    // Course 6 (SQL Injection), Module 1
    [$mod(6,1), 6, 'How SQL Injection Works',
     '<h2>SQL Injection: How It Works</h2>
<p>SQL injection (SQLi) is a web security vulnerability that allows an attacker to interfere with the queries an application makes to its database. It occurs when user-supplied data is incorporated into a SQL query without proper sanitization.</p>
<h3>A Simple Example</h3>
<p>Consider a login form. A vulnerable PHP application might build a query by concatenating user input:</p>
<div class="terminal">
  <div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span><span class="ms-2 small text-muted">Vulnerable Code</span></div>
  <div class="terminal-body">
    <code class="text-danger">// ❌ VULNERABLE — never write code like this
$query = "SELECT * FROM users WHERE email=\'" . $_POST["email"] . "\'";</code>
  </div>
</div>
<p class="mt-3">If an attacker enters the email value <code>admin@site.com\' --</code>, the resulting query becomes:</p>
<div class="terminal">
  <div class="terminal-body">
    <code class="text-warning">SELECT * FROM users WHERE email=\'admin@site.com\'--</code>
  </div>
</div>
<p>The double-dash comments out the rest of the query — including any password check — granting access without valid credentials.</p>
<h3>The Correct Approach: Prepared Statements</h3>
<div class="terminal">
  <div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span><span class="ms-2 small text-muted">Safe Code</span></div>
  <div class="terminal-body">
    <code class="text-success">// ✅ SAFE — parameterized query with PDO
$stmt = $pdo->prepare("SELECT * FROM users WHERE email = ?");
$stmt->execute([$email]);
$user = $stmt->fetch();</code>
  </div>
</div>
<p>With prepared statements, user input is always treated as data — never as SQL code. The database driver handles escaping automatically and correctly regardless of the input content.</p>', 'text', 30, 1],

    // Course 6, Module 2
    [$mod(6,2), 6, 'Types of SQL Injection',
     '<h2>Types of SQL Injection Attacks</h2>
<h3>1. In-Band SQLi (Classic)</h3>
<p>The attacker uses the same communication channel to both launch the attack and gather results.</p>
<ul>
  <li><strong>Error-Based SQLi:</strong> Extracts data from database error messages that are displayed to the user</li>
  <li><strong>Union-Based SQLi:</strong> Uses the UNION SQL operator to combine the results of two queries, leaking data from other tables</li>
</ul>
<h3>2. Blind SQLi</h3>
<p>No data is returned directly. The attacker infers information from the application behavior.</p>
<ul>
  <li><strong>Boolean-Based:</strong> Sends queries that return different application behavior for true vs false conditions</li>
  <li><strong>Time-Based:</strong> Uses database sleep functions (SLEEP, WAITFOR DELAY) to infer data through timing differences</li>
</ul>
<h3>3. Out-of-Band SQLi</h3>
<p>Uses a completely different channel (DNS lookup, HTTP request) to exfiltrate data. Less common but very dangerous when server functions like xp_cmdshell or UTL_HTTP are available.</p>
<div class="alert alert-warning mt-3">
  <strong>⚠️ Important:</strong> These techniques are described for educational understanding only. Always test exclusively on systems you own or have explicit written authorization to test.
</div>', 'text', 25, 1],

    // Course 6, Module 3
    [$mod(6,3), 6, 'Preventing SQL Injection',
     '<h2>How to Prevent SQL Injection</h2>
<h3>Primary Defense: Prepared Statements</h3>
<p>This is the single most effective defense. Separate the SQL code from the data entirely:</p>
<div class="terminal">
  <div class="terminal-body">
    <code class="text-success">// PDO with named parameter
$stmt = $pdo->prepare("SELECT * FROM users WHERE id = :id AND email = :email");
$stmt->execute(["id" => $userId, "email" => $email]);

// PDO with positional parameter
$stmt = $pdo->prepare("INSERT INTO posts (title, content) VALUES (?, ?)");
$stmt->execute([$title, $content]);</code>
  </div>
</div>
<h3>Secondary Defenses</h3>
<ul>
  <li><strong>Input Validation:</strong> Validate data type, length, and format. Reject unexpected values early.</li>
  <li><strong>Least Privilege:</strong> Database accounts should only have the permissions they actually need (SELECT-only accounts for read operations)</li>
  <li><strong>Safe Error Handling:</strong> Never display database error messages to users — log them server-side instead</li>
  <li><strong>Web Application Firewall:</strong> Can detect and block common injection patterns, but is not a substitute for fixing the code</li>
</ul>
<h3>Security Checklist</h3>
<ul>
  <li>✅ Every database query uses prepared statements or an ORM with parameterization</li>
  <li>✅ User input is never concatenated into SQL strings</li>
  <li>✅ Database errors are caught and logged, never displayed to users</li>
  <li>✅ Database user has minimum necessary privileges</li>
  <li>✅ Input validation applied as an additional defense layer</li>
</ul>', 'text', 20, 1],

    // Course 7 (XSS), Module 1
    [$mod(7,1), 7, 'Understanding XSS',
     '<h2>Cross-Site Scripting (XSS)</h2>
<p>XSS allows attackers to inject malicious scripts into web pages that are then executed by other users browsers. It is consistently one of the OWASP Top 10 web security vulnerabilities.</p>
<h3>Three Types of XSS</h3>
<ul>
  <li><strong>Reflected XSS:</strong> The payload is included in the HTTP request and immediately reflected back in the response. Requires social engineering to deliver.</li>
  <li><strong>Stored XSS:</strong> The payload is stored in the database and served to every user who visits the affected page. More dangerous because it requires no per-victim targeting.</li>
  <li><strong>DOM-Based XSS:</strong> The payload manipulates the Document Object Model in the browser without passing through the server at all.</li>
</ul>
<h3>What Attackers Can Do with XSS</h3>
<ul>
  <li>Steal session cookies leading to account takeover</li>
  <li>Capture keystrokes to steal credentials</li>
  <li>Redirect users to phishing pages</li>
  <li>Modify page content to spread misinformation</li>
  <li>Make authenticated requests on behalf of the victim (CSRF-like)</li>
</ul>
<h3>Prevention: Output Encoding</h3>
<div class="terminal">
  <div class="terminal-body">
    <code class="text-danger">// ❌ VULNERABLE — raw output
echo $_GET["name"];</code>
    <br><br>
    <code class="text-success">// ✅ SAFE — always encode output
echo htmlspecialchars($_GET["name"], ENT_QUOTES, "UTF-8");</code>
  </div>
</div>', 'text', 25, 1],

    // Course 7, Module 2
    [$mod(7,2), 7, 'XSS Prevention in Depth',
     '<h2>Preventing XSS Effectively</h2>
<h3>Context-Aware Output Encoding</h3>
<p>The encoding method depends on the context where the output appears:</p>
<table class="table table-dark table-bordered mt-3">
  <thead><tr><th>Context</th><th>PHP Function</th><th>Example</th></tr></thead>
  <tbody>
    <tr><td>HTML body</td><td>htmlspecialchars()</td><td>Page content, paragraphs</td></tr>
    <tr><td>HTML attributes</td><td>htmlspecialchars() with ENT_QUOTES</td><td>Input values, href attributes</td></tr>
    <tr><td>JavaScript</td><td>json_encode() with JSON_HEX_TAG</td><td>Data passed to scripts</td></tr>
    <tr><td>URL parameters</td><td>urlencode()</td><td>Query string values</td></tr>
    <tr><td>CSS values</td><td>Strict allow-list only</td><td>Inline style values</td></tr>
  </tbody>
</table>
<h3>Content Security Policy (CSP)</h3>
<p>The Content-Security-Policy HTTP header tells browsers which scripts are allowed to run, providing defense-in-depth even if output encoding has a gap.</p>
<div class="terminal">
  <div class="terminal-body">
    <code class="text-success">header("Content-Security-Policy: default-src \'self\'; script-src \'self\'");</code>
  </div>
</div>
<h3>Additional Mitigations</h3>
<ul>
  <li><strong>HttpOnly cookies:</strong> Prevents JavaScript from reading session cookies even if XSS occurs</li>
  <li><strong>SameSite cookies:</strong> Reduces CSRF risk that often accompanies XSS</li>
  <li><strong>X-XSS-Protection header:</strong> Enables browser built-in XSS filtering (legacy browsers)</li>
</ul>', 'text', 20, 1],
];

$stmtL = $pdo->prepare("INSERT INTO lessons (module_id,course_id,title,content,type,duration_mins,sort_order) VALUES (?,?,?,?,?,?,?)");
$lessonOrder = [];
foreach ($lessons as $l) {
    if (!$l[0]) { echo "⚠ Skipping lesson (module not found): {$l[2]}\n"; continue; }
    $key = $l[0];
    $lessonOrder[$key] = ($lessonOrder[$key] ?? 0) + 1;
    $stmtL->execute([$l[0],$l[1],$l[2],$l[3],$l[4],$l[5],$lessonOrder[$key]]);
}
$lessonCount = $pdo->query("SELECT COUNT(*) FROM lessons")->fetchColumn();
echo "✓ Lessons seeded ({$lessonCount} total)\n";

// ── Labs ───────────────────────────────────────────────────────────────────
$labs = [
    [6, 'SQL Injection Awareness Lab', 'sql-injection-lab',
     'Experience SQL injection in a completely safe fictional simulation. Learn to recognize injection patterns and see how parameterized queries prevent attacks.',
     'Identify SQL injection patterns;Understand vulnerable vs safe queries;See how parameterized queries prevent injection',
     'intermediate', 'simulation', 1],
    [7, 'XSS Awareness Lab', 'xss-lab',
     'Explore cross-site scripting in an isolated simulation. Understand how XSS payloads work and how output encoding prevents script injection.',
     'Identify XSS payloads;Understand unsafe vs safe rendering;Apply htmlspecialchars() encoding',
     'intermediate', 'simulation', 2],
    [8, 'Authentication Security Lab', 'auth-security-lab',
     'Analyze authentication implementations and learn what makes authentication systems secure or vulnerable to common attacks.',
     'Identify weak authentication patterns;Understand session fixation;Learn password storage security',
     'intermediate', 'simulation', 3],
    [9, 'IDOR Awareness Lab', 'idor-lab',
     'See how Insecure Direct Object Reference vulnerabilities work in a fictional multi-user simulation, and how server-side authorization checks prevent unauthorized access.',
     'Understand IDOR mechanics;See how missing authorization exposes data;Implement server-side authorization',
     'intermediate', 'simulation', 4],
    [null, 'HTTP Security Headers Lab', 'http-headers-lab',
     'Learn about HTTP security headers that protect web applications. Understand what each header does and how to configure them correctly.',
     'Identify essential security headers;Understand each headers protection;Learn correct header configuration',
     'beginner', 'reference', 5],
    [null, 'Password Security Lab', 'password-lab',
     'Explore password security: strength analysis, common weak passwords, and how hashing protects stored credentials.',
     'Analyze password strength;Understand hashing vs encryption;Recognize weak passwords',
     'beginner', 'simulation', 6],
];
$stmtLab = $pdo->prepare("INSERT INTO labs (course_id,title,slug,description,objectives,difficulty,lab_type,is_published,sort_order) VALUES (?,?,?,?,?,?,?,1,?)");
foreach ($labs as $lab) {
    $stmtLab->execute($lab);
}
echo "✓ Labs seeded\n";

// ── Quizzes ────────────────────────────────────────────────────────────────
$q1 = $pdo->prepare("INSERT INTO quizzes (course_id,title,description,passing_score,time_limit_mins,max_attempts) VALUES (?,?,?,?,?,?)");
$q1->execute([1,'Cybersecurity Foundations Quiz','Test your understanding of fundamental cybersecurity concepts.',70,15,3]);
$quiz1Id = (int)$pdo->lastInsertId();
$q1->execute([6,'SQL Injection Quiz','Demonstrate your knowledge of SQL injection vulnerabilities and prevention.',75,20,3]);
$quiz2Id = (int)$pdo->lastInsertId();
$q1->execute([7,'XSS Knowledge Check','Test your understanding of cross-site scripting attacks and defenses.',70,15,3]);
$quiz3Id = (int)$pdo->lastInsertId();
echo "✓ Quizzes seeded (IDs: $quiz1Id, $quiz2Id, $quiz3Id)\n";

// ── Questions & Answers ────────────────────────────────────────────────────
$sqQ = $pdo->prepare("INSERT INTO questions (quiz_id,question,explanation,points,sort_order) VALUES (?,?,?,?,?)");
$sqA = $pdo->prepare("INSERT INTO answer_options (question_id,option_text,is_correct,sort_order) VALUES (?,?,?,?)");

function addQ(PDOStatement $sqQ, PDOStatement $sqA, int $quizId, string $q, string $exp, int $pts, int $ord, array $opts): void {
    $sqQ->execute([$quizId,$q,$exp,$pts,$ord]);
    $qId = (int)$sqQ->getLastInsertId(); // won't work this way
}

// Quiz 1 — Cybersecurity Fundamentals
$questions = [
    [$quiz1Id, 'Which of the following BEST defines cybersecurity?',
     'Cybersecurity is the broad practice of protecting digital systems, networks, and data — not just antivirus or internet-only security.',
     1, 1,
     [['Installing antivirus software on all computers',0],['Protecting systems, networks, and data from digital attacks',1],['Only securing internet connections from hackers',0],['Using strong passwords for all accounts',0]]],

    [$quiz1Id, 'What does CIA stand for in the CIA Triad?',
     'Confidentiality, Integrity, Availability is the foundational security framework that guides every security decision.',
     1, 2,
     [['Confidentiality, Integrity, Availability',1],['Control, Investigation, Analysis',0],['Cryptography, Identity, Authentication',0],['Compliance, Intrusion, Audit',0]]],

    [$quiz1Id, 'Which type of threat actor is primarily motivated by financial gain?',
     'Cybercriminals are primarily motivated by financial gain through ransomware, fraud, and data theft. Nation-states focus on espionage; hacktivists on ideology.',
     1, 3,
     [['Nation-state actors',0],['Hacktivists',0],['Cybercriminals',1],['Script kiddies',0]]],

    [$quiz1Id, 'A software weakness that can be exploited by an attacker is called a:',
     'A vulnerability is a specific flaw. A threat is a potential danger. A risk combines threat and vulnerability. An exploit is the tool used to abuse a vulnerability.',
     1, 4,
     [['A threat',0],['A vulnerability',1],['A risk',0],['An exploit',0]]],

    [$quiz1Id, 'Which is a classic example of a social engineering attack?',
     'Phishing uses psychological deception to steal credentials. DDoS, port scanning, and buffer overflow are all technical attacks, not social engineering.',
     1, 5,
     [['A distributed denial-of-service attack',0],['A phishing email impersonating a bank',1],['Port scanning a network',0],['Exploiting a buffer overflow vulnerability',0]]],

    // Quiz 2 — SQL Injection
    [$quiz2Id, 'What is the PRIMARY cause of SQL injection vulnerabilities?',
     'SQLi occurs when user input is concatenated directly into SQL query strings, allowing the input to alter the query structure.',
     2, 1,
     [['Weak passwords in the database',0],['Concatenating user input directly into SQL queries',1],['Not using HTTPS on the login page',0],['Missing firewall rules',0]]],

    [$quiz2Id, 'Which defense is MOST effective against SQL injection?',
     'Prepared statements completely separate SQL code from data, making injection structurally impossible. WAFs and validation are supplementary defenses.',
     2, 2,
     [['Input validation only',0],['Web Application Firewall (WAF)',0],['Parameterized queries / prepared statements',1],['Storing passwords in MD5',0]]],

    [$quiz2Id, 'In blind SQL injection, the attacker:',
     'Blind SQLi infers database information from application behavior (true/false responses or timing delays) rather than seeing data returned directly.',
     2, 3,
     [['Sees all database records immediately in the response',0],['Infers information from application behavior without seeing data directly',1],['Can only delete database records',0],['Needs physical access to the server',0]]],

    [$quiz2Id, 'Which PHP code pattern is SAFE from SQL injection?',
     'PDO prepared statements with bound parameters prevent injection by treating input as literal data, never as SQL code.',
     2, 4,
     [['$q = "SELECT * FROM users WHERE id=" . $_GET["id"]',0],['$s = $pdo->prepare("SELECT * FROM users WHERE id=?"); $s->execute([$id]);',1],['SELECT * FROM users WHERE id={$_GET["id"]}',0],['mysqli_query($conn, "SELECT * FROM users WHERE name=" . $name)',0]]],

    // Quiz 3 — XSS
    [$quiz3Id, 'What is Cross-Site Scripting (XSS)?',
     'XSS is an injection attack where malicious scripts are inserted into web pages viewed by other users. It differs from SQLi which targets databases.',
     1, 1,
     [['A database injection attack',0],['An attack injecting malicious scripts into web pages viewed by other users',1],['A network-level denial of service attack',0],['An attack on server operating systems',0]]],

    [$quiz3Id, 'Which type of XSS is stored in the database and affects all visitors?',
     'Stored (persistent) XSS is the most dangerous type — the payload is stored and automatically delivered to every user who views the affected page.',
     1, 2,
     [['Reflected XSS',0],['DOM-based XSS',0],['Stored XSS',1],['Blind XSS',0]]],

    [$quiz3Id, 'Which PHP function is the CORRECT way to safely output user input in HTML?',
     'htmlspecialchars() converts special HTML characters to their entity equivalents, preventing any injected HTML or scripts from being interpreted by the browser.',
     1, 3,
     [['strip_tags()',0],['htmlspecialchars() with ENT_QUOTES',1],['addslashes()',0],['htmlentities() without ENT_QUOTES',0]]],
];

foreach ($questions as $qData) {
    $opts = array_pop($qData);
    $sqQ->execute($qData);
    $qId = (int)$pdo->lastInsertId();
    foreach ($opts as $i => $opt) {
        $sqA->execute([$qId, $opt[0], $opt[1], $i+1]);
    }
}
$qCount = $pdo->query("SELECT COUNT(*) FROM questions")->fetchColumn();
$aCount = $pdo->query("SELECT COUNT(*) FROM answer_options")->fetchColumn();
echo "✓ Questions seeded ($qCount questions, $aCount answer options)\n";

// ── Enrollments & Progress ─────────────────────────────────────────────────
$pdo->exec("INSERT IGNORE INTO enrollments (user_id,course_id,progress) VALUES (2,1,66),(2,6,33),(3,1,33),(4,4,80)");

// Get lesson IDs for progress
$lessonIds = $pdo->query("SELECT id,course_id FROM lessons ORDER BY id")->fetchAll(PDO::FETCH_ASSOC);
$c1Lessons = array_values(array_filter($lessonIds, fn($l) => $l['course_id'] == 1));
$c6Lessons = array_values(array_filter($lessonIds, fn($l) => $l['course_id'] == 6));

$stmtLP = $pdo->prepare("INSERT IGNORE INTO lesson_progress (user_id,lesson_id,course_id,completed,completed_at) VALUES (?,?,?,1,NOW())");
if (!empty($c1Lessons[0])) { $stmtLP->execute([2,$c1Lessons[0]['id'],1]); }
if (!empty($c1Lessons[1])) { $stmtLP->execute([2,$c1Lessons[1]['id'],1]); }
if (!empty($c1Lessons[0])) { $stmtLP->execute([3,$c1Lessons[0]['id'],1]); }
if (!empty($c6Lessons[0])) { $stmtLP->execute([2,$c6Lessons[0]['id'],6]); }
echo "✓ Lesson progress seeded\n";

// ── Quiz attempts ──────────────────────────────────────────────────────────
$stmtQA = $pdo->prepare("INSERT INTO quiz_attempts (user_id,quiz_id,score,max_score,passed,completed_at) VALUES (?,?,?,?,?,NOW())");
$stmtQA->execute([2,$quiz1Id,80.00,100,1]);
$stmtQA->execute([3,$quiz1Id,60.00,100,0]);
$stmtQA->execute([2,$quiz2Id,75.00,100,1]);
echo "✓ Quiz attempts seeded\n";

// ── User achievements ──────────────────────────────────────────────────────
$achIds = $pdo->query("SELECT id FROM achievements ORDER BY id")->fetchAll(PDO::FETCH_COLUMN);
$stmtUA = $pdo->prepare("INSERT IGNORE INTO user_achievements (user_id,achievement_id) VALUES (?,?)");
foreach ([1,2,3] as $achIdx) { if (isset($achIds[$achIdx-1])) { $stmtUA->execute([2,$achIds[$achIdx-1]]); } }
foreach ([1,2]   as $achIdx) { if (isset($achIds[$achIdx-1])) { $stmtUA->execute([3,$achIds[$achIdx-1]]); } }
foreach ([1]     as $achIdx) { if (isset($achIds[$achIdx-1])) { $stmtUA->execute([4,$achIds[$achIdx-1]]); } }
echo "✓ User achievements seeded\n";

// ── Lab progress ───────────────────────────────────────────────────────────
$labIds = $pdo->query("SELECT id,slug FROM labs ORDER BY sort_order")->fetchAll(PDO::FETCH_ASSOC);
$labBySlug = array_column($labIds, 'id', 'slug');
$stmtLabP = $pdo->prepare("INSERT IGNORE INTO lab_progress (user_id,lab_id,completed,score,attempts,completed_at) VALUES (?,?,?,?,?,NOW())");
if (isset($labBySlug['sql-injection-lab'])) { $stmtLabP->execute([2,$labBySlug['sql-injection-lab'],1,85,2]); }
if (isset($labBySlug['http-headers-lab']))  { $stmtLabP->execute([2,$labBySlug['http-headers-lab'],1,100,1]); }
if (isset($labBySlug['http-headers-lab']))  {
    $pdo->prepare("INSERT IGNORE INTO lab_progress (user_id,lab_id,completed,score,attempts) VALUES (?,?,0,0,1)")->execute([3,$labBySlug['http-headers-lab']]);
}
echo "✓ Lab progress seeded\n";

// ── Feedback ───────────────────────────────────────────────────────────────
$stmtFB = $pdo->prepare("INSERT INTO feedback (user_id,name,email,subject,message) VALUES (?,?,?,?,?)");
$stmtFB->execute([2,'Abebe Tadesse','abebe@student.local','General Feedback','The platform is excellent for learning cybersecurity. The interactive labs make it much easier to understand real-world vulnerabilities than just reading text.']);
$stmtFB->execute([3,'Tigist Haile','tigist@student.local','Course Request','Could you add a course on wireless network security? It would be very useful for students studying networking in Ethiopia.']);
$stmtFB->execute([null,'Anonymous Visitor','visitor@example.com','General Inquiry','How can I enroll as a student? The platform looks very professional and well-designed.']);
echo "✓ Feedback seeded\n";

// ── Summary ────────────────────────────────────────────────────────────────
echo "\n=== Seed Complete ===\n";
$tables = ['users','categories','courses','modules','lessons','labs','quizzes','questions','answer_options','achievements','enrollments','feedback'];
foreach ($tables as $t) {
    $n = $pdo->query("SELECT COUNT(*) FROM $t")->fetchColumn();
    echo "  $t: $n rows\n";
}
echo "\nReady! Start Apache + MySQL in XAMPP and visit:\n";
echo "  http://localhost/CyberLab-Ethiopia/public/\n";
echo "\nDemo accounts (password: password123):\n";
echo "  Admin:   admin@cyberlab.local\n";
echo "  Student: abebe@student.local\n";
